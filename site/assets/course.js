(() => {
  const search = document.querySelector('#unit-search');
  const chapters = [...document.querySelectorAll('[data-chapter]')];
  search.addEventListener('input', () => {
    const terms = search.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
    let total = 0;
    for (const chapter of chapters) {
      const units = [...chapter.querySelectorAll('[data-unit]')];
      for (const unit of units) {
        const text = (chapter.querySelector('summary').textContent + ' ' + unit.textContent +
          (unit.dataset.unit === 'C04.04' ? ' labeling' : '')).toLowerCase();
        unit.hidden = !terms.every(term => text.includes(term));
        if (!unit.hidden) total++;
      }
      chapter.hidden = units.every(unit => unit.hidden);
      chapter.open = terms.length > 0 || !!chapter.querySelector('[data-unit="C04.04"]');
    }
    document.querySelector('#unit-count').textContent = total + (total === 1 ? ' unit' : ' units');
  });
  function resume() {
    try {
      const saved = localStorage.getItem('oddments.mpje.learn.resume.v1') || '';
      const [unit, anchor] = saved.includes('#') ? saved.split('#') : ['C04.04', saved];
      if (!/^C\d{2}\.\d{2}$/.test(unit) ||
          !document.querySelector(`[data-unit="${unit}"] a[href="learn/${unit}.html"]`)) return;
      if (['order','memorize','recall','quiz'].includes(anchor)) {
        for (const link of document.querySelectorAll('[data-resume]')) {
          link.href = 'learn/' + unit + '.html#' + anchor;
          link.textContent = 'Continue ' + unit + ' · ' + (anchor === 'order' ? 'Read' : anchor);
        }
      }
    } catch { /* Direct navigation remains usable. */ }
  }
  window.addEventListener('pageshow', resume);
  window.addEventListener('storage', resume);
})();
// The older practice sets are large, so they load when someone opens them.
const older = [document.getElementById('more-practice'), ...document.querySelectorAll('#review .more-tools')];
for (const box of older) {
  if (box?.open) import('./workshop.mjs');
  else box?.addEventListener('toggle', () => import('./workshop.mjs'), {once: true});
}
