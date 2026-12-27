"""Client question builder: ready question lists that people edit, copy and send themselves."""
import hashlib, html, json
from pathlib import Path
H = html.escape
ROOT = Path(__file__).resolve().parents[1]
SLUG = 'client-question-builder'
LABEL = 'Client question builder'
TITLE = 'Client Intake Questions: Free Builder'
DESCRIPTION = 'Ready-made client intake questions for photographers, workshops, events, designers and repairs. Pick your work, edit the list and copy it. Free.'
QUESTION = 'What should I ask a new client?'
INTRO = 'Pick your kind of work, change the questions and copy the message. Your client gets one clear list instead of ten separate emails.'
SETS = [
 ('photography', 'Photography', ['What should be photographed, and what will you use the photos for?', 'Which date and time would suit you?', 'Where will the shoot take place?', 'How many people or products are there?', 'How many finished photos do you need, and by when?']),
 ('workshop', 'Workshops and classes', ['Which activity are you interested in?', 'How many adults will take part?', 'Which date or period would suit you?', 'Should it be at your venue or ours?', 'Is there a budget we should stay within?']),
 ('event', 'Events', ['What kind of event is it?', 'What is the date, and what are the start and end times?', 'How many guests do you expect?', 'Is the venue already booked? If so, where?', 'Which parts do you want us to take care of?']),
 ('design', 'Design and creative work', ['What do you need, and where will it be used?', 'Who should it speak to?', 'What do you already have, such as a logo, texts or photos?', 'When do you need the finished work?', 'Who will approve it on your side?']),
 ('repair', 'Repairs and home services', ['What needs to be done or repaired?', 'In which town or area is the job?', 'When did the problem start, and is it urgent?', 'Can you send a photo without any private details in it?', 'Which days and times suit you?']),
]
OPENING = 'Hi,\n\nThank you for your message. So that I can give you a useful answer, could you tell me:'
CLOSING = 'A short answer to each question is enough. I will reply with the next step.'
FAQ = [('How many questions should I ask?', 'Four or five is a good start. Ask only what you need for a first answer. Everything else can wait until you talk.'),
       ('What should I not ask in a first message?', 'Leave out identity documents, bank details, health information and lists of names. You rarely need them before you have agreed to work together.'),
       ('Is anything I type saved or sent?', 'No. The message is built in your open browser tab and disappears when you close or refresh it. Nothing is sent until you paste it into your own email or chat.')]


def tool_card():
    return f'<section class="wrap section" aria-labelledby="client-workflow-resources"><h2 id="client-workflow-resources">Before you start with a new client.</h2><div class="card-grid two-up"><article class="guide-card tool-card"><div class="card-copy"><p class="eyebrow">{H(QUESTION)}</p><h3><a href="/tools/{SLUG}/">{H(LABEL)}</a></h3><p>{H(INTRO)}</p><a class="text-link" href="/tools/{SLUG}/">Open the client question builder</a></div></article><article class="guide-card tool-card"><div class="card-copy"><p class="eyebrow">OUR OWN PRODUCT · COMMERCIAL</p><h3><a href="/quicktools-client-intake-setup/">Want it as a form?</a></h3><p>Said Amghar, who runs Sakkemoto, sets up a short intake form with your own questions for €149 once. The first check is free.</p><a class="text-link" href="/quicktools-client-intake-setup/">See what you get</a></div></article></div></section>'


def build_page(shell, write, origin, promo):
    version = hashlib.sha256((ROOT/'assets/intake.mjs').read_bytes()).hexdigest()[:12]
    route = f'/tools/{SLUG}/'
    data = json.dumps({'sets': {k: q for k, _, q in SETS}, 'opening': OPENING, 'closing': CLOSING}, ensure_ascii=False).replace('<', '\\u003c')
    options = ''.join(f'<option value="{k}">{H(name)}</option>' for k, name, _ in SETS)
    lists = ''.join(f'<section><h3>{H(name)}</h3><ol>'+''.join(f'<li>{H(q)}</li>' for q in qs)+'</ol></section>' for _, name, qs in SETS)
    faqs = ''.join(f'<section><h3>{H(q)}</h3><p>{H(a)}</p></section>' for q, a in FAQ)
    body = f'''<header class="wrap page-intro"><div class="breadcrumb"><a href="/tools/">All free tools</a> / Clients</div><p class="eyebrow">{H(QUESTION)}</p><h1>{H(LABEL)}</h1><p>{H(INTRO)}</p><p class="plan-privacy">Free. No account. What you type stays in this tab and is not saved or sent.</p></header>
<section class="wrap money-layout intake-tool" data-intake><div class="tool-panel"><h2>Your questions</h2><noscript><p>The builder needs JavaScript. You can copy the question lists further down this page without it.</p></noscript><p><label for="intake-type">Kind of work</label><select id="intake-type">{options}</select></p><div id="intake-questions"></div><button type="button" class="quiet-button" id="intake-add">Add a question</button></div>
<div class="tool-panel"><h2>Your message</h2><label for="intake-output">Ready to copy. You can still change the text here.</label><textarea id="intake-output" rows="17"></textarea><div class="form-actions"><button class="button" type="button" id="intake-copy">Copy message</button></div><p id="intake-status" role="status" aria-live="polite"></p></div></section>
<article class="wrap info-content plan-explanation"><section><h2>All question lists</h2><p>Change the words so they sound like you, and remove what you do not need.</p>{lists}</section><section><h2>When to send them</h2><p>Reply with these questions as soon as a new request comes in. Do not make people wait for a perfect quote before you ask. If you get the same questions back every week, put the answers on your website too.</p></section><section><h2>Good to know</h2>{faqs}</section>{promo}<section><h2>Next steps</h2><p>Agreed on the work? Write it down with the <a href="/tools/project-brief-builder/">project brief builder</a>, set your price with the <a href="/tools/freelance-rate-calculator/">freelance rate calculator</a> and bill it with the <a href="/tools/invoice-generator/">free invoice maker</a>.</p></section></article>
<script type="application/json" id="intake-data">{data}</script>'''
    schema = {'@context': 'https://schema.org', '@type': 'WebApplication', 'name': LABEL, 'url': origin+route, 'description': DESCRIPTION, 'applicationCategory': 'BusinessApplication', 'operatingSystem': 'Any browser with JavaScript', 'browserRequirements': 'Requires JavaScript', 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'}, 'publisher': {'@type': 'Organization', 'name': 'Sakkemoto', 'url': origin+'/'}}
    page = shell(TITLE, DESCRIPTION, body, route, 'tools').replace('</head>', f'<script type="module" src="/assets/intake.mjs?v={version}"></script><script type="application/ld+json">'+json.dumps(schema).replace('<', '\\u003c')+'</script></head>')
    write(f'tools/{SLUG}/index.html', page)
