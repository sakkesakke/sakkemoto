// Money and freelance tools. Pure arithmetic is exported for regression checks;
// the interface below runs only in a browser. Nothing is stored or sent.

const LIMIT = 1e12;

function num(value, label, {min = 0, max = LIMIT, integer = false} = {}) {
  if (String(value ?? '').trim() === '') throw new Error(`Enter ${label}.`);
  const n = Number(value);
  if (!Number.isFinite(n)) throw new Error(`${label[0].toUpperCase() + label.slice(1)} must be a number.`);
  if (n < min || n > max) throw new Error(`${label[0].toUpperCase() + label.slice(1)} must be between ${min} and ${max}.`);
  if (integer && !Number.isInteger(n)) throw new Error(`${label[0].toUpperCase() + label.slice(1)} must be a whole number.`);
  return n;
}
const filled = row => Object.values(row).some(v => String(v ?? '').trim() !== '');
const text = (value, label, max = 200) => {
  const t = String(value ?? '').trim();
  if (!t) throw new Error(`Enter ${label}.`);
  return t.slice(0, max);
};

/* ---------- Freelance rate ---------- */
export function freelanceRate(i) {
  const income = num(i.income, 'your target yearly income');
  const costs = num(i.costs, 'yearly business costs');
  const tax = num(i.tax, 'the tax and contributions set-aside', {max: 90});
  const weeks = num(i.weeks, 'working weeks per year', {min: 1, max: 52});
  const days = num(i.days, 'working days per week', {min: 1, max: 7});
  const hours = num(i.hours, 'hours per working day', {min: 0.5, max: 24});
  const billable = num(i.billable, 'the billable share', {min: 1, max: 100});
  const beforeTax = income / (1 - tax / 100);
  const revenue = costs + beforeTax;
  const workHours = weeks * days * hours;
  const billableHours = workHours * billable / 100;
  const hourly = revenue / billableHours;
  return {income, costs, tax, weeks, days, hours, billable, revenue, setAside: beforeTax - income,
    workHours, billableHours, hourly, day: hourly * hours, monthly: revenue / 12,
    billableDays: billableHours / hours};
}

/* ---------- Subscriptions ---------- */
export const CYCLES = {weekly: 52, monthly: 12, quarterly: 4, yearly: 1};
export const USE = ['often', 'sometimes', 'rarely'];
export function subscriptions(rows) {
  const used = rows.filter(r => filled({name: r.name, price: r.price}));
  if (!used.length) throw new Error('Add at least one subscription with a name and price.');
  const items = used.map((r, n) => {
    const name = text(r.name, `a name for subscription ${n + 1}`, 80);
    const price = num(r.price, `the price of ${name}`, {max: 1e9});
    if (!(r.cycle in CYCLES)) throw new Error(`Choose how often ${name} is charged.`);
    if (!USE.includes(r.use)) throw new Error(`Choose how often you use ${name}.`);
    const yearly = price * CYCLES[r.cycle];
    return {name, price, cycle: r.cycle, use: r.use, yearly, monthly: yearly / 12};
  }).sort((a, b) => b.yearly - a.yearly);
  const yearly = items.reduce((s, x) => s + x.yearly, 0);
  const review = items.filter(x => x.use === 'rarely');
  const reviewYearly = review.reduce((s, x) => s + x.yearly, 0);
  return {items, yearly, monthly: yearly / 12, count: items.length, review, reviewYearly};
}

