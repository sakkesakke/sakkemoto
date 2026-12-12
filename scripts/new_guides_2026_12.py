#!/usr/bin/env python3
"""One-off: add five December 2026 guides that accompany the new money and freelance tools."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATE = '2026-12-12'
G = []

G.append(dict(id=70002, slug='freelance-hourly-rate', category='Online business', art='compare',
  title='How to Set Your Freelance Hourly Rate: Start from What You Need',
  seoTitle='How to Set Your Freelance Hourly Rate',
  focusKeyphrase='freelance hourly rate',
  description='Work out a freelance hourly rate from your income target, business costs, tax set-aside and the hours you can really bill. With a worked example and a free calculator.',
  sections=[
    ['Why copying an employee salary does not work', 'Many new freelancers take their old salary, divide it by the hours in a working year and use the result as their rate. That number is almost always too low. An employer pays for holidays, sick days, equipment, software, training, pension contributions and the time spent in meetings or waiting for the next task. As a freelancer you pay for all of that yourself, and you only earn money in the hours a client pays for. A rate that ignores this can feel fine in a busy month and leave you short over a whole year. A better starting point is to work backwards: decide what you need, then calculate the rate that covers it in the hours you can actually sell.'],
    ['Step 1: Decide what you want to earn for yourself', 'Start with the yearly amount you want for your own living costs, saving and buffer. This is not your revenue; it is what should be left for you after the business has paid its own costs and after you have put money aside for tax and contributions. If you are unsure, use your current monthly household budget multiplied by twelve, plus a realistic savings amount. Write it down as one number. You can test other targets later, but a rate without a target is just a guess.'],
    ['Step 2: Add the real costs of running your business', 'List the costs that exist only because you work for yourself: software subscriptions, a laptop and phone spread over their lifetime, insurance, accountancy, a website, training, travel, coworking space and payment fees. Many freelancers forget the small monthly items, which is why a yearly total works better than a guess. If you are unsure about a cost, include it as an estimate and label it. It is easier to lower your rate later than to explain to clients why it must go up because you forgot something.'],
    ['Step 3: Put money aside for tax and contributions', 'Income tax and social contributions for self-employed people differ widely between countries, income levels and business forms. Instead of guessing a precise figure, many freelancers use a set-aside percentage based on their tax authority’s information or their accountant’s advice. The free calculator on this site uses that approach: you enter a percentage and it calculates how much revenue you need so that your target income is left after the set-aside. It does not calculate your actual tax, and the right percentage for you should come from an official source or a professional.'],
    ['Step 4: Count the hours you can actually bill', 'This is where most rates go wrong. Start with the weeks you will really work after holidays, public holidays, sick days and quiet periods. Then estimate how much of your working time a client pays for. Finding clients, writing proposals, sending invoices, answering email and learning new skills all take time that nobody pays for directly. Surveys of freelancers suggest this is a large share: a 2026 Smallpdf survey of 397 freelancers reported an average of 204 hours a year spent on admin and paperwork alone, before counting sales and marketing. If you have no data yet, track one ordinary week and count the billable hours honestly.'],
    ['A worked example', 'Here is a fictional example. A designer wants 36,000 a year for herself, expects 4,000 in yearly business costs and sets aside 30% for tax and contributions. She plans to work 46 weeks a year, five days a week, seven hours a day: 1,610 working hours. She expects to bill 60% of that time, so 966 hours. To keep 36,000 after a 30% set-aside, she needs about 51,429 before the set-aside, plus 4,000 in costs: about 55,429 in revenue. Divided by 966 billable hours, her floor is about 57 an hour, or about 402 for a seven-hour day. If she could only bill half of her time, the floor would rise to about 69 an hour. The billable share changes the answer more than almost anything else.'],
    ['From a floor to a price', 'The number you calculate is a floor: below it, your own figures do not work. It is not automatically the price you should ask. What clients pay also depends on your experience, the market you work in, the value of the result for the client and how specialised your skills are. Look at what others in your field and region publish, ask peers and test a price on a small number of offers. If the market rate is far below your floor, that is useful information too: you may need fewer costs, more billable hours, a different type of client or a different offer.'],
    ['Check it again every few months', 'A rate is not a one-time decision. Costs change, your skills grow and your billable share becomes clearer once you track it. Put a reminder in your calendar to recalculate every quarter with real figures from your bookkeeping. When you raise your rate, tell existing clients early and explain what stays the same for them. And once the price is agreed, make the paperwork easy: a clear invoice with the right details helps you get paid on time.'],
  ],
  sectionLinks=[
    {'section': 3, 'before': 'Try your own figures in the free ', 'path': '/tools/freelance-rate-calculator/', 'text': 'freelance rate calculator', 'after': '; it shows the hourly rate, day rate and where the revenue goes.'},
    {'section': 0, 'before': 'If your income changes from month to month, also read ', 'path': '/freelancer-financial-resilience/', 'text': 'budgeting for freelancers with irregular income', 'after': '.'},
    {'section': 7, 'before': 'When the work is done, you can create a clean invoice with the ', 'path': '/tools/invoice-generator/', 'text': 'free invoice maker', 'after': '.'},
  ],
  takeaway='Calculate your floor from income target, costs, set-aside and billable hours, then use the market to decide how far above it to price your work.',
  sources=[
    ['Smallpdf: Freelancer Freedom Index, survey of 397 freelancers (2026)', 'https://smallpdf.com/blog/freelancer-freedom-index'],
    ['freelancermap: How many hours do freelancers work? (survey)', 'https://www.freelancermap.com/blog/freelancer-hours-survey/'],
  ]))

G.append(dict(id=70003, slug='debt-snowball-vs-avalanche', category='Money essentials', art='steps',
  title='Debt Snowball vs Debt Avalanche: How to Choose an Order',
  seoTitle='Debt Snowball vs Avalanche: Which to Choose',
  focusKeyphrase='debt snowball vs avalanche',
  description='Compare the debt snowball and debt avalanche methods: how each works, what the research says about motivation and interest, and how to test both with your own figures.',
  sections=[
    ['Two ways to order the same payments', 'When you have more than one debt and some money left after the minimum payments, you have to decide where the extra goes. Two methods are well known. With the debt avalanche, you pay the minimum on everything and put every extra amount towards the debt with the highest interest rate. With the debt snowball, you do the same but target the debt with the smallest balance first. In both methods, when one debt is cleared, the money you paid on it rolls on to the next one, so your monthly payment towards the debts stays the same while the number of debts shrinks.'],
    ['What the arithmetic says', 'If interest rates are fixed and you stick to the plan, paying the highest rate first never costs more interest than paying the smallest balance first. Interest is charged on balances, so reducing the most expensive balance fastest lowers the total cost. How big the difference is depends on your debts. When your smallest debt also has the highest rate, both methods give the same order. When a large debt carries the highest rate, the difference can be noticeable, and the snowball can also take a month or two longer to clear everything.'],
    ['What the research says about motivation', 'Debt repayment is not only arithmetic. In a 2012 study published in the Journal of Marketing Research, Kellogg School researchers David Gal and Blakeley McShane analysed how about 6,000 people in a debt settlement programme paid off their accounts. People who closed more individual accounts were more likely to eliminate their whole debt, regardless of how large those accounts were. Later experiments by economists Alexander Brown and Joanna Lahey also found that reaching small goals helped people keep going towards a bigger one. In other words, a quick first win can keep a plan alive, and a plan you keep following beats a slightly cheaper plan that you give up.'],
    ['How to choose for yourself', 'Start by listing every debt with its balance, interest rate and minimum payment. Then calculate both orders with the same total monthly payment and look at three numbers: how many months until you are debt-free, how much interest you pay in total, and when the first debt disappears. If the avalanche saves a meaningful amount and you are confident you will stick with it, it is usually the cheaper route. If the difference is small, or you know that visible progress helps you, the snowball may be the better plan for you. A mixed approach is also possible: clear one very small debt first for a quick win, then switch to the highest rate.'],
    ['A worked example', 'In a fictional example, someone has a credit card of 4,200 at 24.9%, a store card of 650 at 14.9%, a car loan of 6,800 at 7.4% and a personal loan of 2,100 at 11.9%, and can spend 500 a month on them in total. Paying the highest rate first clears everything in 33 months, with about 2,545 in total interest. Paying the smallest balance first takes 34 months and about 2,910 in interest, roughly 365 more. But the store card is gone in month 5 instead of month 25. Which matters more is a personal decision; the numbers simply make the trade-off visible.'],
    ['Before you start either plan', 'Check whether any debt has fees, penalty rates or a promotional rate that will end, because these change the picture. Keep paying every minimum on time; missing a payment usually costs more than any choice of order saves. Try not to add new debt while you are paying off the old, and keep a small buffer for unexpected costs so that one surprise does not send you back to the credit card. If repayments feel impossible, or you are choosing between debts and essentials such as rent or energy, contact a free, non-profit debt advice service in your country before you decide anything.'],
  ],
  sectionLinks=[
    {'section': 3, 'before': 'Compare both orders with your own figures in the free ', 'path': '/tools/debt-payoff-calculator/', 'text': 'debt payoff planner', 'after': '.'},
    {'section': 5, 'before': 'To build that small buffer, see ', 'path': '/emergency-fund-importance-start/', 'text': 'how to start an emergency fund', 'after': '.'},
    {'section': 5, 'before': 'Looking for money to put towards your debts? The ', 'path': '/tools/subscription-cost-calculator/', 'text': 'subscription cost checker', 'after': ' shows what recurring payments add up to.'},
  ],
  takeaway='Calculate both orders with the same monthly payment; choose the highest rate first if the saving matters to you, or the smallest balance first if quick wins keep you going.',
  sources=[
    ['Kellogg School of Management: The ‘snowball approach’ to debt (2012)', 'https://www.kellogg.northwestern.edu/news/blog/2012/08/07/the-snowball-approach-to-debt/'],
    ['NBER working paper: Small Victories, Creating Intrinsic Motivation in Savings and Debt Reduction (Brown and Lahey)', 'https://www.nber.org/system/files/working_papers/w20125/w20125.pdf'],
  ]))

G.append(dict(id=70004, slug='subscription-audit', category='Money essentials', art='time',
  title='A 30-Minute Subscription Audit: Find What You Pay For Every Month',
  seoTitle='How to Do a Subscription Audit in 30 Minutes',
  focusKeyphrase='subscription audit',
  description='Find every subscription you pay for, convert them to one monthly and yearly total, and decide calmly what to keep, pause or cancel. A 30-minute routine with a free checker.',
  sections=[
    ['Why subscriptions are easy to underestimate', 'Subscriptions are designed to be convenient. You sign up once, the payment runs automatically and the amount is usually small. That convenience is also why they are easy to lose track of. In a 2022 survey of 1,000 US adults commissioned by C+R Research, people first guessed they spent about 86 dollars a month on subscriptions; when they added them up item by item, the average was about 219 dollars. More than four in ten said they had forgotten about a subscription they were still paying for. The exact amounts will differ for you, but the pattern is common: a quick guess is lower than the real total.'],
    ['Step 1: Collect everything in one list (10 minutes)', 'Open your bank and card statements for the last three months and note every payment that repeats. Then check your phone’s app store subscriptions page, your email for words such as “renewal”, “receipt” or “your plan”, and any accounts you pay for through a partner or family member. Include the obvious ones such as streaming, music and phone plans, but also software, cloud storage, memberships, news sites, delivery passes, apps and annual renewals that only show up once a year. Annual subscriptions are the easiest to forget because you do not see them on a monthly statement.'],
    ['Step 2: Turn them into one monthly and yearly figure (5 minutes)', 'A weekly charge, a monthly charge and a yearly charge are hard to compare in your head. Convert everything to the same period: multiply weekly charges by 52, monthly charges by 12 and quarterly charges by 4 to get a yearly figure, then divide by 12 for a monthly figure. Sorting the list from largest to smallest yearly cost usually changes how it feels. A 9 a month service is 108 a year; three of those together are more than many people expect.'],
    ['Step 3: Mark how often you really use each one (5 minutes)', 'Next to each subscription, write often, sometimes or rarely. Be honest and use your recent behaviour, not your intentions. A fitness app you plan to use in January counts as rarely if you have not opened it since summer. This is not a judgement of what is worth it. Some rarely used subscriptions are still worth keeping, such as insurance-like services or something you use intensively for a short period each year. The goal is simply to see where your money goes without thinking about it.'],
    ['Step 4: Decide: keep, pause, downgrade or cancel (10 minutes)', 'For each rarely used item, look at the alternatives. Many services offer a cheaper plan, an ad-supported version, a pause option or a family plan that can be shared. Rotating streaming services, keeping one at a time and switching when you have finished what you wanted to watch, can cut costs without giving anything up for good. Before you cancel, check the notice period, whether an annual plan can be refunded, and what happens to any data or files you keep there. Download what you need first. If you decide to keep something, that is fine; you are now choosing it instead of paying by default.'],
    ['Make it a yearly habit', 'Prices for subscriptions change, and free trials quietly turn into paid plans. A short review once or twice a year keeps the list accurate. Two habits help: when you start a free trial, put the end date in your calendar immediately, and keep your list somewhere you will find it again. If you are working on a monthly budget, add the subscription total as its own line so it stays visible. The money you free up does not have to disappear into general spending either; you can direct it to a savings milestone or to paying off debt.'],
  ],
  sectionLinks=[
    {'section': 2, 'before': 'The free ', 'path': '/tools/subscription-cost-calculator/', 'text': 'subscription cost checker', 'after': ' does this conversion for you and highlights the ones you rarely use.'},
    {'section': 5, 'before': 'To give that money a job, try the ', 'path': '/tools/#budget-planner', 'text': 'monthly budget planner', 'after': ' or the debt payoff planner.'},
    {'section': 3, 'before': 'If some spending happens on autopilot, read ', 'path': '/spending-habits-psychology-of-spending-control/', 'text': 'how to identify spending triggers without judging yourself', 'after': '.'},
  ],
  takeaway='List every recurring payment, convert it to a yearly figure, mark what you rarely use and make an active choice for each one.',
  sources=[
    ['CNBC: Most consumers underestimate monthly subscription costs by at least $100, study says (2022)', 'https://www.cnbc.com/2022/09/06/consumers-underestimate-monthly-subscription-costs-by-at-least-100.html'],
  ]))

G.append(dict(id=70005, slug='what-to-put-on-an-invoice', category='Online business', art='plan',
  title='What to Put on an Invoice: A Checklist for Freelancers',
  seoTitle='What to Put on an Invoice: Freelancer Checklist',
  focusKeyphrase='what to put on an invoice',
  description='The details a freelance invoice usually needs, from invoice number to VAT, plus the extras that help you get paid on time. With EU and UK references and a free invoice maker.',
  sections=[
    ['Why the details matter', 'An invoice is a request for payment and, in many countries, also a tax document. If it misses a required detail, a business client may not be able to process it or reclaim the tax on it, and your payment can be delayed while you send a corrected version. The exact rules depend on where you and your client are based and whether you are registered for VAT or a similar sales tax. This checklist covers the details that are commonly required and the extras that make paying you easy. Always check your own tax authority’s list before you rely on it.'],
    ['The basics almost every invoice needs', 'Show clearly that the document is an invoice. Give it a unique invoice number; in the EU, VAT invoices need a sequential number, so 2026-001, 2026-002 and so on works well. Add the date of issue. Include your name or business name and address, and the client’s name and address. Describe what you delivered and in what quantity, with the price per unit and the total. State the total amount due and when it must be paid. On the UK government’s guidance page, for example, the basics include a unique identification number, your business name and contact details, the client’s details, a description, dates, amounts and the total owed.'],
    ['If you are registered for VAT', 'VAT-registered businesses need more information. Under the EU rules summarised by the European Commission, a full VAT invoice also includes your VAT identification number, the unit price excluding VAT, the VAT rate, the VAT amount and a breakdown by rate if more than one applies. In some situations the client’s VAT number is required too, for example when the client has to account for the VAT under the reverse-charge rule, in which case the words “reverse charge” must appear on the invoice. Exempt supplies need a reference to the exemption. Member states can add their own requirements, so check your national tax authority as well.'],
    ['Extras that help you get paid on time', 'Some details are not always legally required but make a big practical difference. Add your payment details, such as the account name and number your client should pay into, and double-check them before sending. Include the client’s purchase order number or reference if they gave you one, because many businesses cannot pay an invoice without it. Name a contact person. Write the payment term clearly, for example “Payment within 14 days”, and use the same term you agreed before starting the work. A short line of thanks does no harm either.'],
    ['Common mistakes to avoid', 'Reusing or skipping invoice numbers makes your bookkeeping harder to check. Vague descriptions such as “work done” invite questions; say what was delivered, ideally in the words of your agreement. Forgetting the due date leaves the client to decide when to pay. Charging VAT when you are not registered, or forgetting it when you are, causes corrections later. Sending the invoice to a general email address instead of the person or department that approves payments can add weeks. Finally, keep a copy of every invoice you send; most tax authorities require you to keep records for several years.'],
    ['A simple routine', 'Send the invoice as soon as the work is delivered, or at the moments agreed in your contract for longer projects. Keep a simple list of sent invoices with their number, date, amount and due date, and check it once a week. If a payment is late, send a friendly reminder with the invoice attached shortly after the due date, then follow up by phone if needed. Many countries also have late-payment rules that allow interest or compensation on business invoices; your government’s business pages explain what applies to you.'],
  ],
  sectionLinks=[
    {'section': 1, 'before': 'You can fill in these details and save a clean PDF with the free ', 'path': '/tools/invoice-generator/', 'text': 'invoice maker', 'after': '. Nothing you type is uploaded.'},
    {'section': 3, 'before': 'Not sure what to charge in the first place? See ', 'path': '/freelance-hourly-rate/', 'text': 'how to set your freelance hourly rate', 'after': '.'},
    {'section': 5, 'before': 'To agree on deliverables and review rounds before you start, use the ', 'path': '/tools/project-brief-builder/', 'text': 'project brief builder', 'after': '.'},
  ],
  takeaway='Use a unique sequential number, both parties’ details, a clear description, amounts, tax where it applies, a due date and your payment details, and check your own tax authority’s list.',
  sources=[
    ['European Commission: VAT invoicing rules', 'https://taxation-customs.ec.europa.eu/taxation/vat/vat-businesses/vat-invoicing_en'],
    ['GOV.UK: Invoices, what they must include', 'https://www.gov.uk/invoicing-and-taking-payment-from-customers/invoices-what-they-must-include'],
    ['Office of the Small Business Commissioner (UK): Check your invoice', 'https://www.smallbusinesscommissioner.gov.uk/?p=35'],
  ]))

G.append(dict(id=70006, slug='50-30-20-budget-rule', category='Money essentials', art='build',
  title='The 50/30/20 Budget Rule: A Starting Point, Not a Verdict',
  seoTitle='The 50/30/20 Budget Rule, Explained Simply',
  focusKeyphrase='50/30/20 budget rule',
  description='How the 50/30/20 budget rule splits take-home pay into needs, wants and savings, when it helps, when it does not fit, and how to adapt the percentages to your situation.',
  sections=[
    ['What the rule says', 'The 50/30/20 rule divides your take-home pay into three groups: about 50% for needs, about 30% for wants and about 20% for savings and paying off debt beyond the minimum payments. It was popularised by Elizabeth Warren and her daughter Amelia Warren Tyagi in their 2005 book All Your Worth: The Ultimate Lifetime Money Plan. Its appeal is simplicity. Instead of tracking dozens of categories, you only need to know which of three groups a cost belongs to and roughly how large each group is compared with your income.'],
    ['Needs, wants and savings in practice', 'Needs are the costs you would still have to pay if you cut everything optional: housing, energy, basic groceries, insurance, transport to work, childcare and the minimum payments on debts. Wants are the things you choose: eating out, streaming, hobbies, holidays, upgrades and most shopping. Savings and debt repayment include an emergency fund, saving for a goal, pension contributions you arrange yourself and any extra payments on debts. Some items sit on the border. A phone is a need, but the most expensive plan may be partly a want. Decide once how you will count these and stay consistent.'],
    ['How to try it in four steps', 'First, use your monthly take-home pay: the amount that actually arrives after tax and deductions. Second, list your fixed and regular costs for one month and put each in needs, wants or savings. Third, add up each group and compare it with 50%, 30% and 20% of your take-home pay. Fourth, look at the biggest gap and decide on one change, not ten. For example, someone who takes home 2,400 a month would aim for about 1,200 on needs, 720 on wants and 480 on savings and extra debt payments. This is a fictional example to show the arithmetic, not a target for your situation.'],
    ['When the rule does not fit', 'For many people, needs alone take more than half of their income, especially when rent is high, income is low or there are children at home. That does not mean you are doing something wrong. In that case the rule is still useful as a mirror: it shows that the pressure comes from fixed costs, not from small treats. The percentages can also be adjusted. Some people use 60/20/20 or 70/20/10 for a while; others choose a higher savings share when they are paying off expensive debt. The point is to choose your split on purpose and look at it again when your situation changes.'],
    ['Limits to keep in mind', 'The rule is a rough guide, not an assessment of your finances. It says nothing about how large your emergency fund should be, which debts to pay first or whether your housing costs are sustainable over time. With irregular income, a monthly percentage can be misleading; a budget based on a conservative baseline month often works better. And because the rule is so simple, it can hide details: two people with the same percentages can have very different risks. Use it to start a conversation with yourself or your household, then fill in the details with a real monthly plan.'],
    ['Turning the split into a plan', 'Once you know your rough split, turn the savings part into something concrete. Decide where the money goes on payday, for example a fixed transfer to a separate savings account, so it does not depend on what is left at the end of the month. Pick one savings milestone, such as a first emergency buffer, and one review moment each month. If debts are part of your 20%, decide which order you will pay them in. Then check after three months whether the plan still matches how you actually live.'],
  ],
  sectionLinks=[
    {'section': 2, 'before': 'Put your own figures into the free ', 'path': '/tools/#budget-planner', 'text': 'monthly budget planner', 'after': ' to see what is left after needs, wants and savings.'},
    {'section': 4, 'before': 'For income that changes every month, read ', 'path': '/freelancer-financial-resilience/', 'text': 'budgeting for freelancers with irregular income', 'after': '.'},
    {'section': 5, 'before': 'If part of your 20% goes to debt, compare repayment orders in the ', 'path': '/tools/debt-payoff-calculator/', 'text': 'debt payoff planner', 'after': '.'},
  ],
  takeaway='Sort one month of costs into needs, wants and savings, compare them with 50/30/20, and adjust the split on purpose instead of treating it as a pass or fail test.',
  sources=[
    ['Experian: What is the 50/30/20 budget rule?', 'https://experian.com/blogs/ask-experian/what-is-the-50-30-20-rule'],
    ['Fortune: How to budget with the 50/30/20 rule', 'https://fortune.com/article/how-to-budget-50-30-20-rule/'],
  ]))


def main():
    path = ROOT/'content/articles.json'
    articles = json.loads(path.read_text())
    existing = {a['slug'] for a in articles}
    for g in G:
        if g['slug'] in existing:
            continue
        g.update(originalDate=DATE, modifiedDate=DATE, originalGuid='https://sakkemoto.com/'+g['slug']+'/')
        articles.append(g)
    path.write_text(json.dumps(articles, ensure_ascii=False, indent=2)+'\n')
    m = ROOT/'content/migration.json'
    manifest = json.loads(m.read_text())
    manifest['selectedArticleCount'] = len(articles)
    m.write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n')
    for g in G:
        print(g['slug'], len(' '.join(p for _, p in g['sections']).split()), 'words', len(g['seoTitle']+' · Sakkemoto'), 'title chars')


if __name__ == '__main__':
    main()
