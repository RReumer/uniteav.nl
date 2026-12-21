#!/usr/bin/env python3
"""Projectpagina's (eigen klussen) voor uniteav.nl, in de stijl van de dienstpagina's."""
import html
from pathlib import Path
import gen, dienst
from gen import ic, BASE, P, FOOT

SITE = Path('/home/claude/site')
BIZ = {'@id': 'https://uniteav.nl/#bedrijf'}
def esc(s): return html.escape(s, quote=True)

PR = [
 dict(slug='hanze1898-kampen', datum='2026-12-10', plaats='Kampen', klant='Hanze1898',
  kort='Hanze1898, Kampen',
  title='Kerstverlichting voor tent en gevel bij Hanze1898 in Kampen | UNITE AV',
  desc='Project in Kampen: voor het kerstevenement van Hanze1898 lichtten we de tent op het terras en de gevel aan in kerstkleuren, met 16 accu spots. Bekijk de foto\'s.',
  kicker='Project · Kampen', h1='Tent en gevel in kerstsfeer bij Hanze1898 in Kampen',
  lead='Voor het kerstevenement van Hanze1898 hebben we de tent op het terras en de gevel van het pand aangelicht. Rood en groen in de tent, passend bij de kerst, en paars en rood op de gevel. Alles met 16 accu spots, dus zonder stroomkabels over het terras.',
  hero='hanze-gevel.jpg', hero_alt='Gevel van Hanze1898 in Kampen aangelicht in paars en rood voor het kerstevenement, met een rode loper naar de ingang',
  feats=[('led', 'Gevel in kleur', 'De spots staan onder tegen het pand en lichten de gevel op tot in de nok. Zo valt het pand van ver al op.'),
         ('kleur', 'Tent in kerstkleuren', 'Bij elke tentpaal staat een spot die het tentdoek van onderaf in rood en groen aanlicht. Samen met de lichtsnoeren geeft dat meteen een warme kerstsfeer.'),
         ('accu', 'Op accu, zonder kabels', 'Alle 16 spots werken op accu. Geen stroomkabels over het terras, en snel opgebouwd en weer afgebouwd.')],
  gallery=[('hanze-tent-breed.jpg', 'De tent op het terras in kerstkleuren'), ('hanze-tent.jpg', 'Tentdoek van onderaf aangelicht'), ('hanze-spot.jpg', 'Accu spots tussen de beplanting bij de ingang')],
  rel=['par'],
  review=None),
 dict(slug='kerst-in-oud-kampen-abdij', datum='2026-12-20', plaats='Kampen', klant='Abdij 1472',
  kort='Kerst in Oud Kampen, Kampen',
  title='Kerst in Oud Kampen: licht, geluid en DJ bij Abdij 1472 in Kampen | UNITE AV',
  desc='Project in Kampen: twee dagen Kerst in Oud Kampen voor Abdij 1472. DJ-booth, geluid en 8 pixel tubes onder de tent, en 16 accu pars op het pand, de bomen en het plein. Bekijk de foto\'s.',
  kicker='Project · Kampen', h1='Kerst in Oud Kampen: licht, geluid en DJ bij Abdij 1472',
  lead='Twee dagen Kerst in Oud Kampen. Voor Abdij 1472 in Kampen bouwden we een complete DJ-plek onder de tent, met geluid, een DJ-set en 8 pixel tubes. Daaromheen lichtten we met 16 accu pars het pand, de bomen en het plein aan in rood en groen.',
  hero='oudkampen-booth.jpg', hero_alt='DJ-booth onder een zwarte tent bij Abdij 1472 in Kampen, met pixel tubes, oude ski\'s en accu pars in rood en groen',
  feats=[('booth', 'DJ-plek onder de tent', 'Een complete DJ-set met booth onder de tent, aangekleed met oude ski\'s in winterstijl. Met pixel tubes rondom de booth en aan de tent.'),
         ('led', 'Pand, bomen en plein aangelicht', '16 accu pars in rood en groen tegen de gevel van de Abdij, bij de kerstboom en onder de bomen op het plein. Zo kreeg de hele plek kerstsfeer.'),
         ('speaker', 'Geluid bij de tent', 'Een HK Audio-speakerset onder de tent, voor muziek bij de tent en op het plein.'),
         ('accu', 'Op accu, zonder kabels over straat', 'Alle 16 pars en 8 pixel tubes werken op accu. Geen stroomkabels over de stoep, en snel neergezet en weer opgeruimd.')],
  gallery=[('oudkampen-tent-blauw.jpg', 'DJ-plek onder de tent, met pixel tubes in blauw'), ('oudkampen-gevel.jpg', 'Gevel van de Abdij aangelicht in groen en rood'),
           ('oudkampen-plein.jpg', 'Bomen op het plein aangelicht met accu pars'), ('oudkampen-tent-roze.jpg', 'Dezelfde opstelling in roze en groen'),
           ('oudkampen-boom.jpg', 'Kerstboom met accu pars en pixel tubes'), ('oudkampen-tent-dag.jpg', 'De DJ-plek overdag')],
  gal_kop='Overdag en \'s avonds',
  rel=['par', 'tube', 'lucasnano', 'booth'], offer='Ook je pand of evenement laten aanlichten?',
  review=None),
 dict(slug='bruiloft-de-mallemok-sloten', datum='2026-12-20', plaats='Sloten', klant='De Mallemok',
  kort='De Mallemok, Sloten',
  title='Drive-in show op een bruiloft in De Mallemok, Sloten | UNITE AV',
  desc='Project in Sloten: drive-in show met DJ, licht en geluid voor een bruiloft in De Mallemok, met 8 pixel tubes en 8 accu pars. Bekijk de foto\'s.',
  kicker='Project · Sloten', h1='Bruiloft in De Mallemok in Sloten',
  lead='Voor een bruiloft in De Mallemok in Sloten verzorgden we de drive-in show: DJ, licht en geluid in één pakket. De booth stond onder de vide, met 8 pixel tubes langs de trappen en 8 accu pars die de zaal in paars en blauw zetten.',
  hero='mallemok-zaal.jpg', hero_alt='Witte DJ-booth met pixel tubes onder de vide van De Mallemok in Sloten, in paars en blauw licht',
  feats=[('booth', 'Drive-in show onder de vide', 'De witte DJ-booth met pixel tubes stond centraal onder de vide, met de speakers ernaast. Compact, zodat de zaal mooi bleef.'),
         ('led', 'Pixel tubes langs de trappen', 'Op beide trappen stonden pixel tubes op statief. Zo deden de trappen mee en kreeg de zaal van boven tot onder kleur.'),
         ('kleur', 'Licht voor de dansvloer', '8 accu pars zetten de zaal in paars en blauw, en een moving head op de balustrade voor beweging op de dansvloer.')],
  gallery=[('mallemok-trap.jpg', 'Pixel tubes op de trap, in paars'), ('mallemok-trap-kleur.jpg', 'Dezelfde trap, met de tubes in wisselende kleuren')],
  rel=['cdj2000nxs', 'djm750mk2', 'booth', 'tube'], offer='Ook een drive-in show op je bruiloft?',
  review=None),
]