/* ---------- Debt payoff ---------- */
const MAX_MONTHS = 600;
export function debtList(rows) {
  const used = rows.filter(filled);
  if (!used.length) throw new Error('Add at least one debt with a balance, rate and minimum payment.');
  if (used.length > 20) throw new Error('Use 20 debts or fewer.');
  return used.map((r, n) => {
    const name = text(r.name, `a name for debt ${n + 1}`, 60);
    return {name, balance: num(r.balance, `the balance of ${name}`, {max: 1e10}),
      rate: num(r.rate, `the yearly interest rate of ${name}`, {max: 100}),
      minimum: num(r.minimum, `the minimum payment of ${name}`, {max: 1e9})};
  });
}
export function payoff(debtsInput, paymentInput, method) {
  const debts = debtList(debtsInput);
  const payment = num(paymentInput, 'your total monthly payment', {max: 1e10});
  const minimums = debts.reduce((s, d) => s + d.minimum, 0);
  if (payment + 1e-9 < minimums) throw new Error(`Your total monthly payment must be at least the sum of the minimum payments (${minimums.toFixed(2)}).`);
  const order = debts.map((d, index) => ({...d, index}));
  order.sort(method === 'snowball'
    ? (a, b) => a.balance - b.balance || b.rate - a.rate || a.index - b.index
    : (a, b) => b.rate - a.rate || a.balance - b.balance || a.index - b.index);
  const bal = debts.map(d => Math.round(d.balance * 100));
  const done = debts.map(d => (d.balance > 0 ? null : 0));
  let month = 0, interest = 0, paid = 0;
  const cents = Math.round(payment * 100);
  while (bal.some(b => b > 0) && month < MAX_MONTHS) {
    month += 1;
    debts.forEach((d, k) => {
      if (bal[k] > 0) {
        const charge = Math.round(bal[k] * d.rate / 1200);
        bal[k] += charge; interest += charge;
      }
    });
    let available = cents;
    debts.forEach((d, k) => {
      const pay = Math.min(Math.round(d.minimum * 100), bal[k], available);
      bal[k] -= pay; available -= pay; paid += pay;
    });
    for (const d of order) {
      if (available <= 0) break;
      const pay = Math.min(available, bal[d.index]);
      bal[d.index] -= pay; available -= pay; paid += pay;
    }
    debts.forEach((d, k) => { if (bal[k] <= 0 && done[k] === null) done[k] = month; });
  }
  const cleared = bal.every(b => b <= 0);
  return {method, months: cleared ? month : null, interest: interest / 100, paid: paid / 100, minimums,
    remaining: bal.reduce((s, b) => s + Math.max(0, b), 0) / 100,
    order: order.map(d => ({name: d.name, month: done[d.index]}))};
}
export function comparePayoff(debts, payment) {
  return {snowball: payoff(debts, payment, 'snowball'), avalanche: payoff(debts, payment, 'avalanche')};
}

/* ---------- Invoice ---------- */
export function invoice(i) {
  const seller = text(i.seller, 'your name or business name', 120);
  const client = text(i.client, 'the client name', 120);
  const number = text(i.number, 'an invoice number', 40);
  const issued = text(i.issued, 'the invoice date', 10);
  if (!/^\d{4}-\d{2}-\d{2}$/.test(issued)) throw new Error('Enter the invoice date.');
  const due = String(i.due ?? '').trim();
  if (due && due < issued) throw new Error('The due date cannot be before the invoice date.');
  const currency = String(i.currency ?? '').trim().slice(0, 3) || 'EUR';
  const taxRate = num(i.taxRate === '' || i.taxRate == null ? 0 : i.taxRate, 'the tax rate', {max: 100});
  const used = (i.rows || []).filter(filled);
  if (!used.length) throw new Error('Add at least one line with a description, quantity and price.');
  const lines = used.map((r, n) => {
    const description = text(r.description, `a description for line ${n + 1}`, 200);
    const qty = num(r.qty, `the quantity for ${description}`, {max: 1e7});
    const price = num(r.price, `the unit price for ${description}`, {max: 1e10});
    return {description, qty, price, total: Math.round(qty * price * 100)};
  });
  const subtotal = lines.reduce((s, l) => s + l.total, 0);
  const tax = Math.round(subtotal * taxRate / 100);
  return {seller, sellerDetails: String(i.sellerDetails ?? '').trim().slice(0, 600), client,
    clientDetails: String(i.clientDetails ?? '').trim().slice(0, 600), number, issued, due, currency, taxRate,
    taxLabel: String(i.taxLabel ?? '').trim().slice(0, 30) || 'Tax', notes: String(i.notes ?? '').trim().slice(0, 1200),
    lines: lines.map(l => ({...l, total: l.total / 100})), subtotal: subtotal / 100, tax: tax / 100, total: (subtotal + tax) / 100};
}

