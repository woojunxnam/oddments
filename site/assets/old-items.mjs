// Older questions that a later review corrected, cleared up or marked as low priority.
export const fixes = await fetch(new URL('old-items.json', import.meta.url), {cache: 'no-cache'})
  .then(r => r.ok ? r.json() : {}).catch(() => ({}));
export function reviewed(item) {
  const [verdict, text] = fixes[item.id] || [];
  if (!verdict) return item;
  return {...item, a: verdict === 'TRIVIAL' ? item.a + ' (Extra detail. Learn this last.)'
    : (verdict === 'UNCLEAR' ? 'The question leaves out a fact. ' : 'Corrected answer. ') + text};
}
