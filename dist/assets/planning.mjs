// Pure planning arithmetic is shared by the interface and regression checks.
const number = (value, label, max = 10000) => {
  if (String(value).trim() === '') throw new Error(`Enter ${label}.`);
  const n = Number(value);
  if (!Number.isFinite(n) || n < 0 || n > max) throw new Error(`${label} must be between 0 and ${max}.`);
  return n;
};
const minutes = (value, label, max) => Math.round(number(value, label, max) * 60);
const hours = n => n / 60;
const fmt = n => new Intl.NumberFormat('en', {maximumFractionDigits: 2}).format(n);
function taskRows(rows, range) {
  const used = rows.filter(r => [r.label, r.low, ...(range ? [r.high] : [])].some(v => String(v ?? '').trim()));
  if (!used.length) throw new Error('Add at least one task with a name and hours.');
  return used.map((r, i) => {
    const label = String(r.label ?? '').trim();
    if (!label) throw new Error(`Name task ${i + 1}.`);
    const low = minutes(r.low, `hours for ${label}`);
    const high = range ? minutes(r.high, `upper hours for ${label}`) : low;
    if (high < low) throw new Error(`The upper estimate for ${label} must be at least the lower estimate.`);
    return {label, low, high};
  });
}
export function estimateProject(input) {
  const rows = taskRows(input.rows, true);
  const admin = minutes(input.admin, 'administration hours');
  const rounds = number(input.rounds, 'review rounds', 50);
  if (!Number.isInteger(rounds)) throw new Error('Review rounds must be a whole number.');
  const reviews = rounds * minutes(input.review, 'hours per review round');
  const allowance = number(input.contingency, 'contingency percentage', 200);
  const low = rows.reduce((n,r) => n + r.low, 0), high = rows.reduce((n,r) => n + r.high, 0);
  const baseLow = low + admin + reviews, baseHigh = high + admin + reviews;
  return {rows, taskLow:hours(low), taskHigh:hours(high), admin:hours(admin), reviews:hours(reviews), allowance,
    low:hours(baseLow * (1 + allowance / 100)), high:hours(baseHigh * (1 + allowance / 100)),
    extraLow:hours(baseLow * allowance / 100), extraHigh:hours(baseHigh * allowance / 100)};
}
export function planCapacity(input) {
  const available = minutes(input.available, 'available hours', 168);
  const fixed = minutes(input.fixed, 'fixed commitments', 168), admin = minutes(input.admin, 'administration hours', 168);
  const reserve = minutes(input.reserve, 'reserved hours', 168);
  const raw = available - fixed - admin - reserve, capacity = Math.max(0, raw);
  const tasks = taskRows(input.rows, false);
  let remaining = capacity;
  const rows = tasks.map(r => {
    const assigned = Math.min(remaining, r.low); remaining -= assigned;
    return {label:r.label, hours:hours(r.low), assigned:hours(assigned), state:assigned === r.low ? 'Fits' : assigned > 0 ? 'Partly fits' : 'Does not fit'};
  });
  const demand = tasks.reduce((n,r) => n + r.low, 0);
  return {available:hours(available), fixed:hours(fixed), admin:hours(admin), reserve:hours(reserve), capacity:hours(capacity),
    overallocated:hours(Math.max(0,-raw)), demand:hours(demand), balance:hours(capacity-demand), rows};
}
export function buildBrief(input) {
  const labels = {requester:'Requester or audience',deliverable:'Deliverable',inputs:'Inputs needed before starting',excluded:'Outside this task',completion:'Completion check'};
  const values = Object.entries(labels).map(([key,label]) => {
    const value = String(input[key] ?? '').trim();
    if (!value) throw new Error(`Complete: ${label}.`);
    if (value.length > 240) throw new Error(`${label} must be 240 characters or fewer.`);
    return `${label}: ${value}`;
  });
  const rounds = number(input.rounds,'review rounds',50);
  if (!Number.isInteger(rounds)) throw new Error('Review rounds must be a whole number.');
  return ['PROJECT DISCUSSION NOTE',...values,`Review limit: ${rounds} consolidated round${rounds === 1 ? '' : 's'} of comments on the deliverable above.`,
    'A different deliverable or format needs a separate discussion. Agree what happens next before starting additional work.',
    'Planning note only. Review together; this is not a contract or proof of acceptance.'].join('\n\n');
}

