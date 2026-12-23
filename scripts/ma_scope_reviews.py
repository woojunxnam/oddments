"""Validate independent reviews of the limited readings separately from V11 and exam release."""
from collections import Counter
import argparse
import csv
import io
from copy import deepcopy
import subprocess

from ma_learn_scope import ROOT, audit_data, data, digest, indexed, save

BASE = '35e02deaaf01c845a446000ef996c90b6e522c8e'
OWNERS = {'staff': ('C01','C02','C03','C04'), 'operations': ('C05','C06'),
          'specialty': ('C07','C08','C09')}


def load_frozen():
    def snapshot(file, delimiter):
        path = (ROOT / file).as_posix()
        raw = subprocess.check_output(['git','show',BASE+':'+path])
        return list(csv.DictReader(io.StringIO(raw.decode('utf8')), delimiter=delimiter))

    rules = {r['id']:r for r in snapshot('hold-audit.csv',',')}
    decisions = {}
    for q in snapshot('decisions.psv','|'):
        for n in q['ids'].split():
            key = 'MA10-R-00'+n
            assert key not in decisions
            rule = rules[key]
            item = dict(q,ref=rule['relatedLesson'])
            assert rule['comparisonHash'] == digest(item)
            assert rule['scopedReading'] == q['finding'] and rule['remaining'] == q['limit']
            decisions[key] = item
    assert decisions.keys() == rules.keys() and len(rules) == 88
    return rules


def validate(rules, reports, editorial, current):
    assert editorial['base'] == BASE and editorial['editor'] == '/root'
    assert reports.keys() == OWNERS.keys() == editorial['reviews'].keys()
    result = {}
    instances = set()
    for area,prefixes in OWNERS.items():
        report = reports[area]
        meta = editorial['reviews'][area]
        assert report['base'] == BASE and report['checked'] == editorial['checked']
        assert meta['fork']=='none' and meta['agent']=='/root/'+area+'_law'
        assert meta['hash'] == digest(report)
        assert report['reviewer'] not in instances and report['reviewer']
        instances.add(report['reviewer'])
        expected = {k for k,r in rules.items() if r['ownerUnit'].startswith(prefixes)}
        assert {i['id'] for i in report['items']} == expected == meta['decisions'].keys()
        followups = {v['id']:v for v in report.get('rechecks',[])}
        assert len(followups) == len(report.get('rechecks',[])) and followups.keys() <= expected
        for initial in report['items']:
            key = initial['id']
            row = rules[key]
            assert key not in result and initial['hash'] == row['comparisonHash']
            assert row['ruleHash'] == current[key]['ruleHash']
            if key in followups:
                revised = followups[key]
                assert digest(revised['proposal']) == revised['hash'] != initial['hash']
                assert key[-4:] in revised['proposal']['ids'].split()
            for vote in ([initial,followups[key]] if key in followups else [initial]):
                assert all(vote.get(field,'').strip() for field in ('reason','citation','variant','remaining'))
                assert vote['sources'] and all(s.startswith('https://') for s in vote['sources'])
                assert vote['verdict'] in ('KEEP','HOLD','REVISE')
            edit = meta['decisions'][key]
            assert edit in ('KEEP','HOLD','REVISE')
            if edit == 'KEEP':
                assert vote['verdict'] == 'KEEP' and vote['hash'] == current[key]['comparisonHash']
            assert row['disposition'] == current[key]['disposition'] == 'HOLD'
            assert current[key]['scoring'] == current[key]['mock'] == 'EXCLUDED'
            assert current[key]['examDate'] == 'HOLD'
            result[key] = dict(id=key, unit=row['ownerUnit'], originalHash=row['ruleHash'],
                               originalVote=initial['verdict'], recheck='YES' if key in followups else 'NO',
                               reviewedHash=vote['hash'], currentHash=current[key]['comparisonHash'],
                               agent=meta['agent'], reviewHash=digest(vote), vote=vote['verdict'], editor=edit,
                               scopedText='INDEPENDENT_KEEP' if edit=='KEEP' else edit,
                               originalApplication='HOLD', examDate='HOLD', scoring='EXCLUDED',
                               mock='EXCLUDED', formalRelease='EXCLUDED', remaining=vote['remaining'])
    assert result.keys() == rules.keys() == current.keys()
    return [result[k] for k in sorted(result)]


def check(write):
    rules = load_frozen()
    current = indexed(ROOT/'hold-audit.csv','id')
    for key,proposal in audit_data()[-1].items():
        assert digest(proposal) == current[key]['comparisonHash']
    reports = {area:data(ROOT/(area+'-review.json')) for area in OWNERS}
    editorial = data(ROOT/'editor.json')
    result = validate(rules, reports, editorial, current)
    save('review-outcomes',result,write)
    print('Independent votes',Counter(r['vote'] for r in result))
    print('Narrow readings only',Counter(r['scopedText'] for r in result))
    print('Original applications',Counter(r['originalApplication'] for r in result))
    for mode in ('wrong_hash','missing','release','stale','duplicate','promoted'):
        test = deepcopy(reports)
        live = deepcopy(current)
        edits = deepcopy(editorial)
        item = next(v for v in test['staff']['items'] if v['id'] not in
                    {a['id'] for a in test['staff'].get('rechecks',[])})
        key = item['id']
        if mode=='wrong_hash':
            item['hash']='x'
        if mode=='missing':
            test['staff']['items'].pop()
        if mode=='release':
            live[key]['mock']='INCLUDED'
        if mode=='stale':
            edits['reviews']['staff']['decisions'][key]='KEEP'
            live[key]['comparisonHash']='x'
        if mode=='duplicate':
            test['staff']['items'].append(item)
        if mode=='promoted':
            item['verdict']='HOLD'
            edits['reviews']['staff']['decisions'][key]='KEEP'
        edits['reviews']['staff']['hash']=digest(test['staff'])
        try:
            validate(rules,test,edits,live)
        except AssertionError:
            continue
        raise AssertionError(mode)
    print('PASS six negative review checks')


if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('--write',action='store_true')
    check(cli.parse_args().write)
