// A separate review queue keeps practice flags independent of exam and unit attempts.
const drills = [...document.querySelectorAll('form.drill')];
const flags = new Map();
const queue = document.querySelector('.missed');
let local = true;
function refresh() {
  queue.replaceChildren('Review missed cases · ');
  drills.forEach((form,i) => {
    if (!flags.get(form)) return;
    const a = document.createElement('a');
    a.href = '#' + form.id;
    a.textContent = 'Case ' + (i+1);
    queue.append(a,' ');
  });
  if (!queue.querySelector('a')) queue.append('None');
  if (!local) queue.append(' · Changes available on this page only');
}
for (const form of drills) {
  const key = 'oddments.ma.study.' + location.pathname.split('/').pop() + '.' + form.id + '@' + form.dataset.version;
  try { flags.set(form,localStorage.getItem(key)==='miss'); } catch { local = false; }
  const panel = form.querySelector('details');
  const submit = form.querySelector('[type=submit]');
  const retry = form.querySelector('[type=reset]');
  const status = form.querySelector('[role=status]');
  const inputs = [...form.querySelectorAll('input')];
  panel.hidden = true;
  submit.hidden = false;
  const update = () => { submit.disabled = !inputs.some(i => i.checked); };
  update();
  form.onchange = update;
  form.onsubmit = event => {
    event.preventDefault();
    if (submit.disabled) return;
    const selected = inputs.filter(i=>i.checked).map(i=>i.value).join('');
    if (!selected) return;
    const correct = selected === form.dataset.key;
    flags.set(form,!correct);
    try {
      if (correct) localStorage.removeItem(key);
      else localStorage.setItem(key,'miss');
    } catch { local = false; }
    inputs.forEach((input,i) => {
      input.disabled = true;
      const match = input.checked === form.dataset.key.includes(input.value);
      const item = panel.querySelectorAll('li')[i];
      if (!match) {
        const tag = document.createElement('mark');
        tag.textContent = input.checked ? 'Extra selection · ' : 'Missed · ';
        item.prepend(tag);
      }
    });
    status.textContent = correct ? 'Exact match' : 'Review the highlighted choices';
    submit.disabled = true;
    retry.hidden = false;
    panel.hidden = false;
    panel.open = true;
    refresh();
  };
  form.onreset = () => {
    panel.querySelectorAll('mark').forEach(tag=>tag.remove());
    inputs.forEach(i=>{i.disabled=false;});
    panel.hidden = true;
    panel.open = false;
    retry.hidden = true;
    submit.disabled = true;
    status.textContent = '';
    inputs[0].focus();
  };
}
refresh();
