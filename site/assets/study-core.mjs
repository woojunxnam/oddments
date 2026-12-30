// Pure study logic. No DOM and no storage here, so scripts/test_study_core.mjs can run it in Node.
// Reviews use the same saved history as the earlier rounds: {opened, attempts, first, last, step, due}.
export const TARGET = 0.7;       // Study threshold chosen for this site. It is not a passing score.
export const ENOUGH = 8;         // First answers needed before a chapter gets a label.

export function shuffle(list, random = Math.random) {
  const out = list.slice();
  for (let i = out.length - 1; i > 0; i--) {
    const j = Math.floor(random() * (i + 1));
    [out[i], out[j]] = [out[j], out[i]];
  }
  return out;
}

const rule = row => row.unit + '#' + (row.anchor || row.id);
const solid = answer => !!answer && answer.exact && answer.confidence === 'confident';
// 'time' is a topic of its own: deadlines, renewals and other dates from every chapter.
// 'area:34' means the third and fourth exam areas of the outline used before March 1, 2027.
export const inScope = (row, scope) => !scope || (scope === 'time' ? !!row.time
  : scope.startsWith('area:') ? !!row.areas && scope.slice(5).includes(row.areas[0]) : row.unit.startsWith(scope));
export const isDue = (h, day) => !!h.first && h.due <= day;
export const needsWork = h => !!h.last && !solid(h.last);

// NABP exam weights in percent. The outline changes for exams on or after March 1, 2027.
export const blueprint = day => day < Date.UTC(2027, 2, 1) / 86400000
  ? {slot: 0, weights: {1: 22, 2: 33, 3: 24, 4: 21}} : {slot: 1, weights: {1: 30, 2: 30, 3: 20, 4: 20}};

// Spread rules across units. Two cases on one rule never share a round, so the second stays fresh.
// With an exam blueprint, each exam area is drawn by its weight, and units take turns inside the area.
function spread(rows, size, used, random, plan = null) {
  const areas = new Map();
  for (const row of shuffle(rows, random)) {
    const area = plan && row.areas ? row.areas[plan.slot] : 0;
    if (!areas.has(area)) areas.set(area, new Map());
    const pools = areas.get(area);
    if (!pools.has(row.unit)) pools.set(row.unit, []);
    pools.get(row.unit).push(row);
  }
  for (const pools of areas.values()) for (const pool of pools.values()) pool.sort((a, b) => (b.group === 'new') - (a.group === 'new'));
  const weight = area => plan?.weights[area] || 1;
  const out = [];
  while (out.length < size && areas.size) {
    let point = random() * [...areas.keys()].reduce((sum, area) => sum + weight(area), 0);
    const area = [...areas.keys()].find(key => (point -= weight(key)) < 0) ?? [...areas.keys()].at(-1);
    const pools = areas.get(area);
    const [unit, pool] = pools.entries().next().value;
    pools.delete(unit);
    const at = pool.findIndex(row => !used.has(rule(row)));
    if (at >= 0) {
      const [row] = pool.splice(at, 1);
      used.add(rule(row));
      out.push(row);
      pools.set(unit, pool);   // Back of the line, so the other units go first.
    }
    if (!pools.size) areas.delete(area);
  }
  return out;
}