PR = PR[1:] + PR[:1]  # nieuwste eerst op het overzicht

def page(d):
    url = f"{BASE}/projecten/{d['slug']}/"
    img = f"/fotos/{d['hero']}"
    ld = [{'@context': 'https://schema.org', '@type': 'CreativeWork', 'name': d['h1'], 'url': url, 'description': d['desc'],
           'image': [BASE + img] + [f"{BASE}/fotos/{f}" for f, _ in d['gallery']], 'dateCreated': d['datum'],
           'creator': BIZ, 'locationCreated': {'@type': 'Place', 'name': d['kort']}},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': BASE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Projecten', 'item': BASE + '/projecten/'},
            {'@type': 'ListItem', 'position': 3, 'name': d['kort'], 'item': url}]}]
    out = [gen.head(d['title'], d['desc'], url, d['title'].split(' | ')[0] + ' | UNITE AV', BASE + img, ogtype='article', ld=ld)]
    out.append('<body class="d-page">\n' + gen.NAV.replace('{cur}', ''))
    out.append('<main id="inhoud">\n<div class="wrap">')
    out.append(f'<nav class="crumbs" aria-label="Kruimelpad"><ol><li><a href="/">Home</a></li><li><a href="/projecten/">Projecten</a></li><li aria-current="page">{esc(d["kort"])}</li></ol></nav>')
    out.append(f'''<section class="d-hero">
  <div class="d-txt">
    <span class="chip cat">{esc(d['kicker'])}</span>
    <h1>{esc(d['h1'])}</h1>
    <p class="desc">{esc(d['lead'])}</p>
    <div class="cta"><a class="btn" href="#offerte">Ook zoiets? Vraag een offerte aan</a><a class="btn ghost" href="tel:+31624418139">{ic('phone')}06 2441 8139</a></div>
  </div>
  <figure class="d-photo"><img src="{img}" alt="{esc(d['hero_alt'])}" fetchpriority="high"></figure>
</section>''')
    feats = ''.join(f'<div class="feat">{ic(i)}<h3>{esc(t)}</h3><p>{esc(x)}</p></div>' for i, t, x in d['feats'])
    out.append(f'<section class="sec"><h2>Wat we gedaan hebben</h2><div class="feats{' f3' if len(d['feats']) == 3 else ''}">{feats}</div></section>')
    gal = ''.join(f'<figure><img src="/fotos/{f}" alt="{esc(c)}" loading="lazy"><figcaption>{esc(c)}</figcaption></figure>' for f, c in d['gallery'])
    out.append(f'<section class="sec"><h2>{esc(d.get('gal_kop', "Foto's van de avond"))}</h2><div class="gal">{gal}</div></section>')
    if d.get('review'):
        out.append(f'<section class="sec"><blockquote class="p-review"><p>{esc(d["review"][0])}</p><cite>{esc(d["review"][1])}</cite></blockquote></section>')
    cards = ''.join(f'''<a class="card" href="/verhuur/{P[r]['slug']}/"><div class="v"><img src="/verhuur/img/{P[r]['slug']}-600.jpg" width="600" height="600" alt="{esc(P[r]['h1'])}" loading="lazy"></div><div class="b"><small>{esc(P[r]['kind'])}</small><strong>{esc(P[r]['h1'])}</strong></div></a>''' for r in d['rel'])
    out.append(f'<section class="sec"><div class="sec-head"><h2>Gebruikt bij dit project</h2><a class="more-link" href="/verhuur/">Bekijk alle verhuur {ic("arrow")}</a></div><div class="rel">{cards}</div></section>')
    offer = gen.offer_html('Licht voor je event', '', 'Project', 'x')
    import re
    offer = re.sub(r'<div class="pick">.*?</div></div>', '', offer, flags=re.S)
    offer = offer.replace('{QTY}', '<input id="f-aantal" name="aantal" maxlength="60" placeholder="Bijv. 120 gasten">').replace('<label for="f-aantal">Aantal</label>', '<label for="f-aantal">Aantal gasten</label>')
    offer = offer.replace('data-art=""', 'data-art="aanvraag via uniteav.nl"').replace('Huren voor je evenement?', d.get('offer', 'Ook je tent of pand laten aanlichten?'))
    offer = offer.replace('Laat weten wanneer en waar, dan krijg je een offerte op maat. Los of als complete set, met of zonder techniek.', 'Laat weten wanneer en waar, dan krijg je een offerte op maat. Je hoort snel van ons.')
    out.append(offer)
    out.append('</div>\n</main>')
    out.append('<div class="mbar"><a class="btn" href="#offerte">Offerte aanvragen</a><a class="btn ghost" href="tel:+31624418139" aria-label="Bellen">' + ic('phone') + '</a></div>')
    out.append(FOOT)
    out.append('<script src="/verhuur/assets/verhuur.js" defer></script>\n</body>\n</html>\n')
    dest = SITE / 'projecten' / d['slug']; dest.mkdir(parents=True, exist_ok=True)
    (dest / 'index.html').write_text('\n'.join(out), encoding='utf-8')
    return url

def overview():
    url = f"{BASE}/projecten/"
    desc = 'Projecten van UNITE AV: licht en geluid bij feesten, bedrijven en locaties in Kampen en omgeving. Foto\'s en wat we gedaan hebben.'
    ld = [{'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': BASE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Projecten', 'item': url}]}]
    out = [gen.head('Projecten: licht en geluid in de praktijk | UNITE AV', desc, url, 'Projecten | UNITE AV', f"{BASE}/fotos/{PR[0]['hero']}", ogtype='website', ld=ld)]
    out.append('<body class="d-page">\n' + gen.NAV.replace('{cur}', ''))
    out.append('<main id="inhoud">\n<div class="wrap">')
    out.append('<nav class="crumbs" aria-label="Kruimelpad"><ol><li><a href="/">Home</a></li><li aria-current="page">Projecten</li></ol></nav>')
    out.append('<section class="sec p-head"><span class="chip cat">Projecten</span><h1>Licht en geluid in de praktijk</h1><p class="desc">Een greep uit recente klussen. Zo ziet het eruit als wij het licht en geluid verzorgen.</p></section>')
    cards = ''.join(f'''<a class="bcard" href="/projecten/{d['slug']}/"><div class="bimg"><img src="/fotos/{d['hero']}" alt="{esc(d['hero_alt'])}" loading="lazy"><span class="bcat">{esc(d['plaats'])}</span></div><div class="bbody"><strong>{esc(d['h1'])}</strong><p>{esc(d['lead'])}</p><span class="pill">Bekijk project <i>{ic('arrow')}</i></span></div></a>''' for d in PR)
    out.append(f'<section class="sec"><div class="bgrid">{cards}</div></section>')
    out.append('</div>\n</main>')
    out.append(FOOT)
    out.append('<script src="/verhuur/assets/verhuur.js" defer></script>\n</body>\n</html>\n')
    dest = SITE / 'projecten'; dest.mkdir(parents=True, exist_ok=True)
    (dest / 'index.html').write_text('\n'.join(out), encoding='utf-8')
    return url

if __name__ == '__main__':
    urls = [(overview(), '2026-12-21')] + [(page(d), d['datum']) for d in PR]
    sm = SITE / 'sitemap.xml'; t = sm.read_text()
    for u, dt in urls:
        if u not in t:
            t = t.replace('</urlset>', f'  <url>\n    <loc>{u}</loc>\n    <lastmod>{dt}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>\n</urlset>')
    sm.write_text(t)
    print('\n'.join(u for u, _ in urls))
