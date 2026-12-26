#!/usr/bin/env python3
"""Builds the service, area, pricing, FAQ, contact and blog pages, the hubs and sitemap.xml from the texts in _build.

Run from anywhere: python3 _build/build.py
Header, footer and call bar are copied from index.html, so edit them there. The phone number is NUMBER below.
"""
import datetime
import html
import json
import os
import pathlib
import re
import sys
import zoneinfo

from scenes import scene

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
SITE = 'https://waterdamagerestorationinscottsdaleaz.com'
BRAND = 'Water Damage Restoration Scottsdale'
# The business number, shown and dialed everywhere on the site. Format: '(602) 555-0100'.
# Empty means no number yet: its places stay blank and nothing can be dialed.
NUMBER = '(480) 919-2278'
DIGITS = re.sub(r'\D', '', NUMBER)
if len(DIGITS) not in (0, 10):
    raise SystemExit(f'NUMBER needs 10 digits: {NUMBER}')
PHONE = '<a class="btn" data-phone="Call {}"></a>'
SCHEMA_PHONE = f'+1-{DIGITS[:3]}-{DIGITS[3:6]}-{DIGITS[6:]}'
PHONE_LG = PHONE.replace('"btn"', '"btn btn-lg"')
SIZES = {'about': (640, 800), 'process': (640, 760), 'case-1': (720, 640), 'case-2': (720, 640), 'case-3': (720, 640), 'hero': (1600, 900)}
HERO_PHOTO = '/assets/img/technician-extracting-water-kitchen-floor'
HERO_ALT = 'Technician extracting water from a wet kitchen and living room floor beside an air mover'
# Blog schedule: from BLOG_START, PER_DAY posts come out each day, in the order of the files in _build/blog.
BLOG_START = datetime.date(2026, 12, 27)
PER_DAY = 3
# The day in Scottsdale. BLOG_DATE=2027-01-10 shows the site as it will be on that day.
TODAY = datetime.date.fromisoformat(os.environ.get('BLOG_DATE') or datetime.datetime.now(zoneinfo.ZoneInfo('America/Phoenix')).date().isoformat())
BLOG_TOPICS = {
    'first': 'First steps', 'pipes': 'Pipes and leaks', 'appliances': 'Appliances and AC', 'storms': 'Roofs, storms and floods',
    'mold': 'Mold and air', 'drying': 'Drying and cleanup', 'surfaces': 'Floors, walls and ceilings', 'insurance': 'Insurance',
    'hiring': 'Costs and contractors', 'owners': 'Owners, renters and HOAs',
}
GROUPS = [
    ('Water that needs to go now', 'Start here if there is standing water, a fresh leak or a soaked room.', 'extraction removal mitigation'),
    ('Drying the building', 'For walls, wood and slab that are still wet after the puddle is gone.', 'drying dehu'),
    ('Storms, floods and basements', 'Water from the roof, the street, the wash or a window well.', 'flood storm basement'),
    ('Mold and contamination', 'Work that needs containment and protective gear.', 'mold moldinsp sewage biohazard'),
    ('Fire, belongings and rebuilding', 'Getting rooms and possessions back after the emergency.', 'fire contents rebuild'),
    ('By type of property', 'How the work changes for a home and for a business.', 'residential commercial'),
]
SYMPTOMS = [
    ('Water is standing on the floor', 'extraction'),
    ('It was mopped up but still smells damp', 'removal'),
    ('The leak is fixed and the wall is still wet', 'drying'),
    ('Rooms feel humid, or a second home smells stale', 'dehu'),
    ('Muddy water came in under a door', 'flood'),
    ('The ceiling drips when it rains', 'storm'),
    ('A toilet or shower drain backed up', 'sewage'),
    ('There is a musty smell and no visible cause', 'moldinsp'),
    ('You can see mold', 'mold'),
    ('Walls are open and dry, and need rebuilding', 'rebuild'),
]


def fill(markup):
    """Writes the number into every data-phone spot, or its data-blank text (nothing if it has none) without one."""
    def spot(m):
        tag, attrs = m[1], re.sub(r' href="[^"]*"', '', m[2])
        get = lambda name: html.unescape((re.search(rf' {name}="([^"]*)"', attrs) or ['', ''])[1])
        if NUMBER:
            text, href = get('data-phone').replace('{}', NUMBER), f'tel:+1{DIGITS}'
        else:
            text, href = get('data-blank'), '#request'
        return f'<{tag}{attrs}' + (f' href="{href}"' if tag == 'a' and text else '') + f'>{text}</{tag}>'
    return re.sub(r'<(a|span)((?: [\w-]+="[^"]*")*? data-phone="[^"]*"(?: [\w-]+="[^"]*")*)>.*?</\1>(?!</a>)', spot, markup, flags=re.S)


def choose(text):
    """{{with a number||without one}} in the page texts. {phone} is the number and (phone) its call link."""
    text = re.sub(r'\{\{(.*?)\|\|(.*?)\}\}(?!\})', lambda m: m[1 if NUMBER else 2], text)
    return text.replace('{phone}', NUMBER).replace('](phone)', f'](tel:+1{DIGITS})')


def homepage():
    """The homepage is edited by hand. Only its number, call links, descriptions and schema phone are set here."""
    path = ROOT / 'index.html'
    src = fill(path.read_text())
    src = re.sub(r'(homes and businesses, 24/7\.)(?: Call \(\d{3}\) \d{3}-\d{4}\.)?(?=")', r'\1' + (f' Call {NUMBER}.' if NUMBER else ''), src)
    src = re.sub(r'\n *"telephone": "[^"]*",', '', src)
    if NUMBER:
        src = re.sub(r'\n( *)"email":', rf'\n\1"telephone": "{SCHEMA_PHONE}",\n\1"email":', src)
    if src != path.read_text():
        path.write_text(src)


def parse(path):
    """One file holds several pages. See README for the format."""
    pages, page, sec = [], None, None
    for n, line in enumerate(choose(path.read_text()).splitlines(), 1):
        line = line.strip()
        if not line:
            continue
        try:
            if line.startswith('=== '):
                key, slug, name = [x.strip() for x in line[4:].split('|')]
                page = {'key': key, 'slug': slug, 'name': name, 'imgs': {}}
                pages.append(page)
                sec = None
            elif line.startswith('-- '):
                sec, _, title = line[3:].partition(':')
                title, _, sub = title.partition(' | ')
                page[sec] = {'title': title.strip(), 'sub': sub.strip(), 'items': []}
            elif sec is None:
                k, _, v = line.partition(':')
                page[k] = v.strip()
            elif line.startswith('img: '):
                spec, alt, photo = [x.strip() for x in line[5:].split(' :: ')]
                slot = f"case-{len(page[sec]['items'])}" if sec == 'cases' else sec
                page['imgs'][slot] = (spec, alt, photo)
            elif line.startswith('checks: '):
                page['checks'] = [x.strip() for x in line[8:].split('|')]
            elif sec == 'about':
                page[sec]['items'].append(line)
            elif re.match(r'note: |source: ', line):
                k, _, v = line.partition(': ')
                page[sec][k] = v
            elif re.match(r'band: |related: ', line):
                k, _, v = line.partition(': ')
                page[k] = v.split() if k == 'related' else v
            else:
                page[sec]['items'].append([x.strip() for x in line.split(' :: ')])
        except Exception as e:
            raise SystemExit(f'{path.name}:{n}: {e}\n{line}')
    return pages


def parse_blog(path):
    """One file holds several posts. See README for the format."""
    posts = []
    for n, line in enumerate(choose(path.read_text()).splitlines(), 1):
        line = re.sub(r'"([^"]*)"', r'“\1”', line.strip()).replace("'", '’')
        if not line:
            continue
        if line.startswith('=== '):
            parts = [x.strip() for x in line[4:].split('|')]
            if len(parts) != 4 or parts[1] not in BLOG_TOPICS:
                raise SystemExit(f'{path.name}:{n}: expected === slug | topic | photo | headline')
            posts.append(dict(zip(('slug', 'topic', 'photo', 'h1'), parts), body=[], faq=[]))
        elif not posts[-1]['body'] and re.match(r'(title|desc|lead|rel|updated): ', line):
            k, _, v = line.partition(': ')
            posts[-1][k] = v
        else:
            posts[-1]['body'].append(line)
    return posts


