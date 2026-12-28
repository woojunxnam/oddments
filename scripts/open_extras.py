"""Import before older browser checks. The older tools now sit inside closed sections,
so open those sections the way a learner would. Every original assertion still runs."""
from playwright.sync_api import Browser

SCRIPT = """
(() => {
  const open = () => document.querySelectorAll('details:is(.more-tools, .section-more):not([data-opened])')
    .forEach(d => { d.dataset.opened = ''; d.open = true; });
  new MutationObserver(open).observe(document, {childList: true, subtree: true});
  addEventListener('DOMContentLoaded', open);
})();
"""


def wrap(name):
    original = getattr(Browser, name)

    def opened(self, *args, **options):
        made = original(self, *args, **options)
        made.add_init_script(SCRIPT)
        return made
    setattr(Browser, name, opened)


wrap('new_context')
wrap('new_page')