export function money(amount, currency = '') {
  const code = String(currency).trim().toUpperCase();
  if (/^[A-Z]{3}$/.test(code)) {
    try { return new Intl.NumberFormat('en', {style: 'currency', currency: code}).format(amount); } catch { /* fall through */ }
  }
  const n = new Intl.NumberFormat('en', {minimumFractionDigits: 2, maximumFractionDigits: 2}).format(amount);
  return code ? `${String(currency).trim()} ${n}` : n;
}
const whole = n => new Intl.NumberFormat('en', {maximumFractionDigits: 0}).format(n);
const two = n => new Intl.NumberFormat('en', {minimumFractionDigits: 2, maximumFractionDigits: 2}).format(n);
const duration = m => {
  if (m === null) return 'more than 50 years';
  const y = Math.floor(m / 12), r = m % 12;
  return [y && `${y} ${y === 1 ? 'year' : 'years'}`, r && `${r} ${r === 1 ? 'month' : 'months'}`].filter(Boolean).join(' ') || '0 months';
};

/* ---------- Browser interface ---------- */
function el(tag, props = {}, ...children) {
  const node = document.createElement(tag);
  for (const [k, v] of Object.entries(props)) {
    if (k === 'class') node.className = v;
    else if (k === 'text') node.textContent = v;
    else if (k === 'style') node.style.cssText = v;
    else node.setAttribute(k, v);
  }
  node.append(...children.filter(c => c !== null && c !== undefined && c !== false));
  return node;
}

let rowSeq = 0;
function rowEditor(container, columns, examples, addLabel) {
  const list = el('div', {class: 'row-list'});
  const add = el('button', {type: 'button', class: 'quiet-button add-row'}, addLabel);
  container.append(list, add);
  function addRow(values = {}) {
    rowSeq += 1;
    const row = el('div', {class: 'entry-row', style: `--cols:${columns.length}`});
    for (const c of columns) {
      const id = `${c.key}-${rowSeq}`;
      let input;
      if (c.options) {
        input = el('select', {id, name: c.key});
        for (const [value, label] of c.options) input.append(el('option', {value}, label));
      } else {
        input = el('input', {id, name: c.key, type: c.type || 'text', ...(c.type === 'number' ? {min: '0', step: c.step || '0.01', inputmode: 'decimal'} : {maxlength: '120'}), ...(c.placeholder ? {placeholder: c.placeholder} : {})});
      }
      if (values[c.key] !== undefined) input.value = values[c.key];
      row.append(el('div', {class: 'entry-cell'}, el('label', {for: id}, c.label), input));
    }
    const remove = el('button', {type: 'button', class: 'remove-row', 'aria-label': 'Remove this row'}, '×');
    remove.addEventListener('click', () => { row.remove(); container.dispatchEvent(new Event('input', {bubbles: true})); if (!list.children.length) addRow(); });
    row.append(remove);
    list.append(row);
    return row;
  }
  add.addEventListener('click', () => addRow().querySelector('input,select').focus());
  return {
    read: () => [...list.children].map(r => Object.fromEntries([...r.querySelectorAll('input,select')].map(x => [x.name, x.value]))),
    load: rows => { list.replaceChildren(); rows.forEach(addRow); },
    clear: () => { list.replaceChildren(); addRow(); },
  };
}

function setFields(form, values) {
  for (const [k, v] of Object.entries(values)) { const f = form.elements.namedItem(k); if (f) f.value = v; }
}
function fieldValues(form, keys) { return Object.fromEntries(keys.map(k => [k, form.elements.namedItem(k).value])); }

