// Run: node scripts/test_study_core.mjs
import assert from 'node:assert/strict';
import {blueprint, pick, sibling, tally, status, weakUnits, mergeBackup, readBackup} from '../site/assets/study-core.mjs';

const rows = [];
for (const unit of ['C01.01', 'C01.02', 'C04.02']) {
  for (const anchor of ['a', 'b', 'c', 'd']) {
    for (const n of [1, 2]) rows.push({id: unit + anchor + n, revision: 'r', unit, anchor, group: n === 1 ? 'new' : 'round', use: 1});
  }
}
const db = {};
const history = row => db[row.id] || {};
const answer = (id, exact, confidence, day, due) => { const last = {day, exact, confidence}; db[id] = {opened: true, first: last, last, due}; };
const rules = list => list.map(r => r.unit + r.anchor);

let round = pick(rows, history, {size: 10, day: 100});
assert.equal(round.length, 10);
assert.equal(new Set(rules(round)).size, 10, 'one question per rule');
assert.ok(pick(rows, history, {size: 5, day: 100, scope: 'C04.02'}).every(r => r.unit === 'C04.02'));

rows[0].time = rows[9].time = 1;
assert.deepEqual(new Set(pick(rows, history, {size: 5, day: 100, scope: 'time'})), new Set([rows[0], rows[9]]), 'deadline questions from any chapter');

// A miss and a correct guess both come back. A sure answer does not come back early.
answer('C01.01a1', false, 'confident', 99, 100);
answer('C01.01b1', true, 'unsure', 99, 100);
answer('C01.02a1', true, 'confident', 99, 102);
round = pick(rows, history, {size: 10, day: 100, mode: 'review'});
assert.deepEqual(new Set(round.map(r => r.id)), new Set(['C01.01a1', 'C01.01b1']));
assert.equal(pick(rows, history, {size: 10, day: 99, mode: 'review'}).length, 0, 'nothing is due on the same day');
round = pick(rows, history, {size: 4, day: 100});
assert.equal(round.filter(r => history(r).first).length, 2, 'due items get at most 40 percent plus one');

answer('C01.01a2', true, 'confident', 99, 100);
for (let i = 0; i < 20; i++) assert.ok(pick(rows, history, {size: 2, day: 100, mode: 'review'}).some(r => r.id === 'C01.01a1'), 'a miss comes before its solved sibling');
delete db['C01.01a2'];

// A retired question never comes back. Its history stays, and a miss returns as a new case on the same rule.
rows.find(r => r.id === 'C04.02a1').use = 0;
for (let i = 0; i < 30; i++) assert.ok(!pick(rows, history, {size: 20, day: 100}).some(r => r.id === 'C04.02a1'));
rows.find(r => r.id === 'C01.01a1').use = 0;
for (let i = 0; i < 20; i++) {
  const ids = pick(rows, history, {size: 20, day: 100, mode: 'review'}).map(r => r.id);
  assert.ok(!ids.includes('C01.01a1') && ids.includes('C01.01a2'));
}
assert.ok(db['C01.01a1'].first, 'saved history is untouched');

assert.equal(sibling(rows, history, rows.find(r => r.id === 'C01.01a1')).id, 'C01.01a2');
assert.equal(sibling(rows, history, rows.find(r => r.id === 'C01.01a1'), new Set(['C01.01a2'])), null);

const t = tally(rows, history, 100);
assert.deepEqual([t.seen, t.right, t.sure, t.wrongSure, t.due], [3, 2, 1, 1, 1]);
assert.equal(status(t), 'Not enough answers yet');
assert.equal(status({seen: 10, sure: 7}), 'On target so far');
assert.equal(status({seen: 10, sure: 6}), 'Needs more work');
assert.equal(weakUnits(rows, history)[0].unit, 'C01.01');

// All chapters together follow the exam weights. One chapter alone does not.
const wide = [];
for (const area of [1, 2, 3, 4]) for (let u = 0; u < (area === 4 ? 30 : 6); u++) for (let a = 0; a < 40; a++)
  wide.push({id: `${area}-${u}-${a}`, revision: 'r', unit: `U${area}.${u}`, anchor: 'a' + a, group: 'new', use: 1, areas: [area, 5 - area]});
for (const day of [100, 30000]) {
  const {slot, weights} = blueprint(day), seen = {1: 0, 2: 0, 3: 0, 4: 0};
  for (let i = 0; i < 400; i++) for (const row of pick(wide, () => ({}), {size: 10, day})) seen[row.areas[slot]]++;
  for (const area of [1, 2, 3, 4]) assert.ok(Math.abs(seen[area] / 40 - weights[area]) < 4, `area ${area} at ${seen[area] / 40}%`);
}
// Focus areas get at least half of the new questions, and the other areas still appear.
for (const day of [100, 30000]) {
  let mine = 0, other = 0;
  for (let i = 0; i < 300; i++) {
    const list = pick(wide, () => ({}), {size: 10, day, focus: '34'});
    assert.equal(new Set(list.map(r => r.id)).size, 10);
    for (const row of list) if (row.areas[0] > 2) mine++; else other++;
  }
  assert.ok(mine / 3000 > .6 && other / 3000 > .15, `focus ${mine}, other ${other}`);
}
assert.ok(pick(wide, () => ({}), {size: 20, day: 100, scope: 'area:34'}).every(r => r.areas[0] > 2));
assert.ok(pick(wide, () => ({}), {size: 20, day: 100, scope: 'area:1', focus: '34'}).every(r => r.areas[0] === 1), 'a chosen topic wins over the focus');
assert.equal(blueprint(Date.UTC(2027, 1, 28) / 86400000).slot, 0);
assert.equal(blueprint(Date.UTC(2027, 2, 1) / 86400000).slot, 1);

const k = 'oddments.mpje.v12.x@r';
assert.deepEqual(mergeBackup({[k]: '{"attempts":3}', other: '1'}, {[k]: '{"attempts":2}', other: '2', added: '3'}), {added: '3'});
assert.deepEqual(mergeBackup({[k]: '{"attempts":1}'}, {[k]: '{"attempts":2}'}), {[k]: '{"attempts":2}'});
assert.throws(() => readBackup('{"kind":"other"}'));
assert.throws(() => readBackup(JSON.stringify({kind: 'ma-mpje-study-backup', schema: 1, items: {'oddments.umpje.review.x': '1'}})));
console.log('PASS study selection, review, progress and backup');
