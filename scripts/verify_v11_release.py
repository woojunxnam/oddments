"""Follow one main Pages run and test the exact public revision as soon as it is live."""
import argparse
import json
import subprocess
import sys
import time
from pathlib import Path
from urllib.error import URLError
from urllib.request import urlopen


def get(url):
    with urlopen(url, timeout=20) as stream:
        return json.load(stream)


def verify(run_id, commit, timeout):
    url = f'https://api.github.com/repos/woojunxnam/oddments/actions/runs/{run_id}'
    sha = subprocess.check_output(['git', 'rev-parse', '--verify', '--end-of-options',
                                   commit + '^{commit}'], text=True).strip()
    deadline = time.monotonic() + timeout * 60
    tested = False
    while True:
        try:
            run = get(url)
            assert run['head_branch'] == 'main' and run['head_sha'] == sha
            assert run['path'] == '.github/workflows/pages.yml'
            print(sha, run['status'], run['conclusion'], flush=True)
            if run['status'] == 'completed' and run['conclusion'] != 'success':
                raise RuntimeError(run['html_url'] + ' ' + str(run['conclusion']))
            if not tested and run['status'] in ('in_progress', 'completed'):
                jobs = get(url + '/jobs')['jobs']
                deployed = any(s['name'] == 'Deploy to GitHub Pages' and s['conclusion'] == 'success'
                               for j in jobs for s in j['steps'])
                if deployed:
                    for script, args in [('verify_v11_public.py', [sha]),
                                         ('verify_v11_rounds.py', ['--public', '--commit', sha])]:
                        subprocess.run([sys.executable, '-X', 'utf8', str(Path(__file__).with_name(script)),
                                        *args], check=True)
                    tested = True
                    print('PASS public checks', sha, flush=True)
            if tested and run['conclusion'] == 'success':
                print('PASS Pages CI and public checks', run['html_url'], flush=True)
                return
        except URLError as error:
            print('GitHub status unavailable', error, flush=True)
        if time.monotonic() >= deadline:
            raise TimeoutError(f'CI or publication pending for {sha}. Public checks passed: {tested}')
        time.sleep(240 if tested else 180)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('run_id', type=int)
    parser.add_argument('commit')
    parser.add_argument('--minutes', type=int, default=150)
    options = parser.parse_args()
    verify(options.run_id, options.commit, options.minutes)
