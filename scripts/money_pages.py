"""Money and freelance tools: page templates, explanations and hub cards."""
import hashlib, html, json
from pathlib import Path
H = html.escape
ROOT = Path(__file__).resolve().parents[1]


def inp(id, label, type='number', hint='', **attrs):
    if type == 'number':
        attrs = {'min': '0', 'step': '0.01', 'inputmode': 'decimal', **attrs}
    a = ' '.join(f'{k.replace("_", "-")}="{H(str(v), quote=True)}"' for k, v in attrs.items())
    hint_html = f'<span class="field-hint" id="{id}-hint">{H(hint)}</span>' if hint else ''
    described = f' aria-describedby="{id}-hint"' if hint else ''
    return f'<div class="plan-field"><label for="{id}">{H(label)}</label>{hint_html}<input id="{id}" name="{id}" type="{type}" {a}{described}></div>'


def area(id, label, rows=3, hint=''):
    hint_html = f'<span class="field-hint">{H(hint)}</span>' if hint else ''
    return f'<div class="plan-field"><label for="{id}">{H(label)}</label>{hint_html}<textarea id="{id}" name="{id}" rows="{rows}" maxlength="600"></textarea></div>'


def forms(kind):
    if kind == 'rate':
        return ('<fieldset><legend>What you want to earn</legend>'
                + inp('income', 'Target yearly income for yourself', hint='What you want left after business costs and your set-aside.', max=1e9)
                + inp('costs', 'Yearly business costs', hint='Software, equipment, insurance, accountant, training, travel.', max=1e9)
                + inp('tax', 'Set-aside for tax and contributions (%)', hint='Your own estimate. Check the real rate for your country and situation.', max=90)
                + '</fieldset><fieldset><legend>Your working time</legend><div class="field-pair">'
                + inp('weeks', 'Working weeks per year', hint='After holidays, sick days and slow weeks.', min=1, max=52, step=1)
                + inp('days', 'Working days per week', min=1, max=7, step=0.5)
                + '</div><div class="field-pair">'
                + inp('hours', 'Hours per working day', min=0.5, max=24, step=0.5)
                + inp('billable', 'Billable share of your time (%)', hint='The rest goes to admin, sales and learning.', min=1, max=100, step=1)
                + '</div></fieldset>')
    if kind == 'subs':
        return '<p class="field-hint">One row per subscription. Rows without a name and price are ignored.</p><div data-rows></div>'
    if kind == 'debt':
        return ('<p class="field-hint">One row per debt. Use the yearly interest rate from your statement (APR) and the current minimum payment.</p><div data-rows></div>'
                + inp('payment', 'Total you can pay towards these debts each month', hint='At least the sum of the minimum payments.', max=1e10))
    return ('<fieldset><legend>From</legend>' + inp('seller', 'Your name or business name', 'text', maxlength=120, autocomplete='organization')
            + area('sellerDetails', 'Your address and contact details', 3, 'Add any tax or business registration numbers your country requires.') + '</fieldset>'
            + '<fieldset><legend>Bill to</legend>' + inp('client', 'Client name', 'text', maxlength=120) + area('clientDetails', 'Client address', 3) + '</fieldset>'
            + '<fieldset><legend>Invoice details</legend><div class="field-pair">' + inp('number', 'Invoice number', 'text', maxlength=40) + inp('currency', 'Currency code', 'text', hint='For example EUR, USD or GBP.', maxlength=3, autocomplete='off') + '</div>'
            + '<div class="field-pair">' + inp('issued', 'Invoice date', 'date') + inp('due', 'Due date', 'date') + '</div></fieldset>'
            + '<fieldset><legend>Lines</legend><div data-rows></div></fieldset>'
            + '<fieldset><legend>Tax</legend><div class="field-pair">' + inp('taxLabel', 'Tax name', 'text', hint='For example VAT, GST or sales tax. Leave the rate at 0 if none applies.', maxlength=30) + inp('taxRate', 'Tax rate (%)', max=100) + '</div></fieldset>'
            + area('notes', 'Payment terms and notes', 4, 'Payment details, terms or a thank-you line.'))


