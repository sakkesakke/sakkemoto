#!/usr/bin/env python3
"""Restore three guides Google still shows and shorten the QuickTools offer (27 December 2026).

Safe to run again: existing entries are replaced, not duplicated.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DAY = '2026-12-27'

BOOKS = {
 'id': 44765, 'slug': 'money-mindset-books-2025',
 'title': '7 Personal Finance Books, Matched to Your Question',
 'seoTitle': '7 Best Personal Finance Books for Beginners',
 'description': 'Seven personal finance books compared by the question they answer: spending, habits, debt, investing or business cash. Includes two 2025 releases.',
 'category': 'Money essentials', 'art': 'chapter', 'originalDate': DAY, 'modifiedDate': DAY,
 'focusKeyphrase': 'personal finance books 2025',
 'sections': [
  ['Choose by question, not by ranking', 'The best money book is the one that answers the question you have now. Someone who avoids opening bank statements needs a different book from someone comparing index funds. Use the table to find your question, then read the short note on that book. Two of the seven are 2025 releases: a new book by Morgan Housel and a revised edition of The Simple Path to Wealth.'],
  ['The Psychology of Money, by Morgan Housel', 'Published by Harriman House in 2020, 256 pages. Its starting point is that doing well with money has more to do with behaviour than with knowledge. It is told in short, separate stories, so you can read one chapter in an evening. Choose it if you know what you should do but keep doing something else. Skip it if you want a step-by-step budget: this is a book about thinking, not a workbook.'],
  ['The Art of Spending Money, by Morgan Housel', 'Published in October 2025, 256 pages in the Portfolio hardcover. Most money books are about earning and saving; this one is about using money well. It offers no budgets or hacks, and looks instead at envy, status and what you really enjoy. Choose it if you save well but feel guilty or unsure when you spend. If money is very tight this month, start with a practical budget first.'],
  ['I Will Teach You to Be Rich, by Ramit Sethi', 'The second edition is built as a six-week programme covering bank accounts, credit cards, debt, saving and simple investing. Choose it if you like clear instructions and a direct tone. The accounts and products are mainly American, so readers elsewhere should treat those parts as an idea to translate rather than instructions to copy.'],
  ['Your Money or Your Life, by Vicki Robin and Joe Dominguez', 'A classic nine-step programme, revised in 2018 with newer topics such as index funds, side work and tracking your finances online. It asks you to look at what you spend in relation to the life you want. Choose it if you are asking how much is enough, or wondering whether your job and your spending fit together. It asks for patience, because tracking is part of the method.'],
  ['The Simple Path to Wealth, by JL Collins', 'First published in 2016; the revised and expanded edition came out in May 2025. It grew out of letters to the author’s daughter and argues for a simple investing plan with few decisions. Choose it if investing feels too complicated to begin. The examples follow the American market and its tax accounts, so check what is available and how it is taxed where you live. All investing carries risk, and you can lose money.'],
  ['The Little Book of Common Sense Investing, by John C. Bogle', 'Bogle founded Vanguard, a large provider of index funds, so he is not a neutral voice, but he explains his reasoning clearly. The updated edition from 2017 makes the case for low-cost index funds and shows how fees reduce what investors keep. Choose it if you want to understand why costs matter before you compare funds.'],
  ['Profit First, by Mike Michalowicz', 'For freelancers and small business owners. Its idea is to set profit aside from each payment first and run the business on what is left, using separate bank accounts. Choose it if money comes in but never seems to stay. Before you copy the percentages, set aside what you owe in tax and ask an accountant whether the method fits your situation.'],
  ['Read one book and change one thing', 'Reading five money books in a row can feel like progress while nothing changes. Try this instead: pick one book, read for twenty minutes a day and write down a single action. Do it before you open the next book. For example, a reader of Your Money or Your Life might track every expense for two weeks. A reader of Profit First might open one separate account for tax.'],
  ['Read them for less', 'You do not need to buy all seven. Many libraries lend them on paper, as e-books or as audiobooks, and older editions are often easy to find second-hand. For The Simple Path to Wealth and I Will Teach You to Be Rich, look for the newer edition, because figures and products change.'],
  ['How this list was made', 'We chose these books because each one answers a different beginner question, and checked the publication details with publishers and booksellers in December 2026. The notes describe the subject and approach of each book; they are not test results or star ratings. The links on this page are ordinary links. Sakkemoto earns nothing from them.'],
 ],
 'table': {'section': 0, 'head': ['Your question', 'Start with'], 'rows': [
  ['Why do I keep making the same money mistakes?', 'The Psychology of Money'],
  ['How do I spend without guilt or regret?', 'The Art of Spending Money (2025)'],
  ['Can someone just give me a plan?', 'I Will Teach You to Be Rich'],
  ['How much is enough for me?', 'Your Money or Your Life'],
  ['How do I start investing simply?', 'The Simple Path to Wealth (2025 edition)'],
  ['Why do fund costs matter?', 'The Little Book of Common Sense Investing'],
  ['Why does my business never keep any cash?', 'Profit First']]},
 'sectionLinks': [
  {'section': 1, 'before': 'Related guide: ', 'path': '/spending-habits-psychology-of-spending-control/', 'text': 'understand your spending triggers', 'after': '.'},
  {'section': 2, 'before': 'Related guide: ', 'path': '/mindful-spending-plan/', 'text': 'make a mindful spending plan', 'after': '.'},
  {'section': 3, 'before': 'Prefer to start today? Use the free ', 'path': '/tools/#budget-planner', 'text': 'monthly budget planner', 'after': '.'},
  {'section': 4, 'before': 'Related guide: ', 'path': '/long-term-financial-goals/', 'text': 'set long-term financial goals', 'after': '.'},
  {'section': 7, 'before': 'Work out what to charge with the free ', 'path': '/tools/freelance-rate-calculator/', 'text': 'freelance rate calculator', 'after': '.'},
 ],
 'takeaway': 'Pick the one question in the table that sounds most like you. Borrow that book, and write down one action before you open another.',
 'sources': [
  ['Pan Macmillan: The Psychology of Money', 'https://www.panmacmillan.com/authors/morgan-housel/the-psychology-of-money/9780857197689'],
  ['Penguin Random House: The Art of Spending Money', 'https://www.penguinrandomhouse.com/books/741239/the-art-of-spending-money-by-morgan-housel/9780593716625/'],
  ['Hachette UK: I Will Teach You to Be Rich (2nd edition)', 'https://www.hachette.co.uk/titles/ramit-sethi/i-will-teach-you-to-be-rich-2nd-edition/9781529306583/'],
  ['Penguin Random House: Your Money or Your Life', 'https://www.penguinrandomhouse.com/books/303637/your-money-or-your-life-by-vicki-robin-and-joe-dominguez-foreword-by-mr-money-mustache/9780143115762/'],
  ['Simon & Schuster: The Simple Path to Wealth', 'https://www.simonandschuster.com/books/The-Simple-Path-to-Wealth/JL-Collins/9798893310856'],
  ['O’Reilly: The Little Book of Common Sense Investing', 'https://www.oreilly.com/library/view/-/9781119404507/'],
  ['Penguin Random House: Profit First', 'https://www.penguinrandomhouse.com/books/549696/profit-first-by-michalowicz/']],
}

NOMADS = {
 'id': 41197, 'slug': 'best-places-for-digital-nomads',
 'title': 'Best Places for Digital Nomads: 4 European Options Compared',
 'seoTitle': 'Best Places for Digital Nomads in Europe',
 'description': 'Compare Croatia, Estonia, Portugal and Spain for remote work: income rules, length of stay and the checks to make before you book anything.',
 'category': 'Work smarter', 'art': 'compare', 'originalDate': DAY, 'modifiedDate': DAY,
 'focusKeyphrase': 'best places for digital nomads',
 'sections': [
  ['Start with what you are allowed to do', 'Lists of the best places usually begin with beaches and cafés. Begin with permission instead. A tourist stay does not automatically give you the right to work, even for a client in another country. The four countries below have an official route for remote workers from outside the EU. If you are an EU citizen, different rules on free movement apply, and you normally do not need these visas, although local registration and tax rules can still matter.'],
  ['Croatia: up to 18 months', 'Croatia has a temporary stay for digital nomads of up to 18 months. It is for people from outside the EU who work for employers or clients outside Croatia. The Interior Ministry ties the income requirement to 2.5 average monthly net salaries. In 2026 that was €3,622.50 a month, and savings can be used as proof instead. When the stay ends, you have to wait six months before you apply again. It suits a long stay with a clear end date.'],
  ['Estonia: up to one year', 'Estonia’s digital nomad visa allows a stay of up to a year for people who can work from anywhere. In December 2026 the official benchmark was €132 a day, or €3,960 a month, shown for the six months before you apply. Older articles mention other amounts, and restrictions apply to Russian and Belarusian citizens. Do not confuse the visa with e-Residency: that is a digital identity for running a company online, and it gives no right to live in or travel to Estonia. It suits people with a steady income who value online public services.'],
  ['Portugal: temporary stay or residence', 'Portugal has two remote-work routes: a temporary stay visa and a residence visa. Official checklists ask for an average income over the last three months of at least four times the Portuguese minimum wage. That wage is normally reviewed every year, so an amount in an older article may be out of date. It suits people who want to keep a longer stay open as an option.'],
  ['Spain: remote work for foreign companies', 'Spain’s telework visa is for people who work remotely for companies outside Spain. Self-employed people may do part of their work for a Spanish company, up to 20% of their total activity. The income requirement is 200% of the Spanish minimum wage, with extra amounts for family members. Consulates and advisers do not all convert this to the same monthly figure, so ask the consulate where you will apply. You also need a relevant degree or at least three years of experience.'],
  ['Compare the full monthly cost', 'Rent in a holiday area can double in summer, and a cheap flat far from everything can cost more once you add transport. Make one list per place: rent for the exact months, deposit, health insurance, a workspace, transport, visa costs, and one trip home. Here is a fictional example. Lena finds a flat for €900 in one city and €700 in another. The second has no desk and slow internet, so she needs a €180 workspace and a €60 travel pass. The cheaper flat costs €940.'],
  ['Check tax before you go', 'A visa does not decide where you pay tax. That depends on how long you stay, where your home and family are, your nationality in some cases, and the agreements between countries. Employees should also ask their employer, because working from another country can create payroll and insurance duties. Write your questions down and put them to a tax adviser who knows both countries. This is general information, not tax or immigration advice.'],
  ['Test your work, not just the view', 'Before a long move, work from the place for one or two weeks in an ordinary season. Test a video call at the time your clients are awake. Find out what happens when the power or internet fails. Notice whether you can concentrate, sleep and cook there. A place that works on a grey Tuesday is a better choice than one that looks perfect in a photo.'],
 ],
 'table': {'section': 0, 'head': ['Country', 'Income rule', 'Stay'], 'rows': [
  ['Croatia', '2.5 average net salaries (€3,622.50 a month in 2026)', 'Up to 18 months'],
  ['Estonia', '€3,960 a month (December 2026)', 'Up to 1 year'],
  ['Portugal', '4 times the minimum wage', 'Temporary stay or residence'],
  ['Spain', '200% of the minimum wage', 'Visa up to 1 year; permit up to 3 years']]},
 'sectionLinks': [
  {'section': 5, 'before': 'Add up your own figures with the free ', 'path': '/tools/#budget-planner', 'text': 'monthly budget planner', 'after': '.'},
  {'section': 6, 'before': 'Income that changes every month? Read ', 'path': '/freelancer-financial-resilience/', 'text': 'budgeting with irregular income', 'after': '.'},
  {'section': 7, 'before': 'New to this way of working? Read ', 'path': '/digital-nomad-meaning/', 'text': 'what being a digital nomad involves', 'after': '.'},
 ],
 'takeaway': 'Choose one country, open its official page below and write down the income rule for the month in which you would apply. The amounts can change every January.',
 'sources': [
  ['Croatian Ministry of the Interior: Temporary stay of digital nomads', 'https://mup.gov.hr/aliens-281621/stay-and-work/temporary-stay-of-digital-nomads/286833'],
  ['Republic of Estonia e-Residency: Digital nomad visa', 'https://e-resident.gov.ee/start-a-company/digital-nomad-visa/'],
  ['Portuguese visa portal: National visa legislation', 'https://vistos.mne.gov.pt/en/national-visas/national-legislation'],
  ['Consulate General of Spain in New York: Telework visa', 'https://www.exteriores.gob.es/Consulados/nuevayork/en/ServiciosConsulares/Paginas/Consular/Visado-de-teletrabajo.aspx']],
}

APPS = {
 'id': 44782, 'slug': 'fintech-apps-2025',
 'title': '5 Types of Finance Apps and How to Choose One Safely',
 'seoTitle': 'Finance Apps: 5 Types and How to Choose',
 'description': 'Budgeting, savings, payment, investing or invoicing app? Match the type to your problem, then check who holds your money and what is protected.',
 'category': 'Money essentials', 'art': 'steps', 'originalDate': DAY, 'modifiedDate': DAY,
 'focusKeyphrase': 'finance apps how to choose',
 'sections': [
  ['Name the problem before the app', 'A finance app is useful when it solves one problem you can name. “I want to be better with money” is too vague. “I never know what is left after the bills” is clear, and points to a budgeting app. Apps, prices and features change quickly and differ by country, so this guide compares types rather than naming a winner. Use the table to find your type, then do the safety checks before you connect a bank account or add money.'],
  ['Budgeting apps', 'These sort your spending into groups and show what is left. Some connect to your bank; in others you type in each expense. Connecting saves time but shares sensitive data. Typing takes effort, but it makes you notice every purchase. Check whether it supports your bank and currency, whether you can export your data, and what it costs after the free trial. A spreadsheet does the same basic job for free.'],
  ['Savings and round-up apps', 'These move small amounts aside automatically, for example by rounding up each payment. Automation helps if you forget to save. Look at the fee compared with what you actually save: a €3 monthly fee on €20 of round-ups takes 15% of your savings. Many banks offer automatic transfers or savings pots without an extra fee, so check yours first.'],
  ['Payment and multi-currency apps', 'These hold a balance, send money and often exchange currencies. They can be handy for travel or foreign clients. Compare the full cost of a real transfer, including the exchange rate and not only the advertised fee. Find out whether the company is a bank or a payment firm, because that changes how your money is protected. Avoid keeping more in the app than you need for payments.'],
  ['Investing apps', 'These make it easy to buy funds or shares, sometimes too easy. Before you look at the design, check the provider’s licence, all fees, and what happens to your investments if the company fails. Be careful with apps that push frequent trading, borrowed money or prizes. The value of investments can go down as well as up, and money you need soon does not belong there.'],
  ['Invoicing apps for freelancers', 'These create invoices, track who has paid and sometimes prepare tax figures. They help most when you send several invoices a month. Check that the invoice shows everything your country requires, that you can export your records, and that you keep access to old invoices if you cancel. If you only send a few, a simple template is often enough.'],
  ['Who protects your money?', 'This is the check most people skip. In the EU, deposits at a bank are protected up to €100,000 per depositor and bank if the bank fails. Money in an app that is not a bank may fall under different rules. In the UK, the regulator explains that money with a non-bank payment provider is not covered by the compensation scheme, although many of these firms must keep it separate from their own. In the US, deposit insurance does not protect you against the failure of a non-bank company. Look for the legal company name in the app and find it in your regulator’s official register.'],
  ['A ten-minute check before you sign up', 'First, find the legal company name and look it up in the official register. Second, read the full price, including what happens after a trial. Third, download the app only from the official app store and check the developer’s name. Fourth, see which permissions it asks for. Fifth, find out how to export your data and close the account. If one of these is hard to find, treat that as a reason to wait. Start with a small amount, and never share your bank password or a one-time code with anyone who contacts you.'],
 ],
 'table': {'section': 0, 'head': ['Your problem', 'Type of app', 'Try first for free'], 'rows': [
  ['I don’t know where my money goes', 'Budgeting', 'A spreadsheet or our planner'],
  ['I forget to save', 'Savings', 'An automatic transfer at your bank'],
  ['I pay or earn in other currencies', 'Payments', 'Compare one real transfer'],
  ['I want to begin investing', 'Investing', 'Read about costs and risk'],
  ['I lose track of invoices', 'Invoicing', 'Our invoice maker']]},
 'sectionLinks': [
  {'section': 1, 'before': 'No app needed: try the free ', 'path': '/tools/#budget-planner', 'text': 'monthly budget planner', 'after': ' in your browser.'},
  {'section': 2, 'before': 'Paying for too many apps already? Use the ', 'path': '/tools/subscription-cost-calculator/', 'text': 'subscription cost calculator', 'after': '.'},
  {'section': 4, 'before': 'Not sure where to begin? See ', 'path': '/money-mindset-books-2025/', 'text': 'seven personal finance books, matched to your question', 'after': '.'},
  {'section': 5, 'before': 'Make a single invoice now with the ', 'path': '/tools/invoice-generator/', 'text': 'free invoice maker', 'after': '.'},
 ],
 'takeaway': 'Write your money problem in one sentence. Try the free option in the table for two weeks before you pay for an app.',
 'sources': [
  ['European Commission: Deposit guarantee schemes', 'https://finance.ec.europa.eu/banking/banking-regulation/deposit-guarantee-schemes_en'],
  ['UK Financial Conduct Authority: Using payment service providers', 'https://www.fca.org.uk/consumers/using-payment-service-providers'],
  ['US FDIC: Banking with third-party apps', 'https://www.fdic.gov/consumer-resource-center/2024-06/banking-third-party-apps']],
}

OFFER = {
 'title': 'Get the Key Details Before the First Client Call',
 'seoTitle': 'Client Intake Form Setup for €149 | QuickTools',
 'editorialTitle': 'Our product. A practical first step.',
 'description': 'For photographers, workshop hosts and event teams: a short intake form with your own questions, set up with you for €149 once. Start with a free fit check.',
 'modifiedDate': DAY,
 'sections': [
  ['What changes for you', 'A new client writes: “Hi, do you do team workshops? What does it cost?” You reply with questions, wait, and ask again. With a short intake form, the client answers your practical questions first. An example for a workshop host: Which activity? How many adults? Which date suits you? At your venue or ours? You start the first call with those answers in front of you. This is an illustration, not a customer result.'],
  ['What you get for €149', 'One short intake form with your practical questions, in your wording. One test together, using made-up details. One walkthrough, so you know where to find and read the answers. You pay once, and this setup has no subscription. The price is for personal help from Said Amghar, who made QuickTools. If you sell gift vouchers, a simple workflow with single-use codes can be discussed instead.'],
  ['How it works', 'First, you email Said about your business and the details that clients often forget. Second, he tells you for free whether a short form would help. Third, if it fits, you receive a written quote with the scope, timing, any taxes and how to pay. Nothing starts until you agree to that quote.'],
  ['Check this first', 'QuickTools works inside ChatGPT, so you need your own ChatGPT account with access to the tool; any ChatGPT subscription is separate. The setup does not include a website, booking or payment system, automatic messages or ongoing support. You keep control of bookings, payments and decisions. We do not promise more bookings or saved time. The service is for businesses outside Morocco. If your current form already collects these details, you do not need this.'],
  ['Try it for free', 'You can copy six ready-made question lists into the tools you already use, without an account. If they solve your problem, there is no need to buy anything. Please use made-up details when you test, and never email us real customer records, passwords or payment details.'],
 ],
 'sectionLinks': [
  {'section': 0, 'before': 'See it working: ', 'path': 'https://sakkesakke.github.io/quicktools-web/business/?example=workshop#demo', 'text': 'try the workshop example', 'after': ' or the '},
  {'section': 4, 'before': 'Free question lists: ', 'path': 'https://sakkesakke.github.io/quicktools-web/intake-templates/', 'text': 'six client intake templates in English', 'after': '.'},
  {'section': 4, 'before': 'Also in Dutch, French, Spanish and German: ', 'path': '/free-e-books/#client-workflow-resources', 'text': 'choose your language', 'after': '.'},
 ],
 'takeaway': 'Write down the three details clients forget most often. Send them to Said and ask whether a short form would help.',
}
OFFER['sectionLinks'][0]['after'] = '. It runs in your browser and sends nothing.'
OFFER['sectionLinks'].insert(1, {'section': 0, 'before': 'For photographers: ', 'path': 'https://sakkesakke.github.io/quicktools-web/business/?example=product#demo', 'text': 'try the product photography example', 'after': '.'})

path = ROOT/'content/articles.json'
articles = json.loads(path.read_text())
for new in (BOOKS, NOMADS, APPS):
    new['originalGuid'] = 'https://sakkemoto.com/'+new['slug']+'/'
    articles = [a for a in articles if a['id'] != new['id']] + [new]
next(a for a in articles if a['id'] == 70007).update(OFFER)
path.write_text(json.dumps(articles, ensure_ascii=False, indent=2)+'\n')

path = ROOT/'content/migration.json'
manifest = json.loads(path.read_text())
manifest['selectedArticleCount'] = len(articles)
manifest['selectionNote'] = manifest['selectionNote'].replace('58 educational guides', '61 educational guides')
restored = {'/'+a['slug']+'/' for a in (BOOKS, NOMADS, APPS)}
for row in manifest['routes']:
    if row['path'] in restored:
        row.update(kind='retained', expectedStatus=200, destination=row['path'])
path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n')
print(len(articles), 'articles')
