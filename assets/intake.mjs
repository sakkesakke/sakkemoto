// Client question builder. Everything stays in the open tab: no storage, no network requests.
export function buildMessage(opening, questions, closing) {
  const list = questions.map(q => q.trim()).filter(Boolean);
  return [opening, list.map((q, i) => `${i + 1}. ${q}`).join('\n'), closing].filter(Boolean).join('\n\n');
}

if (typeof document !== 'undefined' && document.querySelector('[data-intake]')) {
  const data = JSON.parse(document.querySelector('#intake-data').textContent);
  const type = document.querySelector('#intake-type');
  const box = document.querySelector('#intake-questions');
  const output = document.querySelector('#intake-output');
  const status = document.querySelector('#intake-status');
  const add = document.querySelector('#intake-add');
  const LIMIT = 8;

  function refresh() {
    output.value = buildMessage(data.opening, [...box.querySelectorAll('input')].map(x => x.value), data.closing);
    box.querySelectorAll('label').forEach((label, i) => { label.textContent = `Question ${i + 1}`; });
    add.disabled = box.children.length >= LIMIT;
    status.textContent = '';
  }
  let next = 0;
  function row(text) {
    const id = `intake-q${next++}`;
    const wrap = document.createElement('div');
    wrap.className = 'intake-row';
    const label = document.createElement('label');
    label.htmlFor = id;
    const input = document.createElement('input');
    Object.assign(input, {id, type: 'text', maxLength: 200, value: text, autocomplete: 'off'});
    input.addEventListener('input', refresh);
    const remove = document.createElement('button');
    Object.assign(remove, {type: 'button', className: 'quiet-button', textContent: 'Remove'});
    remove.setAttribute('aria-describedby', id);
    remove.addEventListener('click', () => { wrap.remove(); refresh(); add.focus(); });
    wrap.append(label, input, remove);
    box.append(wrap);
    return input;
  }
  function load() {
    box.replaceChildren();
    data.sets[type.value].forEach(row);
    refresh();
  }
  type.addEventListener('change', load);
  add.addEventListener('click', () => { const input = row(''); refresh(); input.focus(); });
  document.querySelector('#intake-copy').addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(output.value);
      status.textContent = 'Copied. Paste it into your email or chat.';
    } catch {
      output.focus();
      output.select();
      status.textContent = 'Press Ctrl+C (or Cmd+C on a Mac) to copy the selected text.';
    }
  });
  load();
}