TOOLS = [
    dict(kind='rate', slug='freelance-rate-calculator', title='Freelance Hourly Rate Calculator',
         label='Freelance rate calculator', question='What should I charge per hour?',
         description='Work out the minimum hourly and day rate you need as a freelancer, from your target income, business costs, tax set-aside and billable hours. Free, no sign-up.',
         intro='Start from what you need, not from a guess. See the hourly and day rate that covers your income, costs and set-aside, based on the hours you can really bill.',
         guide='/freelance-hourly-rate/', guide_label='Read: how to set a freelance rate you can live on',
         method='Revenue needed = yearly business costs + target income ÷ (1 − set-aside % ÷ 100). Billable hours = working weeks × days per week × hours per day × billable share. Minimum hourly rate = revenue needed ÷ billable hours. Day rate = hourly rate × hours per day. The set-aside is a single percentage you choose; real tax is usually progressive and depends on your country.',
         example='A fictional designer wants 36,000 a year for herself, has 4,000 in business costs and sets aside 30%. She works 46 weeks of 5 days of 7 hours, and bills 60% of that time: 966 hours. She needs about 55,429 in revenue, so her floor is about 57.38 an hour or 401.66 a day.',
         faq=[('Is this the rate I should charge?', 'It is a floor: the rate below which your own figures do not work. What clients will pay depends on your market, experience and the value of the work. Many freelancers charge above this floor.'),
              ('Why is the billable share so important?', 'Admin, sales, invoicing and learning take time that nobody pays for directly. If you bill 60% of your working hours, every billable hour has to cover the other 40% too.'),
              ('Does this calculate my tax?', 'No. It uses the percentage you enter. Tax rules differ by country, income level and business form. Check with your tax authority or an accountant.')],
         actions='csv'),
    dict(kind='subs', slug='subscription-cost-calculator', title='Subscription Cost Calculator',
         label='Subscription cost checker', question='What do my subscriptions really cost?',
         description='List your streaming, app and membership subscriptions and see what they cost per month and per year, sorted by size, with rarely used ones highlighted.',
         intro='Small amounts add up quietly. Put your subscriptions side by side, convert them to one monthly and yearly figure, and mark the ones you hardly use.',
         guide='/subscription-audit/', guide_label='Read: a 30-minute subscription audit',
         method='Each price is converted to a yearly amount: weekly × 52, monthly × 12, quarterly × 4, yearly × 1. The monthly figure is the yearly amount ÷ 12. Subscriptions are sorted from largest to smallest yearly cost. Subscriptions you mark as “rarely” are added up separately as a review list.',
         example='The fictional example lists six subscriptions. Together they cost about 46 a month, or 552 a year. Two of them are marked as rarely used and account for about 168 a year.',
         faq=[('Does this cancel anything?', 'No. It only adds up the figures you enter. Check each provider’s cancellation terms, notice periods and any annual-plan conditions before you cancel.'),
              ('Where do I find all my subscriptions?', 'Look through two or three months of bank and card statements, your phone’s app store subscriptions page and your email for words like “renewal” or “receipt”.'),
              ('Is “rarely used” a judgement?', 'No. You decide what counts as rarely. The tool only groups those entries so you can review them.')],
         actions='csv'),
    dict(kind='debt', slug='debt-payoff-calculator', title='Debt Payoff Calculator: Snowball vs Avalanche',
         label='Debt payoff planner', question='Which debt should I pay off first?',
         description='Compare the debt snowball and debt avalanche methods with your own balances, rates and monthly budget. See months to debt-free, total interest and payoff order.',
         intro='Two well-known ways to order extra payments, side by side. Enter your debts and one monthly budget, and see how long each order takes and what it costs in interest.',
         guide='/debt-snowball-vs-avalanche/', guide_label='Read: snowball or avalanche, how to choose',
         method='Each month, interest is added to every balance at the yearly rate ÷ 12. The minimum payment goes to every debt. Whatever is left of your monthly budget goes to one target debt: the highest interest rate first (avalanche) or the smallest starting balance first (snowball). When a debt is cleared, its payment rolls on to the next one. Rates are treated as fixed. Fees, penalties and promotional rates are not modelled. The calculation stops after 50 years.',
         example='The fictional example has a credit card, a store card, a car loan and a personal loan: 13,750 in total, with 500 a month to spend on them. Paying the highest rate first clears everything in 33 months and costs about 365 less interest. Paying the smallest balance first takes 34 months, but clears the store card in month 5 instead of month 25.',
         faq=[('Which method is better?', 'With fixed rates, highest-rate-first never costs more interest. Smallest-balance-first gives quicker visible wins, which some people find easier to stick with. The best plan is the one you will keep paying.'),
              ('Is this financial advice?', 'No. It is arithmetic on the figures you enter. If you are struggling with repayments, a free, non-profit debt advice service in your country can look at your full situation.'),
              ('Why does it say “more than 50 years”?', 'Your monthly payment does not reduce the balance faster than interest adds to it. Check the rates and minimum payments, or how much you can put towards the debts.')],
         actions='csv'),
    dict(kind='invoice', slug='invoice-generator', title='Free Invoice Generator: Print or Save as PDF',
         label='Free invoice maker', question='How do I make a simple invoice?',
         description='Create a clean invoice in your browser: your details, client, line items, tax and payment terms. Print it or save it as a PDF. Free, no account, nothing uploaded.',
         intro='Fill in the details once and get a tidy invoice to print or save as a PDF. Your details stay in this browser tab; nothing is uploaded or stored.',
         guide='/what-to-put-on-an-invoice/', guide_label='Read: what to put on an invoice',
         method='Each line total is quantity × unit price, rounded to cents. The subtotal adds the lines. Tax = subtotal × tax rate ÷ 100, rounded to cents. Total due = subtotal + tax. Amounts are shown in the currency code you enter. The tool does not check whether your invoice meets the legal requirements in your country.',
         example='The fictional studio invoices a bakery for a logo, a business card layout and two extra revision hours: a subtotal of 680, 21% VAT of 142.80 and 822.80 due within 14 days.',
         faq=[('Is my information saved or sent anywhere?', 'No. The invoice is built in your open browser tab. Closing or refreshing the page clears it. When you save as PDF, the file is created by your own browser.'),
              ('How do I save it as a PDF?', 'Press “Print or save as PDF” and choose “Save as PDF” (or “Microsoft Print to PDF”) as the printer. Only the invoice is printed, without the form.'),
              ('Does this make my invoice legally valid?', 'Requirements differ by country: for example, VAT-registered businesses in the EU must show certain details. Check your tax authority’s list of required invoice details.')],
         actions='print'),
]


