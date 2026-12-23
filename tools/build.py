#!/usr/bin/env python3
"""Builds every page except the homepage, plus sitemap.xml.  Run:  python3 tools/build.py
Page wording lives in tools/pages.py, with the longer sections in tools/details.py and the experience and closing offers in tools/selling.py. The homepage is index.html, edited by hand."""
import datetime, html, json, pathlib, re
from pages import PAGES, REVIEWS, sec
from details import MORE, MORE_FAQ, NUMBERS, AI_TABLE, RELATED
from selling import EDGE, AFTER, CLOSE

# The homepage’s animated circuit lines, for the top and closing section of every page.
TRACES_TOP = '''<svg class="traces tl" viewBox="0 0 300 130" aria-hidden="true"><path d="M0 34 H120 L156 70 H250"/><circle cx="250" cy="70" r="5"/><path d="M52 0 V22 L92 62"/><circle cx="92" cy="62" r="5"/></svg><svg class="traces tr" viewBox="0 0 300 130" aria-hidden="true"><path d="M300 34 H190 L150 74 H54"/><circle cx="54" cy="74" r="5"/></svg><svg class="traces bl" viewBox="0 0 300 130" aria-hidden="true"><path d="M0 96 H96 L132 60 H226"/><circle cx="226" cy="60" r="5"/></svg><svg class="traces br" viewBox="0 0 300 130" aria-hidden="true"><path d="M300 92 H200 L162 54 H78"/><circle cx="78" cy="54" r="5"/><path d="M252 130 V112 L216 76"/><circle cx="216" cy="76" r="5"/></svg>'''
TRACES_END = '''<svg class="traces bl" viewBox="0 0 300 130" aria-hidden="true"><path d="M0 96 H96 L132 60 H226"/><circle cx="226" cy="60" r="5"/></svg><svg class="traces br" viewBox="0 0 300 130" aria-hidden="true"><path d="M300 92 H200 L162 54 H78"/><circle cx="78" cy="54" r="5"/><path d="M252 130 V112 L216 76"/><circle cx="216" cy="76" r="5"/></svg>'''

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = 'https://moblicode.com'
home = (ROOT / 'index.html').read_text()
# The menu and footer are the homepage's own, so there is one copy to edit.
header = re.search(r'<header class="nav">.*?</header>', home, re.S)[0]
footer = re.search(r'<footer>.*?</footer>', home, re.S)[0]
def absolute(s):
    s = s.replace('"assets/', '"/assets/').replace('href="#top"', 'href="/"')
    return re.sub(r'href="#', 'href="/#', s)
header, footer = absolute(header), absolute(footer)
esc = lambda s: html.escape(s, quote=True)
plain = lambda s: html.unescape(re.sub(r'<[^>]+>', '', s))
ld = lambda d: '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False).replace('<', '\\u003c') + '</script>'

def faq_html(faqs):
    return ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faqs)

