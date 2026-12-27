'use strict';

// The tools do not use analytics or network requests. Only the reader's light/dark choice is kept, on their own device.
document.querySelectorAll('[data-print]').forEach(button => {
  button.addEventListener('click', () => window.print());
});

const searchForm = document.querySelector('#search');
if (searchForm) {
  const input = document.querySelector('#guide-search');
  const cards = [...document.querySelectorAll('.filter-card')];
  const filters = [...document.querySelectorAll('[data-filter]')];
  const count = document.querySelector('#result-count');
  const empty = document.querySelector('#no-results');
  const params = new URLSearchParams(window.location.search);
  const topics = filters.map(button => button.dataset.filter);
  let topic = topics.includes(params.get('topic')) ? params.get('topic') : 'All';
  input.value = params.get('q') || '';

  function updateGuides() {
    const query = input.value.trim().toLocaleLowerCase();
    let visible = 0;
    for (const card of cards) {
      const matches = (topic === 'All' || card.dataset.category === topic)
        && query.split(/\s+/).every(term => card.dataset.search.includes(term));
      card.hidden = !matches;
      if (matches) visible += 1;
    }
    for (const button of filters) {
      button.setAttribute('aria-pressed', String(button.dataset.filter === topic));
    }
    count.textContent = `${visible} ${visible === 1 ? 'guide' : 'guides'}`;
    empty.hidden = visible !== 0;
    const url = new URL(window.location.href);
    if (topic !== 'All') url.searchParams.set('topic', topic);
    else url.searchParams.delete('topic');
    if (query) url.searchParams.set('q', input.value.trim());
    else url.searchParams.delete('q');
    window.history.replaceState(null, '', url.pathname + url.search + url.hash);
  }

  filters.forEach(button => button.addEventListener('click', () => {
    topic = button.dataset.filter;
    updateGuides();
  }));
  input.addEventListener('input', updateGuides);
  searchForm.addEventListener('submit', event => {
    event.preventDefault();
    updateGuides();
  });
  document.querySelector('#clear-search').addEventListener('click', () => {
    topic = 'All';
    input.value = '';
    updateGuides();
    input.focus();
  });
  updateGuides();
}

const money = new Intl.NumberFormat('en', {
  minimumFractionDigits: 2,
  maximumFractionDigits: 2,
});

function cents(input) {
  return Math.round(input.valueAsNumber * 100);
}

const budgetForm = document.querySelector('#budget-form');
if (budgetForm) {
  const fields = ['income', 'essentials', 'flexible', 'savings'].map(id => document.getElementById(id));
  const output = document.querySelector('#balance');
  const label = document.querySelector('#balance-label');
  const note = document.querySelector('#balance-note');
  const result = document.querySelector('.budget-result');

  function updateBudget(initial = false) {
    if (!budgetForm.checkValidity()) {
      output.textContent = '—';
      label.textContent = 'Check your figures';
      note.textContent = 'Enter non-negative amounts with no more than two decimal places.';
      result.classList.remove('negative');
      return false;
    }
    const [income, essentials, flexible, savings] = fields.map(cents);
    const balance = income - essentials - flexible - savings;
    output.textContent = money.format(balance / 100);
    label.textContent = balance < 0 ? 'Gap in the entered plan' : 'Room in this plan';
    result.classList.toggle('negative', balance < 0);
    note.textContent = initial
      ? 'Illustrative starting figures. Change them to explore your own plan.'
      : balance < 0
        ? 'Entered expenses and planned savings exceed entered income. Review the figures and timing.'
        : 'Income minus essential costs, flexible costs and planned savings. No returns are assumed.';
    return true;
  }

  budgetForm.addEventListener('submit', event => {
    event.preventDefault();
    updateBudget();
  });
  fields.forEach(input => input.addEventListener('input', () => updateBudget()));
  document.querySelector('#budget-clear').addEventListener('click', () => {
    fields.forEach(input => { input.value = '0'; });
    updateBudget();
    fields[0].focus();
  });
  document.querySelector('#budget-download').addEventListener('click', () => {
    if (!budgetForm.reportValidity() || !updateBudget()) return;
    const values = fields.map(cents);
    const rows = [
      ['Item', 'Monthly amount'],
      ['Income', (values[0] / 100).toFixed(2)],
      ['Essential costs', (values[1] / 100).toFixed(2)],
      ['Flexible costs', (values[2] / 100).toFixed(2)],
      ['Planned savings', (values[3] / 100).toFixed(2)],
      ['Unassigned balance', ((values[0] - values[1] - values[2] - values[3]) / 100).toFixed(2)],
    ];
    const blob = new Blob([rows.map(row => row.join(',')).join('\r\n') + '\r\n'], { type: 'text/csv;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const anchor = document.createElement('a');
    anchor.href = url;
    anchor.download = 'sakkemoto-monthly-plan.csv';
    document.body.append(anchor);
    anchor.click();
    anchor.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  });
  updateBudget(true);
}

const milestoneForm = document.querySelector('#milestone-form');
if (milestoneForm) {
  const target = document.querySelector('#target');
  const saved = document.querySelector('#saved');
  const contribution = document.querySelector('#contribution');
  const result = document.querySelector('#milestone-result');
  function updateMilestone() {
    if (!milestoneForm.checkValidity()) {
      result.textContent = 'Check the figures. The contribution must be at least 0.01.';
      return;
    }
    const remaining = Math.max(0, cents(target) - cents(saved));
    const amount = cents(contribution);
    if (!remaining) {
      result.textContent = 'The entered balance already meets this milestone.';
      return;
    }
    const times = Math.ceil(remaining / amount);
    const last = remaining - amount * (times - 1);
    result.textContent = `${money.format(remaining / 100)} remaining · ${times} ${times === 1 ? 'contribution' : 'contributions'}, up to ${money.format(amount / 100)} each. Final contribution: ${money.format(last / 100)}. No withdrawals or returns assumed.`;
  }
  milestoneForm.addEventListener('submit', event => {
    event.preventDefault();
    updateMilestone();
  });
  [target, saved, contribution].forEach(input => input.addEventListener('input', updateMilestone));
  updateMilestone();
}


// Copy only the public resource text selected by the reader.
document.querySelectorAll('[data-copy-target]').forEach(button => {
  button.addEventListener('click', async () => {
    const field = document.getElementById(button.dataset.copyTarget);
    const status = document.getElementById('copy-status');
    try {
      await navigator.clipboard.writeText(field.value);
      status.textContent = 'Copied. You can paste it into your reading list or message.';
    } catch {
      field.focus();
      field.select();
      status.textContent = 'The text is selected. Use your device’s Copy command.';
    }
  });
});

// Light or dark mode: remembered on this device only when the reader switches it.
document.querySelectorAll('[data-theme-toggle]').forEach(button => {
  const root = document.documentElement;
  const label = () => button.setAttribute('aria-label', root.dataset.theme === 'dark' ? 'Switch to light mode' : 'Switch to dark mode');
  label();
  button.addEventListener('click', () => {
    root.dataset.theme = root.dataset.theme === 'dark' ? 'light' : 'dark';
    try { localStorage.setItem('sakkemoto-theme', root.dataset.theme); } catch { /* storage unavailable */ }
    label();
  });
});
