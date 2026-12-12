import assert from 'node:assert/strict';
import {freelanceRate, subscriptions, payoff, comparePayoff, invoice, money} from '../assets/money.mjs';
const near = (a, b, e = 0.01) => assert.ok(Math.abs(a - b) <= e, `${a} ≉ ${b}`);

// Freelance rate: revenue = costs + income / (1 - tax%); hourly = revenue / billable hours.
const rate = {income: 36000, costs: 4000, tax: 30, weeks: 46, days: 5, hours: 7, billable: 60};
const r = freelanceRate(rate);
near(r.revenue, 55428.57); near(r.billableHours, 966); near(r.hourly, 57.38); near(r.day, 401.66); near(r.setAside, 15428.57);
near(freelanceRate({...rate, tax: 0, costs: 0, billable: 100}).hourly, 36000 / 1610);
assert.throws(() => freelanceRate({...rate, tax: 95}), /between/);
assert.throws(() => freelanceRate({...rate, billable: 0}), /between/);
assert.throws(() => freelanceRate({...rate, weeks: ''}), /Enter working weeks/);
assert.throws(() => freelanceRate({...rate, income: 'abc'}), /number/);

// Subscriptions: cycles converted to yearly; sorted; rarely used totalled.
const s = subscriptions([
  {name: 'A', price: 10, cycle: 'monthly', use: 'often'}, {name: 'B', price: 60, cycle: 'yearly', use: 'rarely'},
  {name: 'C', price: 2, cycle: 'weekly', use: 'rarely'}, {name: '', price: '', cycle: 'monthly', use: 'often'}]);
assert.equal(s.count, 3); near(s.yearly, 120 + 60 + 104); near(s.monthly, 284 / 12); near(s.reviewYearly, 164);
assert.deepEqual(s.items.map(x => x.name), ['A', 'C', 'B']);
assert.throws(() => subscriptions([{name: '', price: '', cycle: 'monthly', use: 'often'}]), /at least one/);
assert.throws(() => subscriptions([{name: 'X', price: -1, cycle: 'monthly', use: 'often'}]), /between/);
assert.throws(() => subscriptions([{name: '', price: 5, cycle: 'monthly', use: 'often'}]), /name/);

// Debt payoff: single debt, zero interest is exact division.
assert.equal(payoff([{name: 'Loan', balance: 1000, rate: 0, minimum: 100}], 100, 'avalanche').months, 10);
assert.equal(payoff([{name: 'Loan', balance: 1000, rate: 0, minimum: 100}], 300, 'avalanche').months, 4);
// One debt at 12%/yr, 100/month: standard amortisation ≈ 10.6 months → 11 months, ~58 interest.
const one = payoff([{name: 'Card', balance: 1000, rate: 12, minimum: 100}], 100, 'snowball');
assert.equal(one.months, 11); near(one.interest, 58.4, 1.5);
// Order: avalanche targets highest rate, snowball smallest balance.
const debts = [{name: 'Big high', balance: 5000, rate: 25, minimum: 100}, {name: 'Small low', balance: 500, rate: 5, minimum: 25}];
const cmp = comparePayoff(debts, 400);
assert.equal(cmp.snowball.order[0].name, 'Small low'); assert.equal(cmp.avalanche.order[0].name, 'Big high');
assert.ok(cmp.avalanche.interest <= cmp.snowball.interest, 'avalanche never costs more interest');
assert.ok(cmp.snowball.order[0].month < cmp.avalanche.order.find(o => o.name === 'Small low').month, 'snowball clears small debt sooner');
// Total paid = principal + interest.
near(cmp.avalanche.paid, 5500 + cmp.avalanche.interest, 0.02);
assert.throws(() => payoff(debts, 100, 'snowball'), /at least the sum/);
// Payment that never covers interest is reported, not looped forever.
const never = payoff([{name: 'Huge', balance: 100000, rate: 30, minimum: 10}], 10, 'avalanche');
assert.equal(never.months, null); assert.ok(never.remaining > 100000);
assert.equal(payoff([{name: 'Zero', balance: 0, rate: 10, minimum: 0}], 0, 'snowball').months, 0);

// Invoice: cents-rounded totals, tax, validation, no HTML interpretation in data.
const inv = invoice({seller: 'Me', client: '<b>Client</b>', number: '1', issued: '2026-12-01', due: '2026-12-15', currency: 'EUR', taxRate: 21,
  rows: [{description: 'Design', qty: 3, price: 33.333}, {description: 'Call', qty: 1, price: 50}, {description: '', qty: '', price: ''}]});
assert.equal(inv.lines.length, 2); near(inv.subtotal, 150); near(inv.tax, 31.5); near(inv.total, 181.5); assert.equal(inv.client, '<b>Client</b>');
assert.equal(invoice({...inv, sellerDetails: '', clientDetails: '', rows: [{description: 'x', qty: 1, price: 10}], taxRate: ''}).total, 10);
assert.throws(() => invoice({...inv, rows: [{description: 'x', qty: 1, price: 10}], due: '2026-11-01'}), /due date/);
assert.throws(() => invoice({...inv, rows: []}), /at least one line/);
assert.throws(() => invoice({...inv, seller: ' ', rows: [{description: 'x', qty: 1, price: 1}]}), /your name/);
assert.equal(money(1234.5, 'EUR'), '€1,234.50'); assert.equal(money(5, 'kr'), 'kr 5.00'); assert.equal(money(5, ''), '5.00');
console.log('PASS: freelance rate floor and set-aside; subscription cycles and review totals; debt avalanche vs snowball order, interest, caps and validation; invoice totals, tax and dates.');