export function pick(rows, history, {scope = '', mode = 'mix', size = 10, day, focus = '', random = Math.random}) {
  const inside = rows.filter(row => inScope(row, scope));
  const h = new Map(inside.map(row => [row, history(row)]));
  // Misses and guesses go first, so a solid answer on the same rule cannot push them out of the round.
  // Retired questions (use 0) keep their saved answers but never come back. A missed one returns as a new case on its rule.
  const due = shuffle(inside.filter(row => row.use && isDue(h.get(row), day)), random)
    .sort((a, b) => needsWork(h.get(b)) - needsWork(h.get(a)));
  const fresh = inside.filter(row => row.use && !h.get(row).opened);
  const used = new Set();
  const take = (list, n) => {
    const out = [];
    for (const row of list) {
      if (out.length >= n) break;
      if (used.has(rule(row))) continue;
      used.add(rule(row));
      out.push(row);
    }
    return out;
  };
  if (mode === 'review') {
    const first = take(due, size);
    // Then a new case for each rule that was missed or guessed on an earlier day.
    const weak = new Set(inside.filter(row => needsWork(h.get(row)) && h.get(row).last.day < day).map(rule));
    return [...first, ...spread(fresh.filter(row => row.anchor && weak.has(rule(row))), size - first.length, used, random)];
  }
  if (mode === 'weak') {
    const units = weakUnits(inside, history).slice(0, 3).map(u => u.unit);
    return spread(fresh.filter(row => units.includes(row.unit)), size, used, random);
  }
  const reviews = take(due, Math.ceil(size * 0.4));
  const unfinished = take(shuffle(inside.filter(row => row.use && h.get(row).opened && !h.get(row).first), random),
    size - reviews.length);
  const room = size - reviews.length - unfinished.length, plan = scope ? null : blueprint(day);
  // Half of the new questions come from the learner's own focus areas. The rest still follow the whole exam.
  const chosen = focus && !scope ? spread(fresh.filter(row => inScope(row, 'area:' + focus)), Math.ceil(room / 2), used, random, plan) : [];
  const added = [...chosen, ...spread(fresh, room - chosen.length, used, random, plan)];
  const rest = take(due, size - reviews.length - unfinished.length - added.length);
  return shuffle([...reviews, ...unfinished, ...added, ...rest], random);
}

export function sibling(rows, history, row, exclude = new Set()) {
  if (!row.anchor) return null;
  const same = rows.filter(r => r !== row && r.unit === row.unit && r.anchor === row.anchor &&
    r.use && !exclude.has(r.id) && !history(r).opened);
  return same.find(r => r.group === 'new') || same[0] || null;
}

export function tally(rows, history, day) {
  const t = {total: 0, seen: 0, right: 0, sure: 0, wrongSure: 0, due: 0, open: 0};
  for (const row of rows) {
    const h = history(row);
    if (row.use) t.total++;
    if (row.use && !h.opened) t.open++;
    if (!h.first) continue;
    t.seen++;
    if (h.first.exact) t.right++;
    if (solid(h.first)) t.sure++;
    if (!h.first.exact && h.first.confidence === 'confident') t.wrongSure++;
    if (row.use && isDue(h, day)) t.due++;
  }
  return t;
}

export function status(t) {
  if (t.seen < ENOUGH) return 'Not enough answers yet';
  return t.sure / t.seen >= TARGET ? 'On target so far' : 'Needs more work';
}

export function weakUnits(rows, history) {
  const units = new Map();
  for (const row of rows) {
    const h = history(row);
    if (!h.first) continue;
    const u = units.get(row.unit) || {unit: row.unit, seen: 0, gaps: 0};
    u.seen++;
    if (needsWork(h)) u.gaps++;
    units.set(row.unit, u);
  }
  return [...units.values()].filter(u => u.gaps).sort((a, b) => b.gaps / b.seen - a.gaps / a.seen || b.gaps - a.gaps);
}

// Combine a backup with this device. Nothing is deleted, and longer histories win.
export function mergeBackup(current, incoming) {
  const out = {};
  for (const [key, value] of Object.entries(incoming)) {
    if (!(key in current)) { out[key] = value; continue; }
    if (!key.startsWith('oddments.mpje.v12.') || current[key] === value) continue;
    try {
      if ((JSON.parse(value).attempts || 0) > (JSON.parse(current[key]).attempts || 0)) out[key] = value;
    } catch { /* Keep what is already here. */ }
  }
  return out;
}

export function readBackup(text) {
  const data = JSON.parse(text);
  if (data?.kind !== 'ma-mpje-study-backup' || data.schema !== 1 || !data.items || typeof data.items !== 'object') {
    throw Error('This is not a study backup from this site.');
  }
  for (const [key, value] of Object.entries(data.items)) {
    if (!/^(oddments\.mpje\.|oddments\.ma\.study\.)/.test(key) || typeof value !== 'string') throw Error('The backup has an unexpected record.');
  }
  return data.items;
}