if (typeof document !== 'undefined') {
  const root = document.querySelector('[data-planner]');
  if (root) {
    const kind = root.dataset.planner, form = document.getElementById('planning-form');
    const output = document.getElementById('plan-output'), status = document.getElementById('plan-status');
    const error = document.getElementById('plan-error'), exportStatus = document.getElementById('export-status');
    const copy = document.getElementById('copy-plan'), download = document.getElementById('download-plan');
    const rowHost = document.getElementById('task-rows'), add = document.getElementById('add-task');
    let count = 0;
    const clearResult = () => {
      output.value = ''; document.getElementById('plan-print').textContent = ''; copy.disabled = download.disabled = true; error.textContent = ''; exportStatus.textContent = '';
      status.textContent = 'Build your plan to see a result for the current entries.';
    };
    function addRow(values = {}) {
      if (count >= 12) return;
      const index = ++count, group = document.createElement('fieldset');
      const legend = document.createElement('legend'); legend.textContent = `Task ${index}`; group.append(legend);
      const fields = [['label','Task name','text'],['low',kind === 'estimate' ? 'Lower hours' : 'Estimated hours','number']];
      if (kind === 'estimate') fields.push(['high','Upper hours','number']);
      fields.forEach(([key,title,type]) => {
        const box = document.createElement('div'); box.className = 'plan-field';
        const label = document.createElement('label'), input = document.createElement('input');
        input.id = `task-${index}-${key}`; input.name = input.id; input.type = type;
        label.htmlFor = input.id; label.textContent = `${title} (task ${index})`;
        if (type === 'number') { input.min = '0'; input.max = '10000'; input.step = '0.01'; input.inputMode = 'decimal'; }
        else input.maxLength = 120;
        input.value = values[key] ?? ''; input.dataset.taskField = key;
        box.append(label,input); group.append(box);
      });
      rowHost.append(group); add.disabled = count >= 12;
      add.textContent = count >= 12 ? '12-task limit reached' : 'Add another task';
    }
    if (rowHost) { addRow(); addRow(); add.addEventListener('click', () => { addRow(); clearResult(); rowHost.lastElementChild.querySelector('input').focus(); }); }
    const readRows = () => [...rowHost.children].map(group => Object.fromEntries([...group.querySelectorAll('input')].map(input => [input.dataset.taskField,input.value])));
    function calculate() {
      const input = Object.fromEntries(new FormData(form));
      try {
        let text, summary;
        if (kind === 'scope') { text = buildBrief(input); summary = 'Your discussion draft is ready. Review the wording before sharing.'; }
        else if (kind === 'estimate') {
          const r = estimateProject({...input,rows:readRows()});
          summary = `Estimated effort: ${fmt(r.low)}–${fmt(r.high)} hours.`;
          text = ['PROJECT TIME ESTIMATE',summary,...r.rows.map(t => `${t.label}: ${fmt(hours(t.low))}–${fmt(hours(t.high))} hours`),
            `Task subtotal: ${fmt(r.taskLow)}–${fmt(r.taskHigh)} hours`, `Administration: ${fmt(r.admin)} hours`,
            `Reviews: ${input.rounds} × ${input.review} hours = ${fmt(r.reviews)} hours`,
            `Chosen allowance: ${r.allowance}% (adds ${fmt(r.extraLow)}–${fmt(r.extraHigh)} hours)`,
            'Formula: (tasks + administration + reviews) × (1 + allowance / 100).',
            'Rounded display; entries calculated to the nearest minute. An assumption-based effort range, not a guaranteed maximum or calendar deadline. Waiting time is excluded.'].join('\n\n');
        } else {
          const r = planCapacity({...input,rows:readRows()});
          summary = r.overallocated > 0 ? `Already overallocated by ${fmt(r.overallocated)} hours before tasks.` : r.balance < 0 ? `${fmt(-r.balance)} task hours do not fit this week.` : `${fmt(r.balance)} hours remain after the listed tasks.`;
          text = ['WEEKLY CAPACITY PLAN',summary,`Available: ${fmt(r.available)} hours`, `Fixed commitments: ${fmt(r.fixed)} hours`, `Administration: ${fmt(r.admin)} hours`,
            `Reserved: ${fmt(r.reserve)} hours`, `Task capacity: ${fmt(r.capacity)} hours`, `Task demand: ${fmt(r.demand)} hours`,
            ...r.rows.map(t => `${t.label}: ${t.state} — ${fmt(t.assigned)} of ${fmt(t.hours)} hours allocated`),
            'Tasks are allocated in your listed order. Zero-hour tasks use no capacity. Partial allocation is not a recommendation to split a task.',
            'Formula: max(0, available − fixed commitments − administration − reserve). Hours rounded to minutes. Review estimates against actual time.'].join('\n\n');
        }
        output.value = text + '\n\nCreated with Sakkemoto • ' + window.location.origin + window.location.pathname;
        document.getElementById('plan-print').textContent = output.value;
        status.textContent = summary; error.textContent = ''; copy.disabled = download.disabled = false;
      } catch (e) { clearResult(); error.textContent = e.message; }
    }
    form.addEventListener('submit', event => { event.preventDefault(); calculate(); });
    form.addEventListener('input', clearResult);
    form.addEventListener('reset', () => { clearResult(); if (rowHost) { rowHost.replaceChildren(); count = 0; addRow(); addRow(); } });
    document.getElementById('load-example').addEventListener('click', () => {
      form.reset();
      let values;
      if (kind === 'scope') values = {requester:'A fictional workshop organiser',deliverable:'One A4 PDF information sheet using supplied text',inputs:'Final event text, approved logo and confirmed date',excluded:'Social posts, translation and additional file formats',completion:'Check all supplied details and open the final PDF',rounds:2};
      else if (kind === 'estimate') values = {admin:1,rounds:2,review:0.5,contingency:20};
      else values = {available:12,fixed:3,admin:1,reserve:2};
      Object.entries(values).forEach(([key,value]) => { form.elements.namedItem(key).value = value; });
      if (rowHost) {
        rowHost.replaceChildren(); count = 0;
        (kind === 'estimate' ? [{label:'Prepare a sample',low:1,high:2},{label:'Create and check the deliverable',low:3,high:5}] : [{label:'Prepare a sample',low:4},{label:'Review and publish',low:4}]).forEach(addRow);
      }
      clearResult(); status.textContent = 'Fictional example loaded. Calculate or build to see its result.';
    });
    copy.addEventListener('click', async () => {
      try { await navigator.clipboard.writeText(output.value); exportStatus.textContent = 'Summary copied.'; }
      catch { output.focus(); output.select(); exportStatus.textContent = 'Text selected. Use your device’s Copy command.'; }
    });
    download.addEventListener('click', () => {
      const blob = new Blob([output.value],{type:'text/plain;charset=utf-8'}), url = URL.createObjectURL(blob), a = document.createElement('a');
      a.href = url; a.download = `sakkemoto-${kind}-plan.txt`; document.body.append(a); a.click(); a.remove();
      setTimeout(() => URL.revokeObjectURL(url),1000); exportStatus.textContent = 'Text download prepared.';
    });
  }
}