PAGES = [p for f in sorted((HERE / 'pages').glob('*.txt')) for p in parse(f)]
BY_KEY = {p['key']: p for p in PAGES}
*AREAS, AREA_HUB = [p for f in sorted((HERE / 'areas').glob('*.txt')) for p in parse(f)]
AREA_BY_KEY = {p['key']: p for p in AREAS}
PRICING, = parse(HERE / 'main' / 'pricing.txt')
FAQ, = parse(HERE / 'main' / 'faq.txt')
CONTACT, = parse(HERE / 'main' / 'contact.txt')
POSTS = [p for f in sorted((HERE / 'blog').glob('*.txt')) for p in parse_blog(f)]
POST_BY_SLUG = {p['slug']: p for p in POSTS}
assert len(POST_BY_SLUG) == len(POSTS), 'Two posts share a slug'
for i, p in enumerate(POSTS):
    p['date'] = BLOG_START + datetime.timedelta(days=i // PER_DAY)
LIVE_POSTS = [p for p in POSTS if p['date'] <= TODAY or '--all' in sys.argv]
FAQ_TOPICS = 'emergency basics drying mold walls floors pipes floods cost insurance repairs working'.split()
AREA_GROUPS = [
    ('Scottsdale neighborhoods', 'Nine parts of the city, from 1950s ranch homes to desert houses below Pinnacle Peak.', 'oldtown south central mccormick gainey dcranch grayhawk troon north'),
    ('Nearby cities and communities', 'Six neighbors with their own housing, water systems and local rules.', 'paradise talkingstick phoenix mesa tempe fountain'),
]
CITIES = AREA_GROUPS[1][2].split()
AREA_WATCH = [
    ('oldtown', 'Leaks between attached homes, flat roofs, very hard water'),
    ('south', 'Cast-iron drains, galvanized pipe and the city’s hardest water'),
    ('central', 'Low patio-home roofs, shared walls and the greenbelt'),
    ('mccormick', 'Slab leaks and worn shower pans in 1970s and 80s homes'),
    ('gainey', 'Second-floor bathrooms, laundry and attic AC drains'),
    ('dcranch', 'Reata Wash floodplain and first-generation water heaters'),
    ('grayhawk', 'Aging roof underlayment and shared condo plumbing'),
    ('troon', 'Long leaks in seasonal homes, desert washes'),
    ('north', 'Sheet flow, mapped floodplains and long private water lines'),
    ('paradise', 'Hillside runoff and unseen leaks in large homes'),
    ('talkingstick', 'Hotel, restaurant and office leaks, tribal permits'),
    ('phoenix', 'Old steel and cast-iron pipe, sewer blockages, rooftop AC'),
    ('mesa', 'Street flooding, flood irrigation and manufactured-home leaks'),
    ('tempe', 'Orangeburg sewer pipe, rentals and storm-damaged roofs'),
    ('fountain', 'Runoff on slopes and damp lower levels'),
]
# Published pages. To hold one back, list the published keys here instead. The services hub needs all of them.
LIVE = set(BY_KEY)
if '--all' in sys.argv:  # local preview of everything, never commit the result
    LIVE = set(BY_KEY)
HUB = '/services/' if LIVE == set(BY_KEY) else '/#services'
FILLERS = [
    ('/', 'Water Damage Restoration', 'The full job, from first inspection to finished repairs.'),
    ('/#cost', 'What It Costs', 'Published price ranges to help you judge a quote.'),
    ('/#insurance', 'Insurance Help', 'What is often covered and what your adjuster needs.'),
    ('/#process', 'Our Process', 'Four steps from soaked to restored.'),
    ('/#areas', 'Areas We Serve', 'Neighborhoods and ZIP codes in and around Scottsdale.'),
]


# AI crawlers named in robots.txt: search, training and pages a user asks an assistant to open.
AI_BOTS = '''OAI-SearchBot ChatGPT-User GPTBot
Claude-SearchBot Claude-User ClaudeBot
PerplexityBot Perplexity-User
Google-Extended Applebot-Extended Amazonbot meta-externalagent CCBot'''.split()


def llms_txt():
    """A summary of the site for AI assistants, in the format of llmstxt.org."""
    def row(name, path, about):
        return f'- [{name}]({SITE}{path}): {plain(about)}'
    phone = f'- Phone: {NUMBER}\n' if NUMBER else ''
    live = [p for p in PAGES if p['key'] in LIVE]
    blog_rows = '## Blog\n\n' + '\n'.join(row(p['h1'], f"/blog/{p['slug']}/", p['desc']) for p in reversed(LIVE_POSTS)) + '\n\n' if LIVE_POSTS else ''
    return f'''# {BRAND}

> Water damage restoration in Scottsdale, Arizona, for homes and businesses: emergency water extraction, structural drying, mold remediation, sewage cleanup and repairs. Open 24 hours, 7 days a week.

{phone}- Email: waterdamagerestorationsocttdal@gmail.com
- Hours: open 24 hours, 7 days a week
- Service area: Scottsdale, AZ and nearby areas
- Licensed and insured, IICRC certified
- Free inspection, same-day service, direct insurance billing
- Prices: a written scope and price before work starts. Price ranges on the site are published market figures, not this business's own rates.

## Main pages

{row('Home', '/', 'Services, process, costs, insurance and common questions.')}
{row('Water damage restoration cost', f"/{PRICING['slug']}/", PRICING['desc'])}
{row('Questions and answers', f"/{FAQ['slug']}/", FAQ['desc'])}
{row('Contact', f"/{CONTACT['slug']}/", 'Phone, email and request form, and what happens after you get in touch.' if NUMBER else 'Email and request form, and what happens after you get in touch.')}

## Services

{chr(10).join(row(p['name'], f"/{p['slug']}/", p['card']) for p in live)}

## Areas

{chr(10).join(row(p['name'], f"/{p['slug']}/", dict(AREA_WATCH)[p['key']] + '.') for p in AREAS)}

{blog_rows}## Optional

{row('All services', '/services/', 'Every service on one page, sorted by problem.')}
{row('All areas', f"/{AREA_HUB['slug']}/", AREA_HUB['desc'])}
'''


def agent_files():
    """A catalog for AI agents (agenticresourcediscovery.org) and the one resource it lists: how to get help from us."""
    skill = 'request-water-damage-help'
    host = SITE.split('//')[1]
    about = f'Get help from {BRAND} for a leak, flood, sewage backup, mold or storm damage in or near Scottsdale, Arizona.'
    ways = (f'- Water still running or standing: give the person the number to call, {NUMBER}. The line is open 24 hours.\n' if NUMBER else '') + f'- {"Anything else" if NUMBER else "At any hour"}: the request form at {SITE}/contact-us/ or email waterdamagerestorationsocttdal@gmail.com.'
    catalog = {'specVersion': '1.0', 'host': {'displayName': BRAND, 'documentationUrl': f'{SITE}/llms.txt'}, 'entries': [{
        'identifier': f'urn:air:{host}:{skill}:skill', 'displayName': 'Request water damage help in Scottsdale', 'description': about,
        'type': 'application/agent-skills+md', 'url': f'{SITE}/agent-skills/{skill}/SKILL.md',
        'representativeQueries': ['Who can help with water damage in Scottsdale right now?', 'Book a free water damage inspection in Scottsdale, AZ', 'My ceiling is leaking in Scottsdale. Who should I contact?', 'How do I request water extraction in North Scottsdale?']}]}
    # GitHub Pages removes the first header block, so the skill keeps its own.
    return {'.well-known/ai-catalog.json': json.dumps(catalog, indent=2) + '\n', f'agent-skills/{skill}/SKILL.txt': f'''---
permalink: /agent-skills/{skill}/SKILL.md
---
---
name: {skill}
description: {about} Use when someone needs water removed, a property dried or damage repaired there.
---

# Request water damage help in Scottsdale

1. Safety first. If anyone is in danger, tell the person to call 911. If water is still running and it is safe, tell them to close the main shut-off valve and stay away from wet outlets.
2. Ask for the address and ZIP code, where the water came from, when it started, whether it has stopped, and which rooms are wet.
3. Choose the way to get in touch:

{ways}

4. The form needs a name, phone number and ZIP code. Show the person what will be sent, and send it only after they agree.

Service area: Scottsdale, AZ and nearby areas ({SITE}/areas-we-serve/). The inspection is free. The price is given in writing after the inspection, so do not quote one. Typical market prices are at {SITE}/{PRICING['slug']}/.
'''}


def url(target):
    if target == 'home':
        return '/'
    page = BY_KEY.get(target) or AREA_BY_KEY.get(target)
    return f"/{page['slug']}/" if page else target


def esc(text):
    return html.escape(text, quote=False)


def rich(text):
    """Escapes text and turns [label](target) into a link."""
    def link(m):
        if m[2] in BY_KEY and m[2] not in LIVE:
            return m[1]
        if m[2].startswith('blog:'):  # a post that is not out yet is named without a link
            post = POST_BY_SLUG.get(m[2][5:]) or sys.exit(f'No blog post named {m[2][5:]!r}')
            return f'<a href="/blog/{post["slug"]}/">{m[1]}</a>' if post in LIVE_POSTS else m[1]
        href = url(m[2])
        if not re.match(r'tel:|mailto:|#request$|/(?!/)', href):
            raise SystemExit(f'Unknown link target: {m[2]}')
        return f'<a href="{html.escape(href)}">{m[1]}</a>'
    return re.sub(r'\[([^\]]+)\]\((\S+?)\)(?=\W|$)', link, esc(text))


def plain(text):
    return re.sub(r'\[([^\]]+)\]\((\S+?)\)(?=\W|$)', r'\1', text)


def image(page, slot, cls='', lazy=True):
    """The photo named in the `img:` line. Until that file exists, the spot shows an illustration."""
    w, h = SIZES[slot]
    spec, alt, photo = page['imgs'][slot]
    base = f'assets/img/services/{photo}'
    if (ROOT / f'{base}.webp').exists():
        src = f'/{base}.webp'
    else:
        out = ROOT / f'{base}.svg'
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(scene(spec, w, h))
        src, alt = f'/{base}.svg', f'Illustration: {alt[0].lower()}{alt[1:]}'
    load = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    return f'<img{cls} src="{src}" width="{w}" height="{h}" alt="{html.escape(alt)}"{load}>'


def hero_image(page):
    if 'heroimg' in page:
        alt, photo = [x.strip() for x in page['heroimg'].split(' :: ')]
        base = f'/assets/img/services/{photo}'
        small = f' srcset="{base}-900.webp 900w, {base}.webp 1400w" sizes="100vw"' if (ROOT / f'{base[1:]}-900.webp').exists() else ''
        return f'<img class="hero-art own" src="{base}.webp"{small} width="1400" height="781" alt="{html.escape(alt)}" fetchpriority="high">'
    if page['hero'] == 'photo':
        return f'<img class="hero-art whole" src="{HERO_PHOTO}-1553.webp" srcset="{HERO_PHOTO}-900.webp 900w, {HERO_PHOTO}-1553.webp 1553w" sizes="100vw" width="1553" height="1013" alt="{HERO_ALT}" fetchpriority="high">'
    page['imgs']['hero'] = tuple(x.strip() for x in page['hero'].split(' :: '))
    return image(page, 'hero', ' class="hero-art"', lazy=False)


def shell():
    """Header, footer and call bar from the homepage, adjusted for inner pages."""
    src = (ROOT / 'index.html').read_text()
    src = src.replace('="assets/', '="/assets/').replace('="favicon', '="/favicon')
    head_links = '\n'.join(re.findall(r'<link rel="(?:icon|apple-touch-icon|preload|stylesheet)".*?>', src))
    top = src[src.index('<a class="skip"'):src.index('<main')]
    end = src[src.index('<footer'):]
    # Inner pages show the service area in the top bar instead of the homepage credentials.
    top = re.sub(r'\s*<span class="topbar-more">[^\n]*', '\n    <span class="topbar-more">Scottsdale and nearby cities</span>', top)
    local = lambda s: re.sub(r'href="#(?!main|request)', 'href="/#', s)
    return head_links, local(top), local(end)


homepage()
HEAD_LINKS, TOP, END = shell()
PROVIDER = {'@type': 'LocalBusiness', '@id': f'{SITE}/#business', 'name': BRAND, 'url': f'{SITE}/', **({'telephone': SCHEMA_PHONE} if NUMBER else {}), 'image': f'{SITE}/assets/img/desert-homes-in-rain-social-card.jpg',
            'address': {'@type': 'PostalAddress', 'addressLocality': 'Scottsdale', 'addressRegion': 'AZ', 'addressCountry': 'US'},
            'openingHoursSpecification': {'@type': 'OpeningHoursSpecification', 'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'], 'opens': '00:00', 'closes': '23:59'}}


