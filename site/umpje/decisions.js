/* Progressive enhancement for unscored, three-choice reading cases only. */
(() => {
  "use strict";
  const panel = document.getElementById("practice-set");
  if (!panel) return;

  function element(tag, text, className) {
    const node = document.createElement(tag);
    if (text) node.textContent = text;
    if (className) node.className = className;
    return node;
  }

  const notice = element("p", "Review flags stay on this browser. Retry tomorrow without reading the explanation first.");
  notice.setAttribute("role", "status");
  const filters = element("div", "", "case-actions");
  filters.setAttribute("role", "group");
  filters.setAttribute("aria-label", "Show practice cases");
  const empty = element("p", "", "case-empty");
  empty.setAttribute("role", "status");
  const buttons = {};
  const cases = [];
  let active = "All";
  let persistent = true;
  function storage(action) {
    if (!persistent) return;
    try {
      return action(localStorage);
    } catch {
      persistent = false;
      notice.textContent = "Storage unavailable. Review flags will last only while this page stays open.";
    }
  }

  function matches(item, mode) {
    return mode === "All" || item.flags[mode];
  }

  function counts() {
    for (const [mode, button] of Object.entries(buttons)) {
      button.textContent = mode + " (" + cases.filter(item => matches(item, mode)).length + ")";
      button.setAttribute("aria-pressed", String(mode === active));
    }
  }

  // Keep the current explanation in view when a retry clears a flag.
  function show(mode) {
    active = mode;
    counts();
    for (const item of cases) item.card.hidden = !matches(item, mode);
    empty.textContent = cases.every(item => item.card.hidden)
      ? "No cases in this view. Choose All to keep practicing." : "";
  }

  function enhance(card) {
    const heading = card.querySelector(":scope > h2, :scope > h3");
    const choices = card.querySelector(":scope > ol");
    const answer = card.querySelector(":scope > details:last-of-type");
    const key = answer?.querySelector("strong")?.textContent.match(/^Answer: ([ABC])\./)?.[1];
    const link = answer?.querySelector('a[href^="#"]');
    const lesson = link && document.getElementById(link.hash.slice(1));
    if (!heading || choices?.children.length !== 3 || !key || !lesson ||
        answer.querySelectorAll("ol > li").length !== 3) return;

    // Bump on any substantive change to a case, answer or linked decision.
    const record = "oddments.umpje.review." + card.id + "@1";
    const previous = storage(store => JSON.parse(store.getItem(record)));
    const flags = { Missed: previous?.Missed === true, Unsure: previous?.Unsure === true };
    cases.push({ card, flags });
    const group = element("fieldset", "", "case-options");
    heading.id ||= card.id + "-prompt";
    group.setAttribute("aria-labelledby", heading.id);
    const radios = Array.from(choices.children, (choice, i) => {
      const letter = "ABC"[i];
      const radio = element("input");
      radio.type = "radio";
      radio.name = card.id;
      radio.value = letter;
      radio.autocomplete = "off";
      const label = element("label");
      label.append(radio, element("span", letter + ". " + choice.textContent.trim()));
      group.append(label);
      return radio;
    });
    const actions = element("div", "", "case-actions");
    const submit = element("button", "Submit", "case-submit");
    const unsure = element("button", "Unsure", "case-unsure");
    submit.type = unsure.type = "button";
    actions.append(submit, unsure);
    const result = element("p", "", "case-result");
    result.setAttribute("role", "status");
    const back = element("a", "Back to case", "case-return");
    back.href = "#" + card.id;
    link.addEventListener("click", () => {
      lesson.querySelector(".case-return")?.remove();
      lesson.append(back);
    });

    function displayFlags() {
      unsure.setAttribute("aria-pressed", String(flags.Unsure));
      card.classList.toggle("case-missed", flags.Missed);
    }
    function save() {
      displayFlags();
      storage(store => store.setItem(record, JSON.stringify({ ...flags, updated: Date.now() })));
      counts();
    }
    function reset() {
      answer.hidden = true;
      answer.open = false;
      submit.disabled = true;
      submit.textContent = "Submit";
      group.disabled = false;
      for (const radio of radios) radio.checked = false;
      result.textContent = flags.Missed ? "Previously missed. Try again." : "";
    }
    unsure.addEventListener("click", () => {
      flags.Unsure = !flags.Unsure;
      save();
    });
    group.addEventListener("change", () => { submit.disabled = false; });
    submit.addEventListener("click", () => {
      if (group.disabled) {
        reset();
        radios[0].focus();
        return;
      }
      const choice = radios.find(radio => radio.checked);
      if (!choice) return;
      group.disabled = true;
      flags.Missed = choice.value !== key;
      save();
      result.textContent = (flags.Missed ? "Review needed. " : "Matches the explanation. ") +
        "You chose " + choice.value + ". Best answer: " + key + ".";
      answer.hidden = false;
      answer.open = true;
      submit.textContent = "Retry";
    });
    reset();
    displayFlags();
    answer.querySelector("summary").hidden = true;
    choices.replaceWith(group, actions, result);
    card.classList.add("case-ready");
    card.tabIndex = -1;
  }

  document.querySelectorAll('#practice-set ~ section.recall[id]').forEach(enhance);
  if (!cases.length) return;
  for (const mode of ["All", "Missed", "Unsure"]) {
    const button = element("button", mode);
    button.type = "button";
    button.addEventListener("click", () => show(mode));
    buttons[mode] = button;
    filters.append(button);
  }
  panel.append(notice, filters, empty);
  show("All");
  window.addEventListener("hashchange", () => {
    const target = document.getElementById(location.hash.slice(1));
    if (target?.matches(".case-ready[hidden]")) {
      show("All");
      target.scrollIntoView();
    }
  });
})();
