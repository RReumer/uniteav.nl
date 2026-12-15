#!/usr/bin/env python3
"""Blog voor uniteav.nl: overzicht + artikelen, zelfde stijl en CSP als de rest van de site."""
import json, html, os
from pathlib import Path
import gen
from gen import ic, BASE, P

SITE = Path(os.environ.get('UAV_SITE', '/home/claude/site'))
BIZ = {'@id': 'https://uniteav.nl/#bedrijf'}
ART_DIR = Path(__file__).resolve().parent / 'blog'   # één JSON per artikel
MAANDEN = ['januari','februari','maart','april','mei','juni','juli','augustus','september','oktober','november','december']

def esc(s): return html.escape(s, quote=True)
def wh(foto):
    """width/height-attributen van een foto (tegen verspringen tijdens laden)."""
    try:
        from PIL import Image
        with Image.open(SITE / 'fotos' / foto) as im: w, h = im.size
        return f' width="{w}" height="{h}"'
    except Exception:
        return ''
def nl_datum(d):
    y, m, dd = d.split('-'); return f'{int(dd)} {MAANDEN[int(m)-1]} {y}'

def inline(s):
    """Tekst met [label](/pad) links; alles verder ge-escaped."""
    import re
    out, pos = [], 0
    for m in re.finditer(r'\[([^\]]+)\]\((/[^)\s]*)\)', s):
        out.append(esc(s[pos:m.start()])); out.append(f'<a href="{esc(m.group(2))}">{esc(m.group(1))}</a>'); pos = m.end()
    out.append(esc(s[pos:])); return ''.join(out)

def body_html(blocks):
    h = []
    for b in blocks:
        t = b['t']
        if t == 'p': h.append(f'<p>{inline(b["x"])}</p>')
        elif t == 'h2': h.append(f'<h2 id="{b.get("id","")}">{esc(b["x"])}</h2>' if b.get('id') else f'<h2>{esc(b["x"])}</h2>')
        elif t == 'h3': h.append(f'<h3>{esc(b["x"])}</h3>')
        elif t == 'ul': h.append('<ul>' + ''.join(f'<li>{inline(i)}</li>' for i in b['items']) + '</ul>')
        elif t == 'check': h.append('<ul class="checks">' + ''.join(f'<li>{ic("check")}<span>{inline(i)}</span></li>' for i in b['items']) + '</ul>')
        elif t == 'tip': h.append(f'<aside class="tipbox"><strong>{esc(b.get("kop","Tip"))}</strong><p>{inline(b["x"])}</p></aside>')
        elif t == 'table':
            th = ''.join(f'<th>{esc(c)}</th>' for c in b['kop'])
            rows = ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in b['rijen'])
            h.append(f'<div class="tablewrap"><table><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table></div>' + (f'<p class="small">{esc(b["noot"])}</p>' if b.get('noot') else ''))
    return '\n'.join(h)

def card(a):
    return f'''<a class="bcard" href="/blog/{a['slug']}/"><div class="bimg"><img src="/fotos/{a['foto']}"{wh(a['foto'])} alt="{esc(a['foto_alt'])}" loading="lazy"><span class="bcat">{esc(a['categorie'])}</span></div><div class="bbody"><small>{nl_datum(a['datum'])} · {a['leestijd']} min lezen</small><strong>{esc(a['h1'])}</strong><p>{esc(a['intro'])}</p><span class="pill">Lees verder <i>{ic('arrow')}</i></span></div></a>'''