def form(selected, band):
    options = ''.join(f'<option{" selected" if p["key"] == selected else ""}>{esc(p["name"])}</option>' for p in PAGES)
    return f'''<section class="navy callband" id="request">
  <div class="wrap">
    <div>
      <h2>{esc(band)}</h2>
      {PHONE_LG}
      <h2 class="sub">Tell us what happened</h2>
      <p class="say"><span data-phone="If water is still moving, call. It is faster. For anything else, send" data-blank="Send"></span> the details and we will get back to you.</p>
      <dl class="contact">
        <div><dt>Phone</dt><dd><a data-phone="{{}}"></a></dd></div>
        <div><dt>Email</dt><dd class="mail"><a href="mailto:waterdamagerestorationsocttdal@gmail.com">waterdamagerestorationsocttdal<wbr>@gmail.com</a></dd></div>
        <div><dt>Hours</dt><dd>Open 24 hours, 7 days a week</dd></div>
        <div><dt>Service area</dt><dd>Serving Scottsdale, AZ and nearby areas</dd></div>
      </dl>
    </div>
    <form class="card-form js-form" method="post" aria-label="Request help" novalidate>
      <div class="fields">
        <label>Name<input name="name" autocomplete="name" required></label>
        <label>Phone<input name="phone" type="tel" autocomplete="tel" required></label>
        <label>ZIP code<input name="zip" inputmode="numeric" autocomplete="postal-code" pattern="[0-9]{{5}}" maxlength="5" required></label>
        <label>Service<select name="service"><option>Not sure</option>{options}</select></label>
        <label class="full">What happened?<textarea name="message" rows="4" placeholder="Where is the damage, and when did it start?"></textarea></label>
      </div>
      <input class="vh" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">
      <button class="btn" type="submit">Send request</button>
      <p class="form-status" role="status"></p>
    </form>
  </div>
</section>'''


CHANGED = set()


def document(path, title, desc, graph, main, kind='website', img='assets/img/desert-homes-in-rain-social-card.jpg'):
    if len(title) > 60 or len(desc) > 155:
        raise SystemExit(f'/{path}/: title is {len(title)} of 60 characters, description {len(desc)} of 155')
    img = f'{SITE}/{img}'
    data = json.dumps({'@context': 'https://schema.org', '@graph': graph}, indent=1, ensure_ascii=False).replace('</', '<\\/')
    q = html.escape
    page = fill(f'''<!doctype html>
<html lang="en-US">
<!-- Built by _build/build.py. Edit the texts in _build, not this file. -->
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{q(title)}</title>
<meta name="description" content="{q(desc)}">
<link rel="canonical" href="{SITE}/{path}/">
<meta property="og:type" content="{kind}">
<meta property="og:title" content="{q(title)}">
<meta property="og:description" content="{q(desc)}">
<meta property="og:url" content="{SITE}/{path}/">
<meta property="og:image" content="{img}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0B1F3A">
{HEAD_LINKS}
<script type="application/ld+json">
{data}
</script>
</head>
<body class="inner">
{TOP}<main id="main">

{main}

</main>

{END}''')
    out = ROOT / path / 'index.html'
    if not out.exists() or out.read_text() != page:
        CHANGED.add(f'/{path}/')
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page)


def crumbs_schema(path, trail):
    return {'@type': 'BreadcrumbList', '@id': f'{SITE}/{path}/#breadcrumb', 'itemListElement': [
        {'@type': 'ListItem', 'position': i, 'name': n, 'item': SITE + u} for i, (n, u) in enumerate(trail, 1)]}


def hero(img, crumbs, eyebrow, h1, lead):
    return f'''<section class="page-hero{' hero-whole' if 'hero-art whole' in img else ''}">
  {img}
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><ol>{crumbs}</ol></nav>
    <p class="eyebrow">{esc(eyebrow)}</p>
    <h1>{words(h1)}</h1>
    <p class="lead">{rich(lead)}</p>
    <div class="cta-row">{PHONE_LG}<a class="btn btn-lg btn-line" href="#request">Request help</a></div>
  </div>
</section>'''


def words(text):
    """Wraps each word of the main heading so it can rise into place."""
    return ' '.join(f'<span class="w"><span style="--i:{i}">{esc(w)}</span></span>' for i, w in enumerate(text.split()))


def intro(eyebrow, sec):
    sub = f'<p>{rich(sec["sub"])}</p>' if sec['sub'] else ''
    return f'<div class="intro"><p class="eyebrow">{eyebrow}</p><h2>{esc(sec["title"])}</h2>{sub}</div>'


def cards(items, cls=''):
    return f'<ol class="cards4{cls}">' + ''.join(f'<li><h3>{esc(t)}</h3><p>{rich(x)}</p></li>' for t, x in items) + '</ol>'


def related(keys):
    items = [(url(k), BY_KEY[k]['name'], BY_KEY[k]['card']) for k in keys if k in LIVE]
    if len(items) < 3 and LIVE != set(BY_KEY):
        items += FILLERS[:6 - len(items)]
    return '<ul class="rel">' + ''.join(f'<li><a href="{u}"><h3>{esc(n)}</h3><p>{esc(x)}</p></a></li>' for u, n, x in items) + '</ul>'


