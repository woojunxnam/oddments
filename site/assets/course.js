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
      const anchor = localStorage.getItem('oddments.mpje.learn.resume.v1');
      if (['order','memorize','recall','quiz'].includes(anchor)) {
        const link = document.querySelector('#resume');
        link.href = 'learn/C04.04.html#' + anchor;
        link.textContent = 'Continue C04.04 · ' + (anchor === 'order' ? 'Read' : anchor);
      }
    } catch { /* Direct navigation remains usable. */ }
  }
  window.addEventListener('pageshow', resume);
  window.addEventListener('storage', resume);
})();