def tool_cards():
    cards = ''.join(f'<article class="guide-card tool-card"><div class="card-copy"><p class="eyebrow">{H(t["question"])}</p><h3><a href="/tools/{t["slug"]}/">{H(t["label"])}</a></h3><p>{H(t["intro"])}</p><a class="text-link" href="/tools/{t["slug"]}/">Open the {H(t["label"].lower())}</a></div></article>' for t in TOOLS)
    return f'<section class="wrap section-tight" aria-labelledby="money-tools-title"><p class="eyebrow">NEW</p><h2 id="money-tools-title">Money and freelance tools.</h2><p>Four free calculators for pricing your work, checking subscriptions, planning debt repayments and sending a clean invoice.</p><div class="card-grid two-up">{cards}</div></section>'


def build_pages(shell, write, origin):
    version = hashlib.sha256((ROOT/'assets/money.mjs').read_bytes()).hexdigest()[:12]
    for t in TOOLS:
        route = '/tools/'+t['slug']+'/'
        faqs = ''.join(f'<section><h3>{H(q)}</h3><p>{H(a)}</p></section>' for q, a in t['faq'])
        actions = ('<button class="button" type="button" data-print>Print or save as PDF</button>' if t['actions'] == 'print'
                   else '<button class="quiet-button" type="button" data-print>Print</button><button class="button" type="button" data-csv disabled>Download CSV</button>')
        clear_label = 'Start a blank invoice' if t['kind'] == 'invoice' else 'Clear and use my own figures'
        body = f'''<header class="wrap page-intro"><div class="breadcrumb"><a href="/tools/">All free tools</a> / Money and freelance</div><p class="eyebrow">{H(t['question'])}</p><h1>{H(t['label'])}</h1><p>{H(t['intro'])}</p><p class="plan-privacy">Free. No account. Your entries stay in this tab and are not saved or sent.</p></header>
<section class="wrap money-layout money-{t['kind']}" data-money-tool="{t['kind']}"><div class="tool-panel money-form"><h2>Your figures</h2><noscript><p>This interactive tool needs JavaScript. The method and example below can also be used on paper.</p></noscript><p class="example-note">The tool opens with a fictional example. <button class="quiet-button" type="button" data-clear>{clear_label}</button> <button class="quiet-button" type="button" data-example>Reload the example</button></p><form novalidate>{forms(t['kind'])}<div class="form-actions"><button class="button" type="submit">Update</button></div></form></div>
<div class="tool-panel money-result"><h2>{'Preview' if t['kind'] == 'invoice' else 'Your result'}</h2><p class="money-status" data-status role="status" aria-live="polite">Loading the example…</p><div data-result class="result-body"></div><div class="form-actions result-actions">{actions}</div><p class="small muted">General arithmetic on the figures you enter. Not personal financial, tax or legal advice.</p><a class="text-link" href="{H(t['guide'], quote=True)}">{H(t['guide_label'])}</a></div></section>
<article class="wrap info-content plan-explanation"><section><h2>How the result is worked out</h2><p>{H(t['method'])}</p></section><section><h2>The worked example</h2><p>{H(t['example'])}</p></section><section><h2>Questions</h2>{faqs}</section><section><h2>More free tools</h2><p>Try the <a href="/tools/">monthly budget planner and the other free tools</a>, or browse the <a href="/guides/">practical guides</a>.</p></section></article>'''
        schema = {'@context': 'https://schema.org', '@type': 'WebApplication', 'name': t['label'], 'url': origin+route, 'description': t['description'],
                  'applicationCategory': 'FinanceApplication', 'operatingSystem': 'Any browser with JavaScript', 'browserRequirements': 'Requires JavaScript',
                  'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'}, 'publisher': {'@type': 'Organization', 'name': 'Sakkemoto', 'url': origin+'/'}}
        faq_schema = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in t['faq']]}
        ld = ''.join('<script type="application/ld+json">'+json.dumps(x).replace('<', '\\u003c')+'</script>' for x in (schema, faq_schema))
        page = shell(t['title'], t['description'], body, route, 'tools').replace('</head>', f'<script type="module" src="/assets/money.mjs?v={version}"></script>{ld}</head>')
        write('tools/'+t['slug']+'/index.html', page)