def service_page(p):
    slug, name = p['slug'], p['name']
    a, inc, pro, tools, cases, prob, proof, faq = (p[k] for k in 'about included process tools cases problems proof faq'.split())
    first, *rest = a['items']
    steps = ''.join(f'<details name="steps" data-get="{html.escape(get)}"{" open" if i == 0 else ""}><summary>{esc(t)}</summary><p>{rich(x)}</p></details>' for i, (t, x, get) in enumerate(pro['items']))
    rows = ''.join(f'''<article class="case">
      <div class="shot">{image(p, f"case-{i}")}</div>
      <div><h3>{esc(t)}</h3><p>{rich(x)}</p><p><strong>What it takes:</strong> {rich(y)}</p><a class="more" href="#request">Ask about this<span class="vh">: {esc(t)}</span></a></div>
    </article>''' for i, (t, x, y) in enumerate(cases['items'], 1))
    probs = ''
    for t, x in prob['items']:
        x, _, to = x.rpartition(' > ')
        probs += f'<li><h3>{esc(t)}</h3><p>{rich(x)}</p>' + (f'<a href="{url(to)}">{esc(BY_KEY[to]["name"])}</a>' if to in LIVE else '') + '</li>'
    proofs = ''.join(f'<li><h3>{esc(t)}</h3><p>{rich(x)}</p></li>' for t, x in proof['items'])
    qa = ''.join(f'<details{" open" if i == 0 else ""}><summary><h3>{esc(q)}</h3></summary><p>{rich(x)}</p></details>' for i, (q, x) in enumerate(faq['items']))
    get = pro['items'][0]
    main = f'''{hero(hero_image(p), f'<li><a href="/">Home</a></li><li><a href="{HUB}">Services</a></li><li aria-current="page">{esc(name)}</li>', p['eyebrow'], f'{name} in Scottsdale, AZ', p['lead'])}

<section class="section paper">
  <div class="wrap split">
    <div class="shot">{image(p, 'about')}</div>
    <div>
      <p class="eyebrow">About this service</p>
      <h2>{esc(a['title'])}</h2>
      <p class="first">{rich(first)}</p>
      {''.join(f'<p>{rich(x)}</p>' for x in rest)}
      <ul class="ticks">{''.join(f'<li>{esc(x)}</li>' for x in p['checks'])}</ul>
      {PHONE}
    </div>
  </div>
</section>

<section class="section ice">
  <div class="wrap">
    {intro("What’s included", inc)}
    {cards(inc['items'], ' tick')}
  </div>
</section>

<section class="section frost">
  <div class="wrap proc">
    <div class="proc-media"><div class="shot">
      {image(p, 'process')}
      <div class="step-card" aria-hidden="true"><small>Step 1 of 5: you get</small><strong>{esc(get[2])}</strong><i style="width:20%"></i></div>
    </div></div>
    <div>
      <p class="eyebrow">How it works</p>
      <h2>{esc(pro['title'])}</h2>
      <div class="qa steps-list">{steps}</div>
    </div>
  </div>
</section>

<section class="section paper">
  <div class="wrap">
    {intro('Tools and methods', tools)}
    {cards(tools['items'])}
  </div>
</section>

<section class="section ice">
  <div class="wrap">
    {intro('Common situations', cases)}
    {rows}
  </div>
</section>

<section class="section navy">
  <div class="wrap probs">
    <div>
      <p class="eyebrow">Problems we solve</p>
      <h2>{esc(prob['title'])}</h2>
      <p>{rich(prob['sub'])}</p>
      {PHONE}
    </div>
    <ol>{probs}</ol>
  </div>
</section>

<section class="section frost">
  <div class="wrap">
    {intro('Proof you can check', proof)}
    <ul class="proof">{proofs}</ul>
  </div>
</section>

<section class="section paper">
  <div class="wrap faq">
    <div>
      <p class="eyebrow">Good questions</p>
      <h2>{esc(faq['title'])}</h2>
      <p>More on <a href="/water-damage-restoration-cost-scottsdale/">typical costs</a> and <a href="/#insurance">insurance</a>.</p>
      {PHONE}
    </div>
    <div class="qa">{qa}</div>
  </div>
</section>

<section class="section ice">
  <div class="wrap">
    <div class="intro"><p class="eyebrow">More services</p><h2>Related services in Scottsdale</h2><p>Part of our <a href="/">water damage restoration in Scottsdale</a>. See <a href="{HUB}">all services</a>.</p></div>
    {related(p['related'])}
  </div>
</section>

{form(p['key'], p['band'])}'''
    graph = [
        {'@type': 'Service', '@id': f'{SITE}/{slug}/#service', 'name': f'{name} in Scottsdale, AZ', 'serviceType': name, 'description': p['desc'], 'url': f'{SITE}/{slug}/',
         'areaServed': {'@type': 'City', 'name': 'Scottsdale', 'containedInPlace': {'@type': 'State', 'name': 'Arizona'}},
         'provider': PROVIDER},
        crumbs_schema(slug, [('Home', '/'), ('Services', HUB), (name, f'/{slug}/')]),
        {'@type': 'FAQPage', '@id': f'{SITE}/{slug}/#faq', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': plain(x)}} for q, x in faq['items']]},
    ]
    document(slug, p['title'], p['desc'], graph, main)


def hub():
    photo = f'<img class="hero-art whole" src="{HERO_PHOTO}-1553.webp" srcset="{HERO_PHOTO}-900.webp 900w, {HERO_PHOTO}-1553.webp 1553w" sizes="100vw" width="1553" height="1013" alt="{HERO_ALT}" fetchpriority="high">'
    groups = ''.join(f'<div class="group"><div><h2>{t}</h2><p>{s}</p></div>{related(k.split())}</div>' for t, s, k in GROUPS)
    assert sorted(k for g in GROUPS for k in g[2].split()) == sorted(BY_KEY)
    rows = ''.join(f'<tr><th scope="row">{esc(s)}</th><td><a href="{url(k)}">{esc(BY_KEY[k]["name"])}</a></td></tr>' for s, k in SYMPTOMS)
    main = f'''{hero(photo, '<li><a href="/">Home</a></li><li aria-current="page">Services</li>', 'All 17 services', 'Water Damage Restoration Services in Scottsdale, AZ', 'Water damage restoration services in Scottsdale run from the first pump to the last coat of paint. Find your situation below, or call and describe it, and we will point you to the right starting place.')}

<section class="section ice">
  <div class="wrap split pick-row">
    <div>
      <p class="eyebrow">Start here</p>
      <h2>Which service do you need?</h2>
      <p>Most jobs use two or three services in a row. Pick the line that sounds most like your day.</p>
      {PHONE}
    </div>
    <div class="table-wrap"><table class="pick"><thead><tr><th scope="col">What you see</th><th scope="col">Start with</th></tr></thead><tbody>{rows}</tbody></table></div>
  </div>
</section>

<section class="section frost">
  <div class="wrap">{groups}</div>
</section>

{form(None, 'Not sure where to start?')}'''
    graph = [
        {'@type': 'CollectionPage', '@id': f'{SITE}/services/#page', 'name': 'Water damage restoration services in Scottsdale, AZ', 'url': f'{SITE}/services/', 'about': {'@id': f'{SITE}/#business'}},
        crumbs_schema('services', [('Home', '/'), ('Services', '/services/')]),
        {'@type': 'ItemList', '@id': f'{SITE}/services/#list', 'itemListElement': [{'@type': 'ListItem', 'position': i, 'name': p['name'], 'url': f"{SITE}/{p['slug']}/"} for i, p in enumerate(PAGES, 1)]},
    ]
    document('services', 'Water Damage Restoration Services Scottsdale, AZ | 24/7', 'Water damage restoration services in Scottsdale for homes and businesses: extraction, drying, mold, sewage, flood, fire and repairs.' + (f' Call {NUMBER}.' if NUMBER else ''), graph, main)


def area_photo(ref):
    """An area page reuses a service photo, named as <service key>/<spot>, with that photo's alt text."""
    key, _, spot = ref.partition('/')
    return image(BY_KEY[key], spot)


def area_hero(key):
    if key == 'aerial':
        base = '/assets/img/desert-neighborhood-lakes-aerial'
        return f'<img class="hero-art own" src="{base}-1400.webp" srcset="{base}-800.webp 800w, {base}-1400.webp 1400w" sizes="100vw" width="1400" height="781" alt="Desert neighborhood with lakes and tile-roofed homes seen from the air" fetchpriority="high">'
    return hero_image(BY_KEY[key])


def area_cards(keys):
    return '<ul class="rel">' + ''.join(f'<li><a href="{url(k)}"><h3>{esc(AREA_BY_KEY[k]["name"])}</h3><p>{esc(AREA_BY_KEY[k]["card"])}</p></a></li>' for k in keys) + '</ul>'


def faq_html(items):
    return ''.join(f'<details{" open" if i == 0 else ""}><summary><h3>{esc(q)}</h3></summary><p>{rich(x)}</p></details>' for i, (q, x) in enumerate(items))


def faq_schema(path, items):
    return {'@type': 'FAQPage', '@id': f'{SITE}/{path}/#faq', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': plain(x)}} for q, x in items]}


def area_page(p):
    slug, name = p['slug'], p['name']
    a, facts, risks, pro, cases, needs, who, faq = (p[k] for k in 'about facts risks process cases needs who faq'.split())
    top, about, process, *shots = p['photos'].split()
    where = p.get('place') or (f'{name}, AZ' if p['key'] in CITIES or 'Scottsdale' in name else f'{name}, Scottsdale, AZ')
    first, *rest = a['items']
    rows = ''.join(f'<tr><th scope="row">{esc(t)}</th><td>{rich(x)}</td></tr>' for t, x in facts['items'])
    steps = ''.join(f'<details name="steps" data-get="{html.escape(get)}"{" open" if i == 0 else ""}><summary>{esc(t)}</summary><p>{rich(x)}</p></details>' for i, (t, x, get) in enumerate(pro['items']))
    situations = ''.join(f'''<article class="case">
      <div class="shot">{area_photo(ref)}</div>
      <div><h3>{esc(t)}</h3><p>{rich(x)}</p><p><strong>What it takes:</strong> {rich(y)}</p><a class="more" href="#request">Ask about this<span class="vh">: {esc(t)}</span></a></div>
    </article>''' for ref, (t, x, y) in zip(shots, cases['items'], strict=True))
    services = ''
    for t, x in needs['items']:
        x, _, to = x.rpartition(' > ')
        services += f'<li><h3>{esc(t)}</h3><p>{rich(x)}</p><a href="{url(to)}">{esc(BY_KEY[to]["name"])}</a></li>'
    offer = f'''

<section class="section frost">
  <div class="wrap">
    {intro('When you call', p['offer'])}
    {cards(p['offer']['items'], ' tick')}
  </div>
</section>''' if 'offer' in p else ''
    contacts = ''.join(f'<li><h3>{esc(t)}</h3><p>{rich(x)}</p></li>' for t, x in who['items'])
    main = f'''{hero(area_hero(top), f'<li><a href="/">Home</a></li><li><a href="/areas-we-serve/">Areas</a></li><li aria-current="page">{esc(name)}</li>', p['eyebrow'], f'Water Damage Restoration in {where}', p['lead'])}

<section class="section paper">
  <div class="wrap split">
    <div class="shot">{area_photo(about)}</div>
    <div>
      <p class="eyebrow">Water damage in {esc(name)}</p>
      <h2>{esc(a['title'])}</h2>
      <p class="first">{rich(first)}</p>
      {''.join(f'<p>{rich(x)}</p>' for x in rest)}
      <ul class="ticks">{''.join(f'<li>{esc(x)}</li>' for x in p['checks'])}</ul>
      {PHONE}
    </div>
  </div>
</section>

<section class="section ice">
  <div class="wrap split pick-row">
    <div>
      <p class="eyebrow">Local facts</p>
      <h2>{esc(facts['title'])}</h2>
      <p>{rich(facts['sub'])}</p>
      {PHONE}
    </div>
    <div class="table-wrap"><table class="pick"><tbody>{rows}</tbody></table></div>
  </div>
</section>{offer}

<section class="section paper">
  <div class="wrap">
    {intro('Common causes', risks)}
    {cards(risks['items'])}
  </div>
</section>

<section class="section frost">
  <div class="wrap proc">
    <div class="proc-media"><div class="shot">
      {area_photo(process)}
      <div class="step-card" aria-hidden="true"><small>Step 1 of 5: you get</small><strong>{esc(pro['items'][0][2])}</strong><i style="width:20%"></i></div>
    </div></div>
    <div>
      <p class="eyebrow">How it works</p>
      <h2>{esc(pro['title'])}</h2>
      <div class="qa steps-list">{steps}</div>
    </div>
  </div>
</section>

<section class="section ice">
  <div class="wrap">
    {intro('Common situations', cases)}
    {situations}
  </div>
</section>

<section class="section navy">
  <div class="wrap probs">
    <div>
      <p class="eyebrow">Services in {esc(name)}</p>
      <h2>{esc(needs['title'])}</h2>
      <p>{rich(needs['sub'])} See <a href="{HUB}">all 17 services</a>.</p>
      {PHONE}
    </div>
    <ol>{services}</ol>
  </div>
</section>

<section class="section frost">
  <div class="wrap">
    {intro('Good to know', who)}
    <ul class="proof">{contacts}</ul>
  </div>
</section>

<section class="section paper">
  <div class="wrap faq">
    <div>
      <p class="eyebrow">Good questions</p>
      <h2>{esc(faq['title'])}</h2>
      <p>More on <a href="/water-damage-restoration-cost-scottsdale/">typical costs</a> and <a href="/#insurance">insurance</a>.</p>
      {PHONE}
    </div>
    <div class="qa">{faq_html(faq['items'])}</div>
  </div>
</section>

<section class="section ice">
  <div class="wrap">
    <div class="intro"><p class="eyebrow">Nearby areas</p><h2>We also serve these areas</h2><p>Part of our <a href="/">water damage restoration in Scottsdale</a> and nearby cities. See <a href="/areas-we-serve/">all areas</a>.</p></div>
    {area_cards(p['related'])}
  </div>
</section>

{form(None, p['band'])}'''
    city = p['key'] in CITIES
    place = {'@type': 'City' if city and p['key'] != 'talkingstick' else 'Place', 'name': name, 'containedInPlace': {'@type': 'State', 'name': 'Arizona'} if city else {'@type': 'City', 'name': 'Scottsdale'}}
    graph = [
        {'@type': 'Service', '@id': f'{SITE}/{slug}/#service', 'name': f'Water Damage Restoration in {where}', 'serviceType': 'Water Damage Restoration', 'description': p['desc'], 'url': f'{SITE}/{slug}/', 'areaServed': place, 'provider': PROVIDER},
        crumbs_schema(slug, [('Home', '/'), ('Areas We Serve', '/areas-we-serve/'), (name, f'/{slug}/')]),
        faq_schema(slug, faq['items']),
    ]
    document(slug, p['title'], p['desc'], graph, main)


def map_section():
    """The map and ZIP codes, taken from the homepage."""
    src = (ROOT / 'index.html').read_text()
    start = src.index('<svg class="map"')
    area_map = src[start:src.index('</svg>', start) + 6]
    zips = re.search(r'<ul class="zips">.*?</ul>', src)[0]
    return f'''<section class="section navy grain areas-sec">
  <div class="wrap">
    <div class="intro"><p class="eyebrow">Map and ZIP codes</p><h2>Our service area</h2></div>
    <div class="areas">
      {area_map}
      <div>
        <h3>ZIP codes</h3>
        {zips}
        <p class="unsure">We also serve Paradise Valley, 85253, and Fountain Hills, 85268. In 85256, call first to confirm coverage. Not sure if we reach you? <a data-phone="Call {{}}" data-blank="Send a request"></a> and give us your ZIP.</p>
      </div>
    </div>
  </div>
</section>'''


def area_hub():
    p = AREA_HUB
    assert sorted(k for g in AREA_GROUPS for k in g[2].split()) == sorted(AREA_BY_KEY) == sorted(k for k, _ in AREA_WATCH)
    groups = ''.join(f'<div class="group"><div><h2>{t}</h2><p>{s}</p></div>{area_cards(k.split())}</div>' for t, s, k in AREA_GROUPS)
    rows = ''.join(f'<tr><th scope="row"><a href="{url(k)}">{esc(AREA_BY_KEY[k]["name"])}</a></th><td>{esc(x)}</td></tr>' for k, x in AREA_WATCH)
    photo = f'<img class="hero-art whole" src="{HERO_PHOTO}-1553.webp" srcset="{HERO_PHOTO}-900.webp 900w, {HERO_PHOTO}-1553.webp 1553w" sizes="100vw" width="1553" height="1013" alt="{HERO_ALT}" fetchpriority="high">'
    main = f'''{hero(photo, '<li><a href="/">Home</a></li><li aria-current="page">Areas</li>', 'Scottsdale and nearby cities', 'Water Damage Restoration Areas in and Around Scottsdale', 'Water damage restoration in Scottsdale and nearby cities, sorted by area: nine neighborhoods and six communities. Open yours to see what usually goes wrong there, how the work runs and who else to call.')}

<section class="section ice">
  <div class="wrap">{groups}</div>
</section>

<section class="section paper">
  <div class="wrap split pick-row">
    <div>
      <p class="eyebrow">Compare areas</p>
      <h2>What to watch for where you live</h2>
      <p>Building age, ground and pipe type change from one area to the next. This is the short version of each page.</p>
      {PHONE}
    </div>
    <div class="table-wrap"><table class="pick"><thead><tr><th scope="col">Area</th><th scope="col">Look here first</th></tr></thead><tbody>{rows}</tbody></table></div>
  </div>
</section>

{map_section()}

<section class="section frost">
  <div class="wrap faq">
    <div>
      <p class="eyebrow">Good questions</p>
      <h2>{esc(p['faq']['title'])}</h2>
      <p>Looking for a type of work instead? See <a href="{HUB}">all services</a>.</p>
      {PHONE}
    </div>
    <div class="qa">{faq_html(p['faq']['items'])}</div>
  </div>
</section>

{form(None, 'Water damage in your area?')}'''
    graph = [
        {'@type': 'CollectionPage', '@id': f'{SITE}/{p["slug"]}/#page', 'name': 'Water damage restoration areas in and around Scottsdale, AZ', 'url': f'{SITE}/{p["slug"]}/', 'about': {'@id': f'{SITE}/#business'}},
        crumbs_schema(p['slug'], [('Home', '/'), ('Areas We Serve', f'/{p["slug"]}/')]),
        {'@type': 'ItemList', '@id': f'{SITE}/{p["slug"]}/#list', 'itemListElement': [{'@type': 'ListItem', 'position': i, 'name': x['name'], 'url': f"{SITE}/{x['slug']}/"} for i, x in enumerate(AREAS, 1)]},
        faq_schema(p['slug'], p['faq']['items']),
    ]
    document(p['slug'], p['title'], p['desc'], graph, main)


def price_table(sec, heads, caption=''):
    """Rows are label :: small print :: one or more prices."""
    head = ''.join(f'<th scope="col">{esc(h)}</th>' for h in heads)
    rows = ''.join(f'<tr><th scope="row">{esc(t)}<small>{esc(x)}</small></th>' + ''.join(f'<td>{esc(c)}</td>' for c in prices) + '</tr>' for t, x, *prices in sec['items'])
    cap = f'<caption>{esc(caption)}</caption>' if caption else ''
    return f'<div class="table-wrap" tabindex="0" role="region" aria-label="{html.escape(caption or sec["title"])}"><table>{cap}<thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>'


def after(sec):
    """The explanation and the source line under a table."""
    return (f'<p class="price-note">{rich(sec["note"])}</p>' if 'note' in sec else '') + (f'<p class="source">{esc(sec["source"])}</p>' if 'source' in sec else '')


def low_high(price):
    """'$4 to $6' -> (4, 6)"""
    return [float(x) for x in re.findall(r'\$([\d.]+)', price)]


def pricing_page():
    p = PRICING
    slug = p['slug']
    answer, quick, size, water, area, rooms, repairs, equipment, save, estimate, insurance, faq = (
        p[k] for k in 'about quick size water area rooms repairs equipment save estimate insurance faq'.split())
    first, *rest = answer['items']
    national = [low_high(r[3]) for r in water['items']]
    area_rows = {**area, 'items': [[t, x] + [f'${lo * int(n):,.0f} to ${hi * int(n):,.0f}' for lo, hi in national] for t, x, n in area['items']]}
    room_rows = ''.join(f'<tr><th scope="row">{esc(t)}</th><td>{esc(x)}</td></tr>' for t, x in rooms['items'])
    claims = ''.join(f'<div><h3>{esc(t)}</h3><p>{rich(x)}</p></div>' for t, x in insurance['items'])
    main = f'''{hero(hero_image(BY_KEY[p['hero']]), '<li><a href="/">Home</a></li><li aria-current="page">Pricing</li>', p['eyebrow'], 'Water Damage Restoration Cost in Scottsdale, AZ', p['lead'])}

<section class="section paper">
  <div class="wrap split pick-row">
    <div>
      <p class="eyebrow">Short answer</p>
      <h2>{esc(answer['title'])}</h2>
      <p class="first">{rich(first)}</p>
      {''.join(f'<p>{rich(x)}</p>' for x in rest)}
      {PHONE}
    </div>
    {price_table(quick, ('Benchmark', 'Published range'))}
  </div>
</section>

<section class="section ice" id="job-size">
  <div class="wrap">
    {intro('By job size', size)}
    {price_table(size, ('Type of job', 'Published range'), 'Phoenix-area published prices, 2026')}
    {after(size)}
  </div>
</section>

<section class="section frost" id="water-type">
  <div class="wrap">
    {intro('By water type', water)}
    {price_table(water, ('Water', 'Phoenix area / sq ft', 'National / sq ft'))}
    {after(water)}
    <h3 class="more-title">{esc(area['title'])}</h3>
    <p class="price-note">{esc(area['sub'])}</p>
    {price_table(area_rows, ('Wet area', 'Clean', 'Gray', 'Black'))}
    {after(area)}
  </div>
</section>

<section class="section paper" id="rooms">
  <div class="wrap split pick-row">
    <div>
      <p class="eyebrow">By room</p>
      <h2>{esc(rooms['title'])}</h2>
      <p>{rich(rooms['sub'])}</p>
      <div class="table-wrap"><table><thead><tr><th scope="col">Room</th><th scope="col">National range</th></tr></thead><tbody>{room_rows}</tbody></table></div>
      {after(rooms)}
    </div>
    <div class="shot">{area_photo(p['photo'])}</div>
  </div>
</section>

<section class="section ice" id="repairs">
  <div class="wrap">
    {intro('After the drying', repairs)}
    {price_table(repairs, ('Work', 'National range'))}
    {after(repairs)}
  </div>
</section>

<section class="section frost" id="equipment">
  <div class="wrap">
    {intro('The daily charges', equipment)}
    {price_table(equipment, ('Machine', 'Published rate'))}
    {after(equipment)}
  </div>
</section>

<section class="section navy" id="save">
  <div class="wrap probs">
    <div>
      <p class="eyebrow">Spend less</p>
      <h2>{esc(save['title'])}</h2>
      <p>{rich(save['sub'])}</p>
      {PHONE}
    </div>
    <ol>{''.join(f'<li><h3>{esc(t)}</h3><p>{rich(x)}</p></li>' for t, x in save['items'])}</ol>
  </div>
</section>

<section class="section paper" id="estimate">
  <div class="wrap">
    {intro('Before you sign', estimate)}
    <ul class="proof">{''.join(f'<li><h3>{esc(t)}</h3><p>{rich(x)}</p></li>' for t, x in estimate['items'])}</ul>
  </div>
</section>

<section class="section ice" id="insurance">
  <div class="wrap">
    {intro('Insurance', insurance)}
    <div class="cover claims">{claims}</div>
    {after(insurance)}
  </div>
</section>

<section class="section frost" id="faq">
  <div class="wrap faq">
    <div>
      <p class="eyebrow">Good questions</p>
      <h2>{esc(faq['title'])}</h2>
      <p>Not sure what your home needs? See <a href="{HUB}">all services</a>.</p>
      {PHONE}
    </div>
    <div class="qa">{faq_html(faq['items'])}</div>
  </div>
</section>

<section class="section paper">
  <div class="wrap">
    <div class="intro"><p class="eyebrow">What you are paying for</p><h2>The services behind the price</h2><p>Each page explains the work, step by step. They are all part of our <a href="/">water damage restoration in Scottsdale</a>.</p></div>
    {related(p['related'].split())}
  </div>
</section>

{form(None, p['band'])}'''
    graph = [
        {'@type': 'WebPage', '@id': f'{SITE}/{slug}/#page', 'name': 'Water Damage Restoration Cost in Scottsdale, AZ', 'description': p['desc'], 'url': f'{SITE}/{slug}/', 'about': {'@id': f'{SITE}/#business'}, 'breadcrumb': {'@id': f'{SITE}/{slug}/#breadcrumb'}},
        crumbs_schema(slug, [('Home', '/'), ('Pricing', f'/{slug}/')]),
        faq_schema(slug, faq['items']),
    ]
    document(slug, p['title'], p['desc'], graph, main)


def faq_page():
    p = FAQ
    slug = p['slug']
    topics = [(k, p[k]) for k in FAQ_TOPICS]
    quick = ''.join(f'<tr><th scope="row">{esc(q)}</th><td>{rich(x)}</td></tr>' for q, x in p['quick']['items'])
    jump = ''.join(f'<li><a href="#{k}">{esc(t["title"])}</a></li>' for k, t in topics)
    sections = ''
    for i, (k, t) in enumerate(topics):
        qa = faq_html(t['items'])
        if i:  # only the first answer on the page starts open
            qa = qa.replace('<details open>', '<details>', 1)
        sections += f'''

<section class="section tight {('paper', 'ice', 'frost')[i % 3]}" id="{k}">
  <div class="wrap faq">
    <div>
      <p class="eyebrow">Topic {i + 1} of {len(topics)}</p>
      <h2>{esc(t['title'])}</h2>
      <p>{rich(t['sub'])}</p>
      {PHONE}
    </div>
    <div class="qa">{qa}</div>
  </div>
</section>'''
    main = f'''{hero(hero_image(BY_KEY[p['hero']]), '<li><a href="/">Home</a></li><li aria-current="page">FAQ</li>', p['eyebrow'], 'Water Damage Restoration FAQ in Scottsdale, AZ', p['lead'])}

<section class="section paper">
  <div class="wrap split pick-row">
    <div>
      <p class="eyebrow">Short on time?</p>
      <h2>{esc(p['quick']['title'])}</h2>
      <p>{rich(p['quick']['sub'])}</p>
      {PHONE}
    </div>
    <div class="table-wrap"><table class="pick"><thead><tr><th scope="col">Question</th><th scope="col">Short answer</th></tr></thead><tbody>{quick}</tbody></table></div>
  </div>
</section>

<section class="section tight frost" id="topics">
  <div class="wrap">
    <div class="intro"><p class="eyebrow">Pick a topic</p><h2>What do you need to know?</h2></div>
    <ul class="links">{jump}</ul>
  </div>
</section>{sections}

<section class="section ice">
  <div class="wrap">
    <div class="intro"><p class="eyebrow">Go deeper</p><h2>See how each job is done</h2><p>These pages explain the work step by step. They are all part of our <a href="/">water damage restoration in Scottsdale</a>.</p></div>
    {related(p['related'].split())}
  </div>
</section>

{form(None, p['band'])}'''
    everything = [item for _, t in topics for item in t['items']]
    names = [q for q, _ in everything]
    assert len(names) == len(set(names)), 'A question appears twice'
    graph = [
        {**faq_schema(slug, everything), 'name': 'Water damage restoration questions and answers for Scottsdale, AZ', 'description': p['desc'], 'url': f'{SITE}/{slug}/', 'about': {'@id': f'{SITE}/#business'}, 'breadcrumb': {'@id': f'{SITE}/{slug}/#breadcrumb'}},
        crumbs_schema(slug, [('Home', '/'), ('FAQ', f'/{slug}/')]),
    ]
    document(slug, p['title'], p['desc'], graph, main)


def contact_page():
    p = CONTACT
    slug = p['slug']
    ways, ready, steps, others, faq = (p[k] for k in 'ways ready steps others faq'.split())
    rows = ''.join(f'<tr><th scope="row">{esc(t)}</th><td>{rich(x)}</td></tr>' for t, x in ways['items'])
    step_list = ''.join(f'<details name="steps" data-get="{html.escape(get)}"{" open" if i == 0 else ""}><summary>{esc(t)}</summary><p>{rich(x)}</p></details>' for i, (t, x, get) in enumerate(steps['items']))
    numbers = ''.join(f'<li><h3>{esc(t)}</h3><p>{rich(x)}</p></li>' for t, x in others['items'])
    main = f'''{hero(hero_image(BY_KEY[p['hero']]), '<li><a href="/">Home</a></li><li aria-current="page">Contact</li>', p['eyebrow'], 'Contact Water Damage Restoration in Scottsdale, AZ', p['lead'])}

{form(None, p['band'])}

<section class="section paper">
  <div class="wrap split pick-row">
    <div>
      <p class="eyebrow">Which one to use</p>
      <h2>{esc(ways['title'])}</h2>
      <p>{rich(ways['sub'])}</p>
      {PHONE}
    </div>
    <div class="table-wrap"><table class="pick"><thead><tr><th scope="col">What is going on</th><th scope="col">Best way to reach us</th></tr></thead><tbody>{rows}</tbody></table></div>
  </div>
</section>

<section class="section ice">
  <div class="wrap">
    {intro('Before you call', ready)}
    {cards(ready['items'], ' tick')}
  </div>
</section>

<section class="section frost">
  <div class="wrap proc">
    <div class="proc-media"><div class="shot">
      {area_photo(p['photo'])}
      <div class="step-card" aria-hidden="true"><small>Step 1 of {len(steps['items'])}: you get</small><strong>{esc(steps['items'][0][2])}</strong><i style="width:20%"></i></div>
    </div></div>
    <div>
      <p class="eyebrow">What to expect</p>
      <h2>{esc(steps['title'])}</h2>
      <div class="qa steps-list">{step_list}</div>
    </div>
  </div>
</section>

<section class="section paper">
  <div class="wrap">
    {intro('Other useful numbers', others)}
    <ul class="proof">{numbers}</ul>
  </div>
</section>

{map_section()}

<section class="section frost" id="faq">
  <div class="wrap faq">
    <div>
      <p class="eyebrow">Good questions</p>
      <h2>{esc(faq['title'])}</h2>
      <p>Looking for something else? See the <a href="/faq/">full FAQ</a>.</p>
      {PHONE}
    </div>
    <div class="qa">{faq_html(faq['items'])}</div>
  </div>
</section>

<section class="section ice">
  <div class="wrap">
    <div class="intro"><p class="eyebrow">What people call about</p><h2>Services you can ask for</h2><p>All part of our <a href="/">water damage restoration in Scottsdale</a>. See <a href="{HUB}">all services</a>.</p></div>
    {related(p['related'].split())}
  </div>
</section>'''
    business = {**PROVIDER, 'email': 'waterdamagerestorationsocttdal@gmail.com', 'contactPoint': {
        '@type': 'ContactPoint', **({'telephone': SCHEMA_PHONE} if NUMBER else {}), 'email': 'waterdamagerestorationsocttdal@gmail.com', 'contactType': 'customer service', 'areaServed': 'Scottsdale, AZ', 'availableLanguage': 'English', 'hoursAvailable': PROVIDER['openingHoursSpecification']}}
    graph = [
        {'@type': 'ContactPage', '@id': f'{SITE}/{slug}/#page', 'name': 'Contact Water Damage Restoration in Scottsdale, AZ', 'description': p['desc'], 'url': f'{SITE}/{slug}/', 'inLanguage': 'en-US', 'mainEntity': {'@id': f'{SITE}/#business'}, 'breadcrumb': {'@id': f'{SITE}/{slug}/#breadcrumb'}},
        business,
        crumbs_schema(slug, [('Home', '/'), ('Contact', f'/{slug}/')]),
        faq_schema(slug, faq['items']),
    ]
    document(slug, p['title'], p['desc'], graph, main)


def photo_alts():
    """Alt text of every in-page service photo, by file name."""
    return {photo: alt for p in PAGES for _, alt, photo in p['imgs'].values()}


def post_photo(p, lazy=True):
    base = f"assets/img/services/{p['photo']}.webp"
    if not (ROOT / base).exists():
        raise SystemExit(f"{p['slug']}: no photo {base}")
    return f'<img src="/{base}" width="720" height="640" alt="{html.escape(PHOTO_ALTS[p["photo"]])}"' + (' loading="lazy">' if lazy else ' fetchpriority="high">')


def day(d):
    return f'<time datetime="{d.isoformat()}">{d:%B} {d.day}, {d.year}</time>'


def words_in(p):
    return len(re.findall(r"[\w’'-]+", plain(' '.join([p['lead'], *p['body']]))))


def article(p):
    """Turns the lines of a post into HTML: ## heading, - bullet, 1. step, | table | row, ? question :: answer."""
    out, block = [], None
    tags = {'ul': '</ul>', 'ol': '</ol>', 'table': '</tbody></table></div>', 'qa': '</div>'}

    def switch(new, start=''):
        nonlocal block
        if block != new:
            if block:
                out.append(tags[block])
            if new:
                out.append(start)
            block = new
    p['faq'] = []
    for line in p['body']:
        if line.startswith('## '):
            switch(None)
            out.append(f'<h2>{esc(line[3:])}</h2>')
        elif line.startswith('- '):
            switch('ul', '<ul>')
            out.append(f'<li>{bold(line[2:])}</li>')
        elif re.match(r'\d+\. ', line):
            switch('ol', '<ol>')
            out.append(f"<li>{bold(line.split('. ', 1)[1])}</li>")
        elif line.startswith('| '):
            cells = [x.strip() for x in line.strip('| ').split(' | ')]
            if block != 'table':
                switch('table', '<div class="table-wrap"><table><thead><tr>' + ''.join(f'<th scope="col">{esc(c)}</th>' for c in cells) + '</tr></thead><tbody>')
            else:
                out.append(f'<tr><th scope="row">{rich(cells[0])}</th>' + ''.join(f'<td>{rich(c)}</td>' for c in cells[1:]) + '</tr>')
        elif line.startswith('? '):
            q, x = line[2:].split(' :: ')
            p['faq'].append((q, x))
            switch('qa', '<div class="qa">')
            out.append(f'<details><summary><h3>{esc(q)}</h3></summary><p>{rich(x)}</p></details>')
        elif line.startswith('source: '):
            switch(None)
            out.append(f'<p class="source">Sources: {rich(line[8:])}</p>')
        else:
            switch(None)
            out.append(f'<p>{bold(line)}</p>')
    switch(None)
    return '\n'.join(out)


def bold(text):
    return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', rich(text))


def post_cards(posts):
    return '<ul class="posts">' + ''.join(f"""<li><article class="post-card"><div class="shot">{post_photo(p)}</div><p class="post-meta">{esc(BLOG_TOPICS[p['topic']])} · {day(p['date'])}</p><h3><a href="/blog/{p['slug']}/">{esc(p['h1'])}</a></h3><p>{esc(p['desc'])}</p></article></li>""" for p in posts) + '</ul>'


def post_page(p):
    slug = f"blog/{p['slug']}"
    body = article(p)
    newest = [x for x in reversed(LIVE_POSTS) if x is not p]
    more = ([x for x in newest if x['topic'] == p['topic']] + [x for x in newest if x['topic'] != p['topic']])[:3]
    more_html = f"""<section class="section ice">
  <div class="wrap">
    <div class="intro"><p class="eyebrow">Keep reading</p><h2>More from the blog</h2></div>
    {post_cards(more)}
  </div>
</section>

""" if more else ''
    minutes = max(2, round(words_in(p) / 220))
    main = f"""<section class="navy post-hero">
  <div class="wrap">
    <div>
      <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/blog/">Blog</a></li><li aria-current="page">{esc(BLOG_TOPICS[p['topic']])}</li></ol></nav>
      <h1>{esc(p['h1'])}</h1>
      <p class="post-meta">{day(p['date'])} · {minutes} min read</p>
    </div>
    <div class="shot">{post_photo(p, lazy=False)}</div>
  </div>
</section>

<section class="section paper">
  <div class="wrap post">
    <article class="prose">
      <p class="first">{rich(p['lead'])}</p>
{body}
    </article>
    <aside class="post-side">
      <p class="eyebrow">Need help now?</p>
      <p>{esc(BRAND)} is open 24 hours, 7 days a week. The inspection is free.</p>
      {PHONE}
      <ul>{''.join(f'<li><a href="{url(k)}">{esc((BY_KEY.get(k) or AREA_BY_KEY[k])["name"])}</a></li>' for k in p['rel'].split())}<li><a href="/{PRICING['slug']}/">Typical costs</a></li></ul>
    </aside>
  </div>
</section>

{more_html}{form(None, 'Water damage at your place?')}"""
    image_url = f"{SITE}/assets/img/services/{p['photo']}.webp"
    updated = p.get('updated', p['date'].isoformat())
    graph = [
        {'@type': 'BlogPosting', '@id': f'{SITE}/{slug}/#post', 'headline': p['h1'], 'description': p['desc'], 'url': f'{SITE}/{slug}/', 'mainEntityOfPage': f'{SITE}/{slug}/', 'image': image_url,
         'datePublished': p['date'].isoformat(), 'dateModified': updated, 'inLanguage': 'en-US', 'articleSection': BLOG_TOPICS[p['topic']],
         'author': {'@id': f'{SITE}/#business'}, 'publisher': PROVIDER, 'isPartOf': {'@id': f'{SITE}/blog/#blog'}},
        crumbs_schema(slug, [('Home', '/'), ('Blog', '/blog/'), (p['h1'], f'/{slug}/')]),
    ] + ([faq_schema(slug, p['faq'])] if p['faq'] else [])
    document(slug, p['title'], p['desc'], graph, main, 'article', f"assets/img/services/{p['photo']}.webp")


def blog_index():
    newest = list(reversed(LIVE_POSTS))
    topics = ''
    if len(newest) > 9:
        topics = '<section class="section frost"><div class="wrap"><div class="intro"><p class="eyebrow">Every post</p><h2>Browse by topic</h2></div><div class="topic-lists">' + ''.join(
            f'<div><h3>{esc(name)}</h3><ul>' + ''.join(f"<li><a href=\"/blog/{p['slug']}/\">{esc(p['h1'])}</a></li>" for p in newest if p['topic'] == k) + '</ul></div>'
            for k, name in BLOG_TOPICS.items() if any(p['topic'] == k for p in newest)) + '</div></div></section>\n\n'
    main = f"""{hero(hero_image(BY_KEY['drying']), '<li><a href="/">Home</a></li><li aria-current="page">Blog</li>', 'Local answers, one question at a time', 'Water Damage Blog for Scottsdale Homes', 'Water damage questions in Scottsdale have local answers: the hard water, the flat roofs, the washes and the homes that sit empty all summer. Each post takes one question and answers it in plain words.')}

<section class="section paper">
  <div class="wrap">
    <div class="intro"><p class="eyebrow">Latest</p><h2>New posts</h2></div>
    {post_cards(newest[:9])}
  </div>
</section>

{topics}{form(None, 'Have a question we have not answered?')}"""
    graph = [
        {'@type': 'Blog', '@id': f'{SITE}/blog/#blog', 'name': 'Water Damage Blog for Scottsdale Homes', 'url': f'{SITE}/blog/', 'inLanguage': 'en-US', 'publisher': {'@id': f'{SITE}/#business'},
         'blogPost': [{'@type': 'BlogPosting', '@id': f"{SITE}/blog/{p['slug']}/#post", 'headline': p['h1'], 'url': f"{SITE}/blog/{p['slug']}/", 'datePublished': p['date'].isoformat()} for p in newest]},
        crumbs_schema('blog', [('Home', '/'), ('Blog', '/blog/')]),
    ]
    document('blog', 'Water Damage Blog Scottsdale, AZ | Leaks, Mold, Insurance', 'Water damage tips for Scottsdale homes: slab leaks, hard water, roof leaks, mold, insurance claims, HOAs and rentals, answered in plain words.', graph, main)


def sitemap(urls):
    """Keeps the date of every page that did not change, so the daily blog run does not mark the whole site as new."""
    path = ROOT / 'sitemap.xml'
    old = dict(re.findall(r'<loc>(.*?)</loc><lastmod>(.*?)</lastmod>', path.read_text())) if path.exists() else {}
    dates = {f"/blog/{p['slug']}/": p.get('updated', p['date'].isoformat()) for p in LIVE_POSTS}
    rows = ''
    for u in urls:
        date = dates.get(u) or (TODAY.isoformat() if u in CHANGED else old.get(SITE + u, TODAY.isoformat()))
        rows += f'<url><loc>{SITE}{u}</loc><lastmod>{date}</lastmod></url>\n'
    path.write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + rows + '</urlset>\n')


PHOTO_ALTS = photo_alts()

if __name__ == '__main__':
    live = [p for p in PAGES if p['key'] in LIVE]
    for page in live:
        service_page(page)
    if HUB == '/services/':
        hub()
    for page in AREAS:
        area_page(page)
    area_hub()
    pricing_page()
    faq_page()
    contact_page()
    for post in LIVE_POSTS:
        post_page(post)
    if LIVE_POSTS:
        blog_index()
    urls = ['/'] + (['/services/'] if HUB == '/services/' else []) + [f"/{p['slug']}/" for p in live] + [f"/{PRICING['slug']}/", f"/{FAQ['slug']}/", f"/{CONTACT['slug']}/", '/areas-we-serve/'] + [f"/{p['slug']}/" for p in AREAS] + (['/blog/'] if LIVE_POSTS else []) + [f"/blog/{p['slug']}/" for p in LIVE_POSTS]
    sitemap(urls)
    (ROOT / 'robots.txt').write_text('# Search engines and AI assistants are welcome on every page.\nUser-agent: *\n' + ''.join(f'User-agent: {bot}\n' for bot in AI_BOTS) + f'Allow: /\n\nSitemap: {SITE}/sitemap.xml\n')
    (ROOT / 'llms.txt').write_text(llms_txt())
    for path, text in agent_files().items():
        (ROOT / path).parent.mkdir(parents=True, exist_ok=True)
        (ROOT / path).write_text(text)
    print(f'{len(live)} of {len(PAGES)} service pages and {len(AREAS)} area pages built, {len(LIVE_POSTS)} of {len(POSTS)} blog posts out on {TODAY}')
