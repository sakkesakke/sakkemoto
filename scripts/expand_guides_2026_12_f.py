#!/usr/bin/env python3
"""One-off: expand ten more guides (December 2026, final batch). Links name their section heading."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATE = '2026-12-12'
U = {}


def L(heading, before, path, text, after):
    return {'heading': heading, 'before': before, 'path': path, 'text': text, 'after': after}


U['working-nomad'] = dict(
  description='Plan a digital nomad career around reliable delivery: choose work that travels, write your working conditions, rehearse a difficult day, check visas, tax and insurance, and keep a fallback for when things go wrong.',
  sections=[
    ['Begin with the work you can reliably provide', 'A digital nomad career is first a work arrangement and only second a travel plan. Start with the service or job you can already deliver well from a laptop: writing, design, development, translation, bookkeeping, online teaching, customer support. Clients and employers care about reliable results, not where you are. If your income is not yet steady at home, travelling usually makes it harder, not easier, because every problem now comes with a time zone, a new connection and new costs.'],
    ['Check whether your current job can travel', 'If you are employed, read your contract and ask before you go. Many employers allow remote work within one country but not abroad, because working from another country can create tax, social security and employment law obligations for the company. Some have formal work-from-anywhere policies with limits, such as a number of weeks per year. Working abroad without permission can cost you the job. A written agreement protects both sides.'],
    ['Write the delivery conditions', 'List what your work needs to happen: internet speed and stability for video calls and uploads, a quiet space, power, specific software or hardware, overlap hours with clients or colleagues, and secure access to files. Turn that list into requirements for every place you consider. A beautiful location with unreliable internet or a nine-hour time difference from your main client may be a holiday destination, not a work base.'],
    ['Rehearse a difficult workday', 'Before committing to a long trip, simulate a hard day. Work for a week from a café or library with only your laptop and a phone hotspot. Join an early-morning or late-evening call as if you were in another time zone. Try to deliver a project while the main connection fails. Note what broke and what you would need: a backup data plan, noise-cancelling headphones, cloud backups, a laptop stand. Fixing these problems at home is far easier than on the road.'],
    ['Check visas, the right to work and tax', 'Tourist status usually does not allow work, even remote work for a foreign client, and rules differ by country. Some countries offer digital nomad or remote work visas with income and insurance requirements; the OECD notes that the first such schemes in its member countries appeared in 2020. In the Schengen area, visitors without a residence permit or long-stay visa may stay 90 days in any 180-day period, and the European Commission offers an official calculator. Tax is a separate question: spending long periods abroad can make you tax resident there, often around 183 days, but the rules vary. Check official sources or a tax adviser before you go.'],
    ['Arrange health insurance and money', 'Regular health insurance often does not cover long stays abroad. Look for international or travel insurance that covers medical care, evacuation and the activities you plan, and check exclusions for pre-existing conditions. For money, use cards with low foreign transaction fees, keep a backup card separately, and maintain an emergency fund that covers a flight home and a few months of costs. Income gaps feel bigger when you are far from your usual support network.'],
    ['Plan routines, not just destinations', 'Constant travel is tiring and makes deep work difficult. Many long-term remote workers move slowly, staying a month or more in each place, and keep stable routines for work hours, exercise and sleep. Plan work blocks around time zones and travel days, and avoid scheduling important deadlines on moving days. A sustainable rhythm protects both your work quality and your health.'],
    ['Keep an understandable fallback', 'Write down what you will do if things go wrong: your laptop is stolen, the internet fails for days, you fall ill, a main client leaves or visa rules change. Fallbacks might include cloud backups, a spare device, a list of coworking spaces, an emergency fund and a plan to return home. Share key details with someone you trust. A clear fallback lets you enjoy the freedom without risking your livelihood.'],
    ['Review after the first trip', 'After your first period abroad, review honestly: Did you deliver as reliably as at home? What did it cost compared with your plan? How did clients or your employer experience it? How did you feel? Adjust the next trip based on what you learn. Some people find they prefer shorter work trips or a fixed base with occasional travel, which is a perfectly good outcome.'],
  ],
  links=[
    L('Arrange health insurance and money', 'For a buffer that covers surprises, read ', '/emergency-fund-importance-start/', 'how to start an emergency fund', '.'),
    L('Begin with the work you can reliably provide', 'If your work is freelance, make sure the rate covers quiet months: try the ', '/tools/freelance-rate-calculator/', 'freelance rate calculator', '.'),
    L('Plan routines, not just destinations', 'For planning focus blocks around time zones, see ', '/time-management-tips-2/', 'time management for entrepreneurs', '.'),
  ],
  takeaway='Start from work you already deliver reliably, get permission, test a hard week at home, check visas, tax and insurance with official sources, travel slowly and keep a written fallback.',
  sources=[
    ['European Commission: Schengen short-stay calculator (90/180-day rule)', 'https://home-affairs.ec.europa.eu/policies/schengen/border-crossing/short-stay-calculator_en'],
    ['OECD: Should OECD countries develop new Digital Nomad Visas?', 'https://oecd.org/en/publications/should-oecd-countries-develop-new-digital-nomad-visas_4d425e15-en.html'],
  ])

U['future-of-work-2025'] = dict(
  description='Compare remote, hybrid and office work using your real week: define each option, map tasks to the conditions they need, count commuting and costs, make communication rules explicit and review with evidence.',
  sections=[
    ['Remote and hybrid work are now ordinary', 'Remote and hybrid arrangements are now a normal part of working life for many people. In the United States, the Bureau of Labor Statistics reported that in March 2026, 22.6% of workers teleworked or worked at home for pay, a rate that stayed between about 21.5% and 23% over the previous year. Rather than asking which model is best in general, it is more useful to ask which arrangement works best for your tasks, team and life.'],
    ['Define what each option means here', 'Remote, hybrid and office mean different things in different organisations. Write down exactly what each option would look like for you: how many days at home and in the office, which days are fixed, whether meetings happen in person or online, and what equipment and support are provided. Comparing vague labels leads to vague decisions; comparing concrete schedules shows real differences.'],
    ['Use the same week for the comparison', 'Take one typical week and plan it under each option. Include commuting time, meetings, focused work, collaboration, childcare or other responsibilities, exercise and meals. A fictional example: a five-day office week with a 50-minute commute each way uses more than eight hours on travel; a hybrid week with two office days uses a little over three. Seeing the same week side by side makes the trade-offs concrete.'],
    ['Map tasks to their conditions', 'List your main tasks and what each needs to go well. Deep work such as writing, analysis or coding often benefits from quiet and few interruptions, which home can provide if your space allows. Onboarding, brainstorming, mentoring and resolving conflicts often go better in person. Place tasks on the days and locations that suit them, instead of letting the calendar decide by accident.'],
    ['Count the full costs', 'Each arrangement has costs that are easy to overlook. Office days bring commuting, lunches and sometimes childcare. Remote days bring higher energy and internet costs, equipment and possibly a dedicated workspace. Check what your employer covers and whether any tax allowances apply for home working where you live. Compare a realistic month, not just one day, so irregular costs are included.'],
    ['Make communication responsibilities explicit', 'Hybrid teams can drift into two groups: those in the room and those on the screen. Agree simple rules: important decisions are written down, meetings with remote participants are run as fully online meetings, response times are clear, and core hours define when people are reachable. Clear communication habits matter more to a hybrid team’s success than any tool.'],
    ['Protect boundaries and wellbeing', 'Working from home can blur the line between work and rest; office work can add long days of travel. Set a clear start and end to the working day, take real breaks, keep a space that you can leave at the end of the day and stay in touch with colleagues socially. Notice changes in your energy, sleep and mood when you change arrangements, and adjust if something is not working.'],
    ['Think about career and visibility', 'Remote work can make your contributions less visible to managers and colleagues. Share progress regularly, document your results, ask for feedback and use office days for relationship-building and learning from others. Discuss with your manager how performance is evaluated in your arrangement. Visibility is not about being seen at a desk; it is about making your work and its impact easy to understand.'],
    ['Questions to agree with your employer or team', 'Before settling on an arrangement, agree a few points in writing: which days are expected in the office, how equipment and costs are handled, core hours when everyone is reachable, how performance is assessed, how quickly messages should be answered and how often the arrangement will be reviewed. Clear agreements prevent misunderstandings and make it easier to adjust the arrangement fairly if needs change.'],
    ['Review the arrangement with evidence', 'After one or two months, review what changed: completed work, quality, collaboration, costs, commuting time and how you feel. Ask colleagues or clients for honest feedback. Many people find a mix that suits them, such as office days for collaboration and home days for focus. Treat the arrangement as something to adjust over time, not a one-off decision.'],
  ],
  links=[
    L('Use the same week for the comparison', 'Count your available hours with the free ', '/tools/weekly-capacity-planner/', 'weekly capacity planner', '.'),
    L('Count the full costs', 'For a checklist of remote work costs, see ', '/remote-work-solution-2/', 'a remote work budget checklist', '.'),
    L('Map tasks to their conditions', 'For protecting focus time, read ', '/time-management-tips-2/', 'time management for entrepreneurs', '.'),
  ],
  takeaway='Define each option concretely, plan the same week under each, match tasks to the right place, count all costs, agree communication rules and review the arrangement with real evidence after a month or two.',
  sources=[
    ['U.S. Bureau of Labor Statistics: 22.6 percent of workers teleworked in March 2026', 'https://www.bls.gov/opub/ted/2026/22-6-percent-of-workers-teleworked-in-march-2026.htm'],
    ['U.S. Bureau of Labor Statistics: Telework trends in 2024', 'https://www.bls.gov/opub/btn/volume-14/telework-trends-in-2024.htm'],
  ])

U['digital-nomad-meaning'] = dict(
  description='What a digital nomad is, how it differs from remote work and travel, which practical questions it raises (visas, tax, insurance, income, time zones) and how to test the idea before you commit.',
  sections=[
    ['An everyday label, not a legal status', 'A digital nomad is someone who works online and moves between places, often between countries, instead of living in one fixed home. The term covers employees with flexible arrangements, freelancers and online business owners. It is an everyday label, not a legal category: what you may do in each country depends on visas, the right to work, tax rules and your contract, not on calling yourself a nomad.'],
    ['Remote work and travel are separate questions', 'Being a digital nomad combines two separate things: working remotely and travelling or living abroad. You can work remotely without travelling, and travel without working. Each brings its own questions. Remote work raises issues of communication, productivity and employer permission. Living abroad raises visas, tax residency, health insurance, banking and housing. Treating them as one decision makes it easy to overlook important details.'],
    ['How countries treat digital nomads', 'Many countries have created special visas for remote workers. According to the OECD, the first digital nomad visa schemes in its member countries appeared in 2020, and they have spread since. These visas usually require proof of income, health insurance and remote employment or clients abroad. Without such a visa, tourist rules apply, and in many places tourists may not work, even online. Rules change often, so always check the official government website of the country you plan to visit.'],
    ['A fictional example with ordinary dependencies', 'Imagine Ana, a freelance designer, plans three months in Lisbon. Her work depends on a reliable laptop, fast internet for large files, overlap with clients in Berlin and New York, and access to her bank and accounting software. Her life depends on housing, health insurance, a phone plan and someone to collect her post at home. Listing these dependencies shows that the move is less about a destination and more about keeping ordinary things working from another place.'],
    ['Tax is the question people skip', 'A common myth is that nomads pay no tax anywhere. In reality, you usually remain liable somewhere, and staying long enough in a new country can make you tax resident there; many countries use a threshold around 183 days a year, but the rules and tests vary. A visa that lets you stay does not automatically decide where you pay tax. Get advice from official tax authority guidance or a qualified adviser before long stays abroad.'],
    ['Make a practical question list', 'Before you go, answer these questions in writing: Does my employer or do my clients allow it? Which visa or entry rules apply, and for how long? Where will I be tax resident? Does my health insurance cover me abroad? How will I handle banking and payments? Which time zones can I realistically work in? Where will I live, and what does it cost? What is my plan if I get ill or lose income? Unanswered questions are risks to resolve before departure.'],
    ['Who it tends to suit', 'Digital nomad life tends to suit people whose work is already fully online and reliable, who are comfortable with uncertainty and paperwork, who can work independently across time zones and who have few fixed commitments at home. It is harder for people with dependants, health needs that require regular local care, work that needs specialised equipment or income that is not yet stable. Many people find a middle path: a stable home base with longer work trips once or twice a year.'],
    ['The realities behind the photos', 'Social media often shows laptops on beaches. Real nomad life involves searching for reliable internet, working at odd hours for time zones, loneliness, paperwork and the effort of constantly arranging housing. Many experienced nomads move slowly, stay a month or more in each place and keep a base to return to. Knowing the realities helps you decide whether this lifestyle suits you, and how to design a version that does.'],
    ['Test the work before committing to movement', 'Start small. Work remotely from home for a few months to prove your income and routines are stable. Then try a short trip, two to four weeks, in a place with good infrastructure and a convenient time zone. Review how work, money and wellbeing went before planning longer stays. Testing in steps keeps the adventure while limiting the risk.'],
  ],
  links=[
    L('Test the work before committing to movement', 'For planning a career around reliable delivery, read ', '/working-nomad/', 'how to plan a digital nomad career', '.'),
    L('Make a practical question list', 'For building a business that works from anywhere, see ', '/how-to-create-a-location-independent-business-for-financial-freedom/', 'how to start a location-independent business', '.'),
    L('Tax is the question people skip', 'Keep money for tax and quiet months separate: read ', '/freelancer-financial-resilience/', 'budgeting with irregular income', '.'),
  ],
  takeaway='A digital nomad works online while moving between places; treat remote work and living abroad as separate questions, check visas, tax and insurance with official sources, and test in small steps.',
  sources=[
    ['OECD: Should OECD countries develop new Digital Nomad Visas?', 'https://oecd.org/en/publications/should-oecd-countries-develop-new-digital-nomad-visas_4d425e15-en.html'],
    ['European Commission: Schengen short-stay calculator', 'https://home-affairs.ec.europa.eu/policies/schengen/border-crossing/short-stay-calculator_en'],
  ])

U['how-to-create-a-location-independent-business-for-financial-freedom'] = dict(
  description='Start a location-independent business step by step: choose work that can be delivered online, map one order end to end, rehearse remote delivery, handle payments, tax and support, and grow the business before the travel.',
  sections=[
    ['Separate the work from the travel idea', 'A location-independent business is one that can be run and delivered without being in a particular place: online services, digital products, consulting, design, writing, software, online teaching. The appeal is often travel or freedom from a commute, but the business has to work first. Start by asking what customers will pay for, and only then whether you can deliver it from anywhere.'],
    ['Choose an offer that travels well', 'Some work moves online easily; some does not. Good candidates need only a laptop and internet, have flexible delivery times and do not depend on physical meetings or local stock. Check your offer against these questions: Can clients receive the full value online? Can you deliver across time zones? Are there legal limits, such as licences that only apply in one country? An offer that passes these tests gives you real flexibility later.'],
    ['Draw one order from enquiry to completion', 'Map a single sale step by step: how a customer finds you, how they contact you, how you quote, how they pay, how you deliver, how you handle revisions and how you follow up. For each step, note the tools and conditions needed: website, email, video calls, file sharing, payment provider, invoices. Any step that requires your physical presence or a specific local service is a weak point to fix before you rely on location independence.'],
    ['Set up payments, banking and records', 'Choose payment methods your customers trust and that work internationally, such as card payments through a payment provider or bank transfers with clear invoices. Keep business money separate from personal money and record every sale and cost. Check which country your business is registered in, where you pay tax and how VAT or sales tax applies when you sell to customers in other countries. These rules vary and change, so confirm them with official guidance or an accountant.'],
    ['A worked example', 'Here is a fictional example. Omar runs a small bookkeeping service for local shops and wants to work from anywhere. His map shows two weak points: clients drop off paper receipts at his office, and he meets new clients in person. He introduces a receipt-scanning app and a shared upload folder, moves onboarding to video calls with a clear checklist, and switches invoices and payments to an online system. After three months of running everything remotely from home without complaints, he spends four weeks working from Spain. Two clients notice no difference; one asks for an earlier call time, which he adds to his routine.'],
    ['Run a remote-delivery rehearsal', 'Before travelling, deliver a few real projects entirely remotely from home, as if you were abroad: no in-person meetings, all communication online, files shared in the cloud. Notice what slows you down and what clients find confusing. Practise with a slower internet connection and an awkward time zone, for example by scheduling a call early in the morning. Fix the process before adding travel complexity.'],
    ['Include support and continuity', 'Customers need to reach you and trust that problems will be solved. Decide your response times, set up an email autoresponder for travel days, keep templates for common questions and make sure files and passwords are securely stored in the cloud with backups. Think about what happens if you are ill or offline for a few days: could a trusted freelancer step in, or can you pause new orders clearly? Continuity is part of a professional service.'],
    ['Price for independence', 'Location independence costs money: travel, insurance, coworking, reliable equipment, backup internet and periods of lower productivity while moving. Include these costs when setting prices, along with tax and a buffer for quiet months. A business that only works when everything goes perfectly is fragile. Aim for prices that cover your costs and a safety margin even in an average month.'],
    ['Protect your data and accounts', 'A location-independent business lives in its online accounts: email, cloud storage, payment provider, bank, website and social media. Protect them with strong unique passwords in a password manager, two-step verification and recovery options that do not depend on a local phone number you might lose abroad. Keep encrypted backups of important files. Losing access to one key account while travelling can stop the whole business, so treat security as part of operations.'],
    ['Test the business before expanding the lifestyle', 'Grow the business at home until income is steady for several months, then try a short trip and review how sales, delivery and customer satisfaction held up. Increase travel gradually. Financial freedom comes from a business that customers rely on and pay for consistently; location independence is a benefit that grows from that foundation, not a substitute for it.'],
  ],
  links=[
    L('Price for independence', 'Work out a minimum rate that covers these costs with the ', '/tools/freelance-rate-calculator/', 'freelance rate calculator', '.'),
    L('Set up payments, banking and records', 'Create clean invoices with the ', '/tools/invoice-generator/', 'free invoice maker', '.'),
    L('Choose an offer that travels well', 'To shape a focused first offer, use the ', '/free-e-books/#small-offer-workbook', 'small-offer workbook', '.'),
  ],
  takeaway='Pick an offer customers can receive fully online, map one order end to end, set up payments and records, rehearse remote delivery at home, plan for support and price in the real costs of independence.',
  sources=[
    ['U.S. Small Business Administration: Plan your business', 'https://www.sba.gov/business-guide/plan-your-business'],
    ['European Commission: VAT on cross-border e-commerce (One Stop Shop)', 'https://vat-one-stop-shop.ec.europa.eu/index_en'],
  ])

U['digital-skills-2025'] = dict(
  description='Build the digital skills that freelance and remote work really need: organised files, clear documents, spreadsheets, online communication, security and accessibility, and show them with a small, honest project.',
  sections=[
    ['Why digital skills matter now', 'Most work now involves computers, and many jobs are changing. In the World Economic Forum’s Future of Jobs Report 2025, employers expected about 39% of workers’ core skills to change by 2030. In the European Union, Eurostat reported that in 2023, 56% of people aged 16 to 74 had at least basic digital skills, against an EU target of 80% by 2030. Practical digital skills make freelance and remote work easier, faster and more professional.'],
    ['Choose a task instead of a long course list', 'Lists of skills to learn can be overwhelming. Start from a task you do or want to do for clients: sending clear proposals, managing project files, reporting results in a spreadsheet, running a video meeting, publishing a simple web page. Identify the digital skills that task needs and learn those first. Skills learned on a real task stick better and can be shown immediately.'],
    ['Practise clear files and handover', 'Organised files are an underrated professional skill. Use clear folder structures, consistent file names with dates or version numbers, and cloud storage with backups. When you hand work over, include a short note explaining what each file is and what the client should do next. A client who can find and understand your files trusts you more and needs fewer follow-up questions.'],
    ['Make a small spreadsheet explain itself', 'Spreadsheets are used in almost every kind of work: budgets, plans, trackers, reports. Learn the basics well: clear headers, consistent formats, simple formulas such as SUM and SUMIF, sorting and filtering, a short explanation on the first tab and a quick check that totals are correct. A spreadsheet that someone else can understand without calling you is a valuable piece of work in itself.'],
    ['Communicate well online', 'Remote work depends on written and video communication. Practise writing short, structured emails and messages with a clear subject and next step, running video calls with an agenda and summary, and using shared documents for comments instead of long email threads. Good online communication saves everyone time and prevents misunderstandings across time zones.'],
    ['Learn your main tools properly', 'Most freelancers use a small set of tools every day: email, a calendar, a word processor, a spreadsheet, cloud storage, a video call app and perhaps a design or project management tool. Learning these properly, including shortcuts, templates, version history, sharing settings and search, saves hours every month and prevents mistakes. One hour spent learning a feature you use daily often pays back more than a new course on a tool you rarely touch.'],
    ['Basic security and privacy', 'Clients trust you with their information. Use a password manager, two-step verification on important accounts, regular software updates and secure file sharing. Do not send passwords or personal data in plain email, and be careful with public Wi-Fi. Learn to recognise phishing messages. Knowing the basics of data protection, such as only collecting what you need, is increasingly expected of freelancers.'],
    ['Check readability and accessibility', 'Documents and web pages should be easy for everyone to read, including people using screen readers or small screens. Use real headings, sufficient text contrast, descriptive link text, alt text for important images and plain language. Check how your work looks on a phone. These habits make your work more professional and reach more people.'],
    ['Use AI tools carefully', 'AI tools can speed up drafting, summarising and analysis. The skill is in using them well: giving clear instructions, checking facts and figures, protecting confidential information and editing the result so it fits the task. Treat AI output as a draft you are responsible for, not a finished product.'],
    ['Present the evidence honestly', 'Show your skills with a small project rather than a list of tools: a sample proposal, a tidy project folder, a spreadsheet tracker with instructions, a short accessible web page. Explain what you did, what you learned and, if relevant, how you used AI tools. Label practice projects as samples. Honest, concrete evidence is more convincing than a long list of software names on a CV.'],
  ],
  links=[
    L('Make a small spreadsheet explain itself', 'Practise with a real template: read ', '/digital-budgeting/', 'how to build a simple digital budget', '.'),
    L('Use AI tools carefully', 'For responsible AI use in client work, see ', '/freelancing-and-ai-impact/', 'how freelancers can use AI responsibly', '.'),
    L('Choose a task instead of a long course list', 'For learning that fits a busy week, read ', '/continuous-learning-for-entrepreneurs/', 'continuous learning for entrepreneurs', '.'),
  ],
  takeaway='Learn digital skills through real tasks: organised files, self-explaining spreadsheets, clear online communication, basic security and accessibility, careful AI use, and show them with a small honest project.',
  sources=[
    ['World Economic Forum: The Future of Jobs Report 2025', 'https://www.weforum.org/publications/the-future-of-jobs-report-2025/digest/'],
    ['Eurostat: 56% of EU people have basic digital skills (2023)', 'https://ec.europa.eu/eurostat/web/products-eurostat-news/-/ddn-20231215-3'],
  ])

U['remote-work-solution-2'] = dict(
  description='A remote work budget checklist: compare the whole arrangement, from equipment and internet to energy, workspace, insurance and commuting saved, separate one-off from monthly costs and review a realistic month.',
  sections=[
    ['Describe the arrangement being compared', 'Remote work changes costs in both directions. Before comparing, describe the arrangement precisely: fully remote or hybrid, how many days at home, whether you are employed or self-employed, what your employer provides and where you will work, at home, a coworking space or elsewhere. The same budget can look very different for an employee with a provided laptop and a freelancer who pays for everything.'],
    ['Separate one-off purchases from monthly costs', 'List one-off costs such as a desk, chair, monitor, headset, webcam or laptop, and spread them over their expected lifetime to get a monthly figure. A 300 chair used for five years costs 5 a month. Then list monthly costs: internet, phone, software, coworking membership, extra energy. Keeping them apart prevents a large purchase from distorting one month and shows the real ongoing cost.'],
    ['Count the extra running costs at home', 'Working at home usually increases energy use for heating, cooling, lighting and devices, and sometimes requires a faster internet plan. Estimate the difference by comparing bills before and after, or by checking your provider’s usage data. Food costs may rise or fall: lunches at home are often cheaper than buying food near an office, but snacks and coffee add up too.'],
    ['Include the savings you gain', 'Remote work also saves money: commuting costs, parking, work lunches, some clothing and sometimes childcare hours. It also saves time, which has value even if it does not show on a bank statement. A fictional example: a 6 return train ticket on four days a week saves about 100 a month, while extra energy and a better internet plan add 35. In this case, remote work is about 65 a month cheaper before equipment.'],
    ['Record what is covered and what is uncertain', 'Check what your employer reimburses, such as equipment, internet or a home office allowance, and what tax relief may be available where you live for working from home or for business expenses if self-employed. Mark each figure as confirmed, estimated or unknown. Being honest about uncertainty keeps the budget useful and shows what to check next.'],
    ['Include conditions needed to do the task', 'Some costs are not optional if you want to work well: a chair that does not hurt your back, enough light, a quiet place for calls, reliable internet and a backup option for outages. Insurance may matter too: check whether home insurance covers work equipment and whether you need professional liability cover if self-employed. Cutting these to save money often costs more later in health or lost work.'],
    ['A worked monthly example', 'Here is a fictional monthly comparison for a hybrid employee with three home days a week. One-off equipment: a 300 chair and a 180 monitor spread over five years, about 8 a month. Extra running costs: 25 for energy and 10 for a faster internet plan. Savings: about 75 in train tickets and 40 in work lunches. Net result: remote days save about 72 a month, and give back roughly five hours of commuting. The employer also offers a 20 monthly home office allowance, which was not in the first estimate and makes the difference larger.'],
    ['Compare one realistic period', 'Put everything together for one realistic month, including the monthly share of equipment, extra running costs and savings. Then compare it with your office or previous arrangement. Look beyond money as well: time saved, energy, focus and family life. A small extra cost may be well worth it if it gives you hours back each week; a hidden cost may explain why a remote setup feels more expensive than expected.'],
    ['Self-employed: separate business and personal costs', 'If you work for yourself, some home office costs may be business expenses that reduce your taxable profit, depending on the rules where you live. Keep receipts, record business use separately from personal use and follow your tax authority’s guidance on how to calculate the business share of costs such as energy and internet. Include these costs when setting your rates, so your prices cover the full cost of running your workspace.'],
    ['Review after three months', 'After three months, compare your estimates with real bills and receipts. Update the figures, remove costs that turned out unnecessary and add ones you forgot. Use the result to discuss allowances with your employer, set your freelance rates or decide whether a coworking space is worth it. A budget that is checked against reality becomes a useful tool rather than a guess.'],
  ],
  links=[
    L('Compare one realistic period', 'Enter the result in the free ', '/tools/#budget-planner', 'monthly budget planner', ' to see the effect on your month.'),
    L('Describe the arrangement being compared', 'For comparing remote, hybrid and office schedules, read ', '/future-of-work-2025/', 'remote work vs hybrid work', '.'),
    L('Count the extra running costs at home', 'Recurring software and services add up: the ', '/tools/subscription-cost-calculator/', 'subscription cost checker', ' shows the yearly total.'),
  ],
  takeaway='Describe the arrangement, spread equipment over its lifetime, add extra running costs, subtract commuting and other savings, mark what is confirmed or estimated and compare a realistic month.',
  sources=[
    ['GOV.UK: Claim tax relief for your job expenses (working from home)', 'https://www.gov.uk/tax-relief-for-employees/working-at-home'],
    ['U.S. Bureau of Labor Statistics: Telework trends in 2024', 'https://www.bls.gov/opub/btn/volume-14/telework-trends-in-2024.htm'],
  ])


# Top-ups: one extra section appended to three short December guides (appending keeps link positions).
APPEND = {
  'subscription-audit': ['Watch out for free trials and price rises', 'Many subscriptions start as free or discounted trials that renew automatically at full price. When you sign up, put a reminder in your calendar two or three days before the trial ends, and decide then whether to keep it. Prices for existing subscriptions also change: providers often raise them once a year with an email that is easy to miss. Look for words such as “price change” or “new price” in your inbox when you do your audit, and compare the current price with what you wrote down last time. If a service becomes too expensive, ask about cheaper plans or loyalty offers before cancelling; sometimes a provider will offer a lower price to keep you.'],
  '50-30-20-budget-rule': ['A worked example with uneven costs', 'Here is a second fictional example. Sam takes home 1,900 a month. Rent, energy, transport and groceries come to 1,140, which is 60% of income, so the 50% target for needs is not realistic right now. Instead of giving up, Sam chooses a temporary 60/25/15 split: 1,140 for needs, 475 for wants and 285 for savings and extra debt payments. Sam also sets a review date for when the lease is up, to look for cheaper housing or a higher income. The split is honest about the current situation and still protects a regular amount for the future.'],
  'what-to-put-on-an-invoice': ['A worked example', 'Here is a fictional invoice. A freelance designer based in the EU invoices a local café for a menu design. The invoice shows the word invoice, number 2026-014, the issue date and a due date 14 days later, her name, address and VAT number, the café’s name and address, a description “Menu design, two pages, including two revision rounds”, the price excluding VAT, the VAT rate and amount, and the total due. Below, it lists her bank details and the café’s purchase reference. Every detail answers a question the café’s bookkeeper would otherwise have to ask, so payment is faster.'],
}

def main():
    path = ROOT/'content/articles.json'
    articles = json.loads(path.read_text())
    slugs = {a['slug'] for a in articles}
    seen = set()
    for a in articles:
        if a['slug'] not in U:
            continue
        u = dict(U[a['slug']])
        heads = [h for h, _ in u['sections']]
        links = []
        for l in u.pop('links'):
            assert l['heading'] in heads, (a['slug'], l['heading'])
            p = l['path'].split('#')[0].strip('/')
            assert p in slugs or p.startswith('tools') or p in ('free-e-books', 'downloads/monthly-budget.csv'), (a['slug'], l['path'])
            links.append({'section': heads.index(l['heading']), 'before': l['before'], 'path': l['path'], 'text': l['text'], 'after': l['after']})
        u['sectionLinks'] = links
        a.update(u, modifiedDate=DATE)
        seen.add(a['slug'])
        print(a['slug'], len(' '.join(p for _, p in a['sections']).split()), 'words')
    assert seen == set(U), set(U) - seen

    for a in articles:
        if a['slug'] in APPEND:
            a['sections'].append(APPEND[a['slug']])
            a['modifiedDate'] = DATE
            print(a['slug'], len(' '.join(p for _, p in a['sections']).split()), 'words (top-up)')
    path.write_text(json.dumps(articles, ensure_ascii=False, indent=2)+'\n')


if __name__ == '__main__':
    main()