def article(a, alle):
    url = f"{BASE}/blog/{a['slug']}/"
    img = f"{BASE}/fotos/{a['foto']}"
    ld = [{'@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': a['h1'], 'description': a['desc'], 'image': img, 'url': url,
           'datePublished': a['datum'], 'dateModified': a.get('gewijzigd', a['datum']), 'inLanguage': 'nl-NL',
           'author': {'@type': 'Person', 'name': 'Remco Reumer', 'worksFor': BIZ}, 'publisher': BIZ, 'mainEntityOfPage': url},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': BASE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Blog', 'item': BASE + '/blog/'},
            {'@type': 'ListItem', 'position': 3, 'name': a['h1'], 'item': url}]}]
    if a.get('faq'):
        ld.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': x}} for q, x in a['faq']]})
    o = [gen.head(a['title'], a['desc'], url, a['h1'] + ' | UNITE AV', img, ogtype='article', ld=ld)]
    o.append('<body class="d-page">\n' + gen.NAV.replace('{cur}', ''))
    o.append('<main id="inhoud">\n<div class="wrap">')
    o.append(f'<nav class="crumbs" aria-label="Kruimelpad"><ol><li><a href="/">Home</a></li><li><a href="/blog/">Blog</a></li><li aria-current="page">{esc(a["kort"])}</li></ol></nav>')
    o.append(f'''<article class="post">
<header class="post-head">
  <span class="chip cat">{esc(a['categorie'])}</span>
  <h1>{esc(a['h1'])}</h1>
  <p class="desc">{esc(a['intro'])}</p>
  <p class="meta">Door Remco · UNITE AV · <time datetime="{a['datum']}">{nl_datum(a['datum'])}</time> · {a['leestijd']} min lezen</p>
</header>
<figure class="post-photo"><img src="/fotos/{a['foto']}"{wh(a['foto'])} alt="{esc(a['foto_alt'])}" fetchpriority="high"></figure>
<div class="prose">
{body_html(a['body'])}
</div>''')
    if a.get('faq'):
        faq = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(x)}</p></details>' for q, x in a['faq'])
        o.append(f'<section class="post-faq"><h2>Veelgestelde vragen</h2><div class="d-faq">{faq}</div></section>')
    o.append('</article>')
    if a.get('rel'):
        cards = ''.join(f'''<a class="card" href="/verhuur/{P[r]['slug']}/"><div class="v"><img src="/verhuur/img/{P[r]['slug']}-600.jpg" width="600" height="600" alt="{esc(P[r]['h1'])}" loading="lazy"></div><div class="b"><small>{esc(P[r]['kind'])}</small><strong>{esc(P[r]['h1'])}</strong></div></a>''' for r in a['rel'])
        o.append(f'<section class="sec"><div class="sec-head"><h2>Genoemd in dit artikel</h2><a class="more-link" href="/verhuur/">Bekijk alle verhuur {ic("arrow")}</a></div><div class="rel">{cards}</div></section>')
    andere = [x for x in alle if x['slug'] != a['slug']][:3]
    if andere:
        o.append('<section class="sec"><h2>Meer tips</h2><div class="bgrid">' + ''.join(card(x) for x in andere) + '</div></section>')
    o.append(f'''<section class="post-cta"><div><h2>{esc(a.get('cta_kop','Hulp nodig bij jouw feest?'))}</h2><p>Vertel wat je van plan bent, dan krijg je een advies en een duidelijke offerte vooraf.</p></div><div class="cta"><a class="btn" href="/#contact">Offerte aanvragen</a><a class="btn ghost" href="tel:+31624418139">{ic('phone')}06 2441 8139</a></div></section>''')
    o.append('</div>\n</main>')
    o.append(gen.FOOT)
    o.append('<script src="/verhuur/assets/verhuur.js" defer></script>\n</body>\n</html>\n')
    d = SITE / 'blog' / a['slug']; d.mkdir(parents=True, exist_ok=True)
    (d / 'index.html').write_text('\n'.join(o), encoding='utf-8')
    return url

def overview(alle):
    url = f'{BASE}/blog/'
    ld = [{'@context': 'https://schema.org', '@type': 'Blog', 'name': 'Tips over licht, geluid en DJ | UNITE AV', 'url': url, 'publisher': BIZ, 'inLanguage': 'nl-NL',
           'blogPost': [{'@type': 'BlogPosting', 'headline': a['h1'], 'url': f"{BASE}/blog/{a['slug']}/", 'datePublished': a['datum']} for a in alle]},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': BASE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Blog', 'item': url}]}]
    desc = 'Praktische tips over licht, geluid en DJ voor je feest, bruiloft of bedrijfsevent. Van hoeveel speakers je nodig hebt tot licht en geluid buiten. Door UNITE AV uit Kampen.'
    o = [gen.head('Tips over licht, geluid en DJ voor je feest | UNITE AV', desc, url, 'Tips over licht, geluid en DJ | UNITE AV', BASE + '/fotos/klus-1.jpg', ogtype='website', ld=ld)]
    o.append('<body class="d-page">\n' + gen.NAV.replace('{cur}', ''))
    o.append('<main id="inhoud">\n<div class="wrap">')
    o.append('<nav class="crumbs" aria-label="Kruimelpad"><ol><li><a href="/">Home</a></li><li aria-current="page">Blog</li></ol></nav>')
    o.append('<section class="bhero"><figure><img src="/fotos/case-2.jpg"' + wh('case-2.jpg') + ' alt="Gekleurd licht op een volle dansvloer" fetchpriority="high"></figure><div class="bhero-txt"><span class="chip cat">Blog</span><h1>Tips uit de praktijk</h1><p class="desc">Over licht, geluid en DJ voor je feest, bruiloft of bedrijfsevent. In gewone taal: wat heb je nodig, waar let je op en hoe voorkom je gedoe op de dag zelf.</p><div class="cta"><a class="btn" href="/#contact">Offerte aanvragen</a><a class="btn ghost" href="/verhuur/">Bekijk verhuur</a></div></div></section>')
    o.append('<div class="bgrid">' + ''.join(card(a) for a in alle) + '</div>')
    o.append('</div>\n</main>')
    o.append(gen.FOOT)
    o.append('<script src="/verhuur/assets/verhuur.js" defer></script>\n</body>\n</html>\n')
    d = SITE / 'blog'; d.mkdir(parents=True, exist_ok=True)
    (d / 'index.html').write_text('\n'.join(o), encoding='utf-8')
    return url

def load_all():
    alle = [json.loads(p.read_text(encoding='utf-8')) for p in sorted(ART_DIR.glob('*.json'))]
    alle = [a for a in alle if a.get('status', 'live') == 'live']
    return sorted(alle, key=lambda a: a['datum'], reverse=True)

def sitemap_add(urls, datum):
    sm = SITE / 'sitemap.xml'; t = sm.read_text()
    for u in urls:
        if u not in t:
            t = t.replace('</urlset>', f'  <url>\n    <loc>{u}</loc>\n    <lastmod>{datum}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>\n</urlset>')
    sm.write_text(t)

if __name__ == '__main__':
    alle = load_all()
    urls = [overview(alle)] + [article(a, alle) for a in alle]
    sitemap_add(urls, max(a['datum'] for a in alle))
    print('\n'.join(urls))