function downloadCsv(name, rows) {
  const csv = rows.map(r => r.map(c => /[",\n]/.test(String(c)) ? `"${String(c).replace(/"/g, '""')}"` : c).join(',')).join('\r\n') + '\r\n';
  const url = URL.createObjectURL(new Blob([csv], {type: 'text/csv;charset=utf-8'}));
  const a = el('a', {href: url, download: name});
  document.body.append(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

function stat(label, value, note = '') {
  return el('div', {class: 'stat'}, el('span', {class: 'stat-label'}, label), el('strong', {class: 'stat-value'}, value), note ? el('span', {class: 'stat-note'}, note) : null);
}

function bind(kind, root) {
  const form = root.querySelector('form');
  const out = root.querySelector('[data-result]');
  const status = root.querySelector('[data-status]');
  const csv = root.querySelector('[data-csv]');
  let last = null;
  const fail = message => { status.textContent = message; status.classList.add('is-error'); out.classList.add('is-stale'); if (csv) csv.disabled = true; };
  const ok = message => { status.textContent = message; status.classList.remove('is-error'); out.classList.remove('is-stale'); if (csv) csv.disabled = false; };

  let editor, render, example, keys = [];
  if (kind === 'rate') {
    keys = ['income', 'costs', 'tax', 'weeks', 'days', 'hours', 'billable'];
    example = () => setFields(form, {income: 36000, costs: 4000, tax: 30, weeks: 46, days: 5, hours: 7, billable: 60});
    render = () => {
      const r = freelanceRate(fieldValues(form, keys));
      const parts = [['Your income', r.income, 'is-income'], ['Tax set-aside', r.setAside, 'is-tax'], ['Business costs', r.costs, 'is-costs']];
      out.replaceChildren(
        el('div', {class: 'stat-grid'}, stat('Minimum hourly rate', two(r.hourly), 'per billable hour'), stat('Day rate', two(r.day), `${two(r.hours)} billable hours`), stat('Revenue needed', two(r.monthly), 'per month, on average')),
        el('p', {class: 'result-lead'}, `To reach ${two(r.income)} a year after your set-aside, you need about ${whole(r.revenue)} in yearly revenue. You expect ${whole(r.billableHours)} billable hours out of ${whole(r.workHours)} working hours.`),
        el('div', {class: 'stack-bar', role: 'img', 'aria-label': parts.map(([l, v]) => `${l}: ${Math.round(v / r.revenue * 100)}%`).join(', ')}, ...parts.map(([, v, c]) => el('span', {class: c, style: `flex-grow:${Math.max(v, 0)}`}))),
        el('ul', {class: 'legend'}, ...parts.map(([l, v, c]) => el('li', {}, el('i', {class: c}), `${l}: ${two(v)} (${Math.round(v / r.revenue * 100)}%)`))),
      );
      last = [['Item', 'Value'], ['Target yearly income', r.income], ['Yearly business costs', r.costs], ['Tax set-aside %', r.tax], ['Billable hours per year', r.billableHours.toFixed(1)], ['Yearly revenue needed', r.revenue.toFixed(2)], ['Minimum hourly rate', r.hourly.toFixed(2)], ['Day rate', r.day.toFixed(2)]];
      return 'Your rate is updated. It is a floor to cover your figures, not a market price.';
    };
  }
  if (kind === 'subs') {
    editor = rowEditor(root.querySelector('[data-rows]'), [
      {key: 'name', label: 'Subscription', placeholder: 'e.g. Music app'},
      {key: 'price', label: 'Price', type: 'number'},
      {key: 'cycle', label: 'Charged', options: [['monthly', 'Monthly'], ['yearly', 'Yearly'], ['quarterly', 'Quarterly'], ['weekly', 'Weekly']]},
      {key: 'use', label: 'I use it', options: [['often', 'Often'], ['sometimes', 'Sometimes'], ['rarely', 'Rarely']]},
    ], [], 'Add a subscription');
    example = () => editor.load([
      {name: 'Video streaming', price: 13.99, cycle: 'monthly', use: 'often'}, {name: 'Music streaming', price: 10.99, cycle: 'monthly', use: 'often'},
      {name: 'Second video service', price: 8.99, cycle: 'monthly', use: 'rarely'}, {name: 'Cloud storage', price: 29.99, cycle: 'yearly', use: 'sometimes'},
      {name: 'Fitness app', price: 59.99, cycle: 'yearly', use: 'rarely'}, {name: 'News site', price: 4.5, cycle: 'monthly', use: 'sometimes'}]);
    render = () => {
      const r = subscriptions(editor.read());
      const top = r.items[0].yearly || 1;
      out.replaceChildren(
        el('div', {class: 'stat-grid'}, stat('Per month', two(r.monthly), `${r.count} ${r.count === 1 ? 'subscription' : 'subscriptions'}`), stat('Per year', two(r.yearly), 'at current prices'), stat('Rarely used', two(r.reviewYearly), 'per year, worth a look')),
        el('ol', {class: 'bar-list'}, ...r.items.map(x => el('li', {class: x.use === 'rarely' ? 'is-review' : ''},
          el('span', {class: 'bar-name'}, x.name, x.use === 'rarely' ? el('em', {}, ' · rarely used') : null),
          el('span', {class: 'bar-track'}, el('span', {class: 'bar-fill', style: `width:${Math.max(2, x.yearly / top * 100)}%`})),
          el('span', {class: 'bar-amount'}, `${two(x.yearly)} / yr`)))),
        el('p', {class: 'result-lead'}, r.review.length ? `${r.review.map(x => x.name).join(', ')} ${r.review.length === 1 ? 'is' : 'are'} marked as rarely used. Check the cancellation terms before deciding.` : 'Nothing is marked as rarely used. Check renewal dates and prices once a year.'),
      );
      last = [['Subscription', 'Price', 'Charged', 'Use', 'Per month', 'Per year'], ...r.items.map(x => [x.name, x.price, x.cycle, x.use, x.monthly.toFixed(2), x.yearly.toFixed(2)]), ['Total', '', '', '', r.monthly.toFixed(2), r.yearly.toFixed(2)]];
      return 'Totals updated. Prices are converted to a monthly and yearly figure.';
    };
  }
  if (kind === 'debt') {
    editor = rowEditor(root.querySelector('[data-rows]'), [
      {key: 'name', label: 'Debt', placeholder: 'e.g. Credit card'},
      {key: 'balance', label: 'Balance', type: 'number'},
      {key: 'rate', label: 'Interest % per year', type: 'number'},
      {key: 'minimum', label: 'Minimum / month', type: 'number'},
    ], [], 'Add a debt');
    keys = ['payment'];
    example = () => { editor.load([
      {name: 'Credit card', balance: 4200, rate: 24.9, minimum: 105}, {name: 'Store card', balance: 650, rate: 14.9, minimum: 25},
      {name: 'Car loan', balance: 6800, rate: 7.4, minimum: 180}, {name: 'Personal loan', balance: 2100, rate: 11.9, minimum: 70}]);
      setFields(form, {payment: 500}); };
    render = () => {
      const c = comparePayoff(editor.read(), form.elements.namedItem('payment').value);
      const card = (r, title, blurb) => el('div', {class: 'method-card'},
        el('h3', {}, title), el('p', {class: 'muted'}, blurb),
        el('div', {class: 'stat-grid two'}, stat('Debt-free in', r.months === null ? '50+ years' : `${r.months} ${r.months === 1 ? 'month' : 'months'}`, r.months ? duration(r.months) : ''), stat('Total interest', two(r.interest))),
        el('ol', {class: 'payoff-order'}, ...r.order.map(o => el('li', {}, el('span', {}, o.name), el('span', {class: 'muted'}, o.month === null ? 'not cleared' : o.month === 0 ? 'already clear' : `month ${o.month}`)))));
      const s = c.snowball, a = c.avalanche;
      const diff = (s.interest - a.interest);
      const lead = s.months === null && a.months === null
        ? 'With this monthly payment the balances are not cleared within 50 years. Interest is growing faster than the payments reduce it.'
        : Math.abs(diff) < 0.005 ? 'Both orders cost the same interest with these figures.'
          : `Paying the highest rate first costs ${two(Math.abs(diff))} ${diff > 0 ? 'less' : 'more'} in interest than smallest balance first, with these figures.`;
      const firstS = s.order.find(o => o.month), sameFirst = firstS && a.order.find(o => o.name === firstS.name);
      const win = firstS && sameFirst && sameFirst.month > firstS.month ? ` Smallest balance first clears ${firstS.name} in month ${firstS.month}, instead of month ${sameFirst.month}.` : '';
      out.replaceChildren(el('p', {class: 'result-lead strong'}, lead + win), el('div', {class: 'method-grid'},
        card(a, 'Highest rate first', '“Avalanche”: extra money goes to the highest interest rate.'),
        card(s, 'Smallest balance first', '“Snowball”: extra money goes to the smallest balance.')));
      last = [['Method', 'Months to clear', 'Total interest', 'Order'], ['Highest rate first', a.months ?? '600+', a.interest.toFixed(2), a.order.map(o => o.name).join(' > ')], ['Smallest balance first', s.months ?? '600+', s.interest.toFixed(2), s.order.map(o => o.name).join(' > ')]];
      return `Plan updated. Minimum payments add up to ${two(a.minimums)} a month.`;
    };
  }
  if (kind === 'invoice') {
    editor = rowEditor(root.querySelector('[data-rows]'), [
      {key: 'description', label: 'Description', placeholder: 'e.g. Logo design'},
      {key: 'qty', label: 'Quantity', type: 'number'},
      {key: 'price', label: 'Unit price', type: 'number'},
    ], [], 'Add a line');
    keys = ['seller', 'sellerDetails', 'client', 'clientDetails', 'number', 'issued', 'due', 'currency', 'taxLabel', 'taxRate', 'notes'];
    const iso = d => d.toISOString().slice(0, 10);
    example = () => {
      const now = new Date(), due = new Date(now.getTime() + 14 * 864e5);
      setFields(form, {seller: 'Example Studio (fictional)', sellerDetails: '1 Sample Street\n1000 Example City\nhello@example.com', client: 'Fictional Bakery Ltd', clientDetails: '22 Market Lane\n2000 Sample Town', number: '2026-001', issued: iso(now), due: iso(due), currency: 'EUR', taxLabel: 'VAT', taxRate: 21, notes: 'Payment within 14 days. Add your payment details and any identification numbers your country requires.'});
      editor.load([{description: 'Logo design, two concepts', qty: 1, price: 450}, {description: 'Business card layout', qty: 1, price: 120}, {description: 'Extra revision round (hours)', qty: 2, price: 55}]);
    };
    render = () => {
      const v = invoice({...fieldValues(form, keys), rows: editor.read()});
      const m = x => money(x, v.currency);
      const lines = s => s ? s.split('\n').map((t, n) => [n ? el('br') : null, t]).flat().filter(Boolean) : [];
      out.replaceChildren(el('div', {class: 'invoice-paper'},
        el('div', {class: 'invoice-top'}, el('div', {}, el('strong', {class: 'invoice-seller'}, v.seller), el('p', {}, ...lines(v.sellerDetails))), el('div', {class: 'invoice-title'}, el('span', {}, 'INVOICE'), el('p', {}, `No. ${v.number}`, el('br'), `Date: ${v.issued}`, ...(v.due ? [el('br'), `Due: ${v.due}`] : [])))),
        el('div', {class: 'invoice-client'}, el('span', {class: 'muted'}, 'Bill to'), el('strong', {}, v.client), el('p', {}, ...lines(v.clientDetails))),
        el('table', {class: 'invoice-table'}, el('thead', {}, el('tr', {}, el('th', {scope: 'col'}, 'Description'), el('th', {scope: 'col'}, 'Qty'), el('th', {scope: 'col'}, 'Unit price'), el('th', {scope: 'col'}, 'Amount'))),
          el('tbody', {}, ...v.lines.map(l => el('tr', {}, el('td', {}, l.description), el('td', {}, String(l.qty)), el('td', {}, m(l.price)), el('td', {}, m(l.total)))))),
        el('dl', {class: 'invoice-totals'}, el('dt', {}, 'Subtotal'), el('dd', {}, m(v.subtotal)), ...(v.taxRate ? [el('dt', {}, `${v.taxLabel} ${v.taxRate}%`), el('dd', {}, m(v.tax))] : []), el('dt', {class: 'grand'}, 'Total due'), el('dd', {class: 'grand'}, m(v.total))),
        v.notes ? el('p', {class: 'invoice-notes'}, ...lines(v.notes)) : null));
      return 'Preview updated. Use “Print or save as PDF” to keep it.';
    };
  }

  function update() {
    try { ok(render()); } catch (e) { fail(e.message); }
  }
  form.addEventListener('submit', e => { e.preventDefault(); update(); });
  form.addEventListener('input', () => update());
  form.addEventListener('change', () => update());
  root.querySelector('[data-example]')?.addEventListener('click', () => { example(); update(); });
  root.querySelector('[data-clear]')?.addEventListener('click', () => { form.reset(); editor?.clear(); out.replaceChildren(); status.classList.remove('is-error'); status.textContent = 'Cleared. Enter your own figures.'; if (csv) csv.disabled = true; form.querySelector('input')?.focus(); });
  csv?.addEventListener('click', () => { if (last) downloadCsv(`sakkemoto-${root.dataset.moneyTool}.csv`, last); });
  example();
  update();
}

if (typeof document !== 'undefined') {
  document.querySelectorAll('[data-money-tool]').forEach(root => bind(root.dataset.moneyTool, root));
}