def page(p):
    slug = p['slug']; url = f'{SITE}/{slug}/'
    crumbs = [('Home', '/')] + p.get('parents', []) + [(p['crumb'], f'/{slug}/')]
    data = [{'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + u} for i, (n, u) in enumerate(crumbs)]}]
    if p.get('service'):
        data.append({'@context': 'https://schema.org', '@type': 'Service', 'name': p['service'], 'description': p['desc'], 'url': url,
                     'serviceType': p['service'], 'provider': {'@type': 'ProfessionalService', '@id': SITE + '/#business', 'name': 'Moblicode', 'url': SITE + '/', 'telephone': '+1-747-755-1281'}, 'areaServed': [{'@type': 'City', 'name': 'Los Angeles'}, {'@type': 'Country', 'name': 'United States'}]})
    faqs = p.get('faqs', []) + MORE_FAQ.get(slug, [])
    if faqs:
        data.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': plain(q), 'acceptedAnswer': {'@type': 'Answer', 'text': plain(a)}} for q, a in faqs]})
    trail = ' <span aria-hidden="true">/</span> '.join(
        f'<a href="{u}">{n}</a>' if i < len(crumbs) - 1 else f'<span aria-current="page">{n}</span>' for i, (n, u) in enumerate(crumbs))
    parts = p['body'].split('</section>')
    n = AFTER.get(slug, 1)
    p['body'] = '</section>'.join(parts[:n]) + '</section>' + ''.join(sec(t, b) for t, b in EDGE.get(slug, [])) + '</section>'.join(parts[n:])
    body = (p['body'] + ''.join(sec(t, b) for t, b in MORE.get(slug, []))).replace('{{REVIEWS}}', REVIEWS).replace('{{NUMBERS}}', NUMBERS).replace('{{AI_TABLE}}', AI_TABLE)
    # Give every heading an address, and list them at the top of the page.
    toc = []
    def anchor(m):
        a = re.sub(r'[^a-z0-9]+', '-', plain(m[1]).lower().replace('’', '')).strip('-'); toc.append((a, m[1])); return f'<h2 id="{a}">{m[1]}</h2>'
    body = re.sub(r'<h2>(.*?)</h2>', anchor, body)
    if faqs: toc.append(('questions', p.get('faq_title', 'Common questions')))
    toc = '<nav class="toc" aria-label="On this page"><b>On this page</b><ul>' + ''.join(f'<li><a href="#{a}">{t}</a></li>' for a, t in toc) + '</ul></nav>'
    faq = f'<section class="pg-sec tinted"><div class="wrap narrow"><h2 id="questions">{p.get("faq_title", "Common questions")}</h2><div class="faq">{faq_html(faqs)}</div></div></section>' if faqs else ''
    related = ''.join(f'<li><a href="{u}">{n}</a></li>' for n, u in RELATED.get(slug, p.get('related', [])))
    related = f'<section class="pg-sec"><div class="wrap narrow"><h2>Keep reading</h2><ul class="related">{related}</ul></div></section>' if related else ''
    out = f'''<!doctype html>
<html lang="en">
<head>
<!-- Built by tools/build.py from tools/pages.py. Edit those, not this file. -->
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(p['title'])}</title>
<meta name="description" content="{esc(p['desc'])}">
<link rel="canonical" href="{url}">
<link rel="icon" href="/assets/logo.webp?v=6">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Moblicode">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(p['title'])}">
<meta property="og:description" content="{esc(p['desc'])}">
<meta property="og:image" content="https://moblicode.com/assets/share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Moblicode, app developer in Los Angeles">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Sora:wght@500;600;700;800&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="/assets/site.css?v=14">
{chr(10).join(ld(d) for d in data)}
<script async src="https://www.googletagmanager.com/gtag/js?id=G-CW7S22WVKR"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-CW7S22WVKR');
  document.addEventListener('click', function (e) {{
    if (e.target.closest && e.target.closest('a[href^="tel:"]')) gtag('event', 'generate_lead', {{ method: 'phone_tap' }});
  }});
</script>
</head>
<body>
{header}
<main id="top">
<section class="pg-hero">{TRACES_TOP}<div class="wrap narrow">
<nav class="crumbs" aria-label="Breadcrumb">{trail}</nav>
<h1>{p['h1']}</h1>
<p class="lede">{p['lede']}</p>
<div class="pg-cta"><a class="btn" href="/#contact">{p.get('cta', 'Get a free quote')}</a><a class="btn line" href="tel:+17477551281">Call 747 755 1281</a></div>
{toc}</div></section>
{body}
{faq}
{related}
<section class="pg-end">{TRACES_END}<div class="wrap narrow"><h2>{CLOSE[slug][0]}</h2><p class="lede">{CLOSE[slug][1]}</p><div class="pg-cta"><a class="btn" href="/#contact">{CLOSE[slug][2]}</a><a class="btn line" href="tel:+17477551281">Call 747 755 1281</a></div></div></section>
</main>
{footer}
<script src="/assets/traces.js?v=1" defer></script>
<script src="/assets/reveal.js?v=1" defer></script>
<script src="/assets/hover.js?v=1" defer></script>
</body>
</html>
'''
    d = ROOT / slug; d.mkdir(parents=True, exist_ok=True); (d / 'index.html').write_text(out)

for p in PAGES: page(p)
today = datetime.date.today().isoformat()
urls = [f'{SITE}/'] + [f'{SITE}/{p["slug"]}/' for p in PAGES]
(ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n' for u in urls) + '</urlset>\n')
print(len(PAGES), 'pages')
