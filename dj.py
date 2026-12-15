#!/usr/bin/env python3
"""DJ-pagina's voor uniteav.nl: overzicht /dj/ en een pagina per DJ-act."""
import html, os, re
from pathlib import Path
import gen
from gen import ic, BASE, FOOT

SITE = Path(os.environ.get('UAV_SITE_DIR', '/home/claude/site'))
BIZ = {'@id': 'https://uniteav.nl/#bedrijf'}
def esc(s): return html.escape(s, quote=True)

ACTS = [
 dict(slug='2-sides', naam='2 SIDES', kort='2 SIDES',
  title='2 SIDES boeken: DJ-duo uit Kampen voor feest, club en festival | UNITE AV',
  desc='Boek 2 SIDES, het DJ-duo van Remco en Jarnick uit Kampen. Van moombahton tot uptempo, op feesten in Kampen, Zwolle, Dronten en omgeving. Ook met licht en geluid.',
  live=True, duo_foto='dj/2sides-duo.jpg', kicker='DJ-duo · Kampen', h1='2 SIDES: DJ-duo voor club, feest en festival',
  lead='2 SIDES zijn Remco en Jarnick. Twee DJ\'s die elkaar als vrienden vonden en sinds 2022 samen draaien. We beginnen rustig en bouwen de avond stap voor stap op, van moombahton en latin house naar dance en uptempo.',
  hero='dj/2sides-sail.jpg', hero_alt='2 SIDES draaien in de verlichte muziektent tijdens Sail Kampen',
  sinds='2022', stijl='Van moombahton tot uptempo', vorm='Duo, back-to-back',
  thema='2-sides', logo='<img src="/fotos/dj/2sides-logo.png" alt="2 SIDES" width="200" height="72">',
  gespeeld=['Heaven Presents, Kampen', 'Sail, Kampen', 'Kamper Uit, Kampen', 'De Leuke Hanzestad, Kampen', 'Majesteit, Kampen', 'Tentfeest oud en nieuw, IJsselmuiden', 'Tentfeest, Kamperveen', 'Havenplein, Dronten', 'Cultin IIN, Dronten', 'Confetti, Apeldoorn', 'Café de Zwetser, Steenwijk', 'Bootfeest op het water', 'Bruiloft, Wageningen'],
  plaatsen=['Kampen', 'IJsselmuiden', 'Kamperveen', 'Zwolle', 'Dronten', 'Steenwijk', 'Apeldoorn', 'Wageningen'],
  galerij=[('dj/2sides-hero.jpg', '2 SIDES op het podium voor een volle zaal bij Heaven Presents in Kampen', 'Heaven Presents, Kampen', 'w2 h2'),
           ('dj/2sides-podium.jpg', '2 SIDES achter de Pioneer-spelers onder een rij moving heads op het Havenplein in Dronten', 'Havenplein, Dronten', 'h2'),
           ('dj/2sides-boot-zon.jpg', 'Remco en Jarnick bij de draaitafels op een zeilschip bij zonsondergang', 'Bootfeest op het water', 'h2'),
           ('dj/2sides-sail-oranje.jpg', '2 SIDES in de verlichte muziektent tijdens Sail Kampen', 'Sail, Kampen', 'w2'),
           ('dj/2sides-confetti-duo.jpg', '2 SIDES draaien op een feest van Confetti in Apeldoorn', 'Confetti, Apeldoorn', ''),
           ('dj/2sides-paars.jpg', 'Remco van 2 SIDES met koptelefoon in paars licht op het Havenplein in Dronten', 'Havenplein, Dronten', ''),
           ('dj/2sides-kamperuit-mic.jpg', 'Jarnick aan de microfoon en Remco achter de draaitafels op Kamper Uit', 'Kamper Uit, Kampen', 'w2'),
           ('dj/2sides-boot.jpg', 'Remco en Jarnick met zonnebrillen achter de draaitafels op een zeilschip', 'Bootfeest op het water', 'w2'),
           ('dj/2sides-bruiloft.jpg', '2 SIDES in een witte DJ-booth op een bruiloft in Wageningen', 'Bruiloft, Wageningen', 'h2'),
           ('dj/2sides-ijsselmuiden.jpg', '2 SIDES op het podium van een tentfeest met oud en nieuw in IJsselmuiden', 'Tentfeest oud en nieuw, IJsselmuiden', 'w2 h2'),
           ('dj/2sides-majesteit-co2.jpg', 'Remco met een CO2-kanon boven de dansvloer van Majesteit in Kampen', 'Majesteit, Kampen', ''),
           ('dj/2sides-signs.jpg', 'Remco en Jarnick lachend achter de draaitafels bij Heaven Presents', 'Heaven Presents, Kampen', ''),
           ('dj/2sides-confetti-mix.jpg', 'Remco en Jarnick samen aan de mixer bij Confetti in Apeldoorn', 'Confetti, Apeldoorn', 'w2 meer'),
           ('dj/2sides-booth.jpg', 'Remco en Jarnick overleggen in de DJ-booth van Cultin IIN in Dronten', 'Cultin IIN, Dronten', 'meer'),
           ('dj/2sides-sail-duo.jpg', 'Remco en Jarnick achter de draaitafels tijdens Sail Kampen', 'Sail, Kampen', 'meer'),
           ('dj/2sides-tent.jpg', '2 SIDES draaien onder een verlichte tent op Kamper Uit', 'Kamper Uit, Kampen', 'w2 meer'),
           ('dj/2sides-havenplein.jpg', '2 SIDES op het grote podium op het Havenplein in Dronten', 'Havenplein, Dronten', 'w2 meer'),
           ('dj/2sides-kamperuit-duo.jpg', 'Remco en Jarnick arm in arm achter de draaitafels op Kamper Uit', 'Kamper Uit, Kampen', 'h2 meer'),
           ('dj/2sides-podium-kampen.jpg', '2 SIDES op een theaterpodium in Kampen', 'Theaterpodium, Kampen', 'w2 meer'),
           ('dj/2sides-wit.jpg', '2 SIDES met witte zonnebrillen op het podium bij Heaven Presents', 'Heaven Presents, Kampen', 'meer'),
           ('dj/2sides-confetti.jpg', 'Confetti en een CO2-kanon boven het publiek bij Heaven Presents', 'Heaven Presents, Kampen', 'w2 meer'),
           ('dj/2sides-hanzestad.jpg', '2 SIDES achter een verlichte DJ-booth tijdens oud en nieuw bij De Leuke Hanzestad', 'De Leuke Hanzestad, Kampen', 'meer'),
           ('dj/2sides-majesteit-duo.jpg', 'Jarnick en Remco met Halloween-schmink in de booth van Majesteit', 'Majesteit, Kampen', 'meer'),
           ('dj/2sides-kamperveen.jpg', 'Remco en Jarnick dansen achter de draaitafels op een tentfeest in Kamperveen', 'Tentfeest, Kamperveen', 'meer'),
           ('dj/2sides-majesteit-zomer.jpg', 'Remco en Jarnick lachend achter de draaitafels op een zomerfeest bij Majesteit', 'Majesteit, Kampen', 'w2 meer'),
           ('dj/2sides-majesteit-decks.jpg', 'Over de schouder van 2 SIDES naar de draaitafels en de dansvloer bij Majesteit', 'Majesteit, Kampen', 'w2 meer'),
           ('dj/2sides-oranje.jpg', '2 SIDES juichen achter de draaitafels in oranje licht bij Heaven Presents', 'Heaven Presents, Kampen', 'w2 meer')],
  opbouw_titel='Zo bouwen we een set op',
  opbouw=[('Moombahton', 'We starten rustig, laag in bpm.'), ('Latin house', 'Het tempo gaat geleidelijk omhoog.'), ('Dance', 'Bekende dance, vaak in een remix.'), ('Nederlandstalig', 'Een paar Nederlandstalige favorieten.'), ('Uptempo', 'Tegen het einde sneller en steviger.')],
  leden=[('Remco', 'Begon op zijn 17e te draaien in kroegen en clubs. Is ook de technicus achter UNITE AV.', 'dj/2sides-remco.jpg'),
         ('Jarnick', 'Keek als kind al op naar de grote DJ\'s. Nu staat hij er zelf, samen met Remco.', 'dj/2sides-jarnick.jpg')],
  genre=['Moombahton', 'Latin house', 'Dance'],
  ideal=['Clubavonden', 'Feesten en partys', 'Festivals', 'Verenigingsfeesten', 'Afterparty'],
  links=[('SoundCloud', 'Luister mixen', 'https://soundcloud.com/2-sides-912875557'),
         ('Instagram', '@2sidesdj', 'https://www.instagram.com/2sidesdj/'),
         ('Website', '2sidesdj.nl', 'https://2sidesdj.nl/')],
  faq=[('Kan 2 SIDES ook met eigen licht en geluid komen?', 'Ja. Via UNITE AV nemen we het complete licht en geluid mee: speakers, DJ-booth en licht, afgestemd op de zaal. Je hebt dan één aanspreekpunt.'),
       ('Welke muziek draaien jullie?', 'We beginnen laag in bpm met moombahton en latin house, en bouwen op via dance en wat Nederlandstalig naar uptempo. We stemmen vooraf af wat bij het publiek en de avond past.'),
       ('Hoe lang draaien jullie?', 'Dat spreken we per boeking af, van een set van een uur tot een hele avond.')]),
 dict(slug='partyrush', naam='PartyRush', kort='PartyRush',
  title='PartyRush boeken: DJ-duo met hits van de jaren 80 tot nu | UNITE AV',
  desc='Boek PartyRush, het DJ-duo van Remco en Lars uit Kampen. Energieke remixen van de jaren 80 tot nu, alles door elkaar. Voor feesten, festivals, bedrijfsevents en bruiloften.',
  live=False, duo_foto=None, kicker='DJ-duo · Kampen', h1='PartyRush: van de jaren 80 tot de hits van nu',
  lead='PartyRush zijn Remco en Lars, een DJ-duo uit Kampen, samen sinds 2019. We draaien energieke remixen uit de jaren 80, 90, 00, 10 en 20, van alles door elkaar.',
  hero='dj-partyrush.jpg', hero_alt='DJ-duo PartyRush op het podium',
  sinds='2019', stijl='Remixen van de jaren 80 tot nu', vorm='Duo, ook live shows',
  thema='partyrush', logo='<span class="wm-pr">PARTYRUSH</span>', gespeeld=[], galerij=[], plaatsen=[],
  opbouw_titel='Vijf decennia op één avond',
  opbouw=[('Jaren 80', 'Klassiekers, opnieuw geremixt.'), ('Jaren 90', 'Dance en pop uit de jaren 90.'), ('Jaren 00', 'Feesthits van rond 2000.'), ('Jaren 10', 'Grote hits uit de jaren 10.'), ('Jaren 20', 'De hits van nu.')],
  leden=[('Remco', 'Draait al sinds zijn 17e en zorgt bij UNITE AV ook voor licht en geluid.', 'dj-partyrush-remco.jpg'),
         ('Lars', 'De andere helft van PartyRush, samen met Remco sinds 2019.', 'dj-partyrush-lars.jpg')],
  genre=['Party', 'Remixen', 'Jaren 80', 'Jaren 90'],
  ideal=['Feesten en partys', 'Festivals', 'Bedrijfsfeesten', 'Bruiloften', 'Tent- en schuurfeesten'],
  links=[('SoundCloud', 'Luister mixen', 'https://soundcloud.com/partyrushofficial'),
         ('Instagram', '@partyrushofficial', 'https://instagram.com/partyrushofficial'),
         ('Website', 'partyrushofficial.com', 'https://partyrushofficial.com/')],
  faq=[('Kan PartyRush ook met eigen licht en geluid komen?', 'Ja. Via UNITE AV nemen we het complete licht en geluid mee, afgestemd op de zaal of tent. Je hebt dan één aanspreekpunt.'),
       ('Wat voor muziek draaien jullie?', 'Energieke remixen uit de jaren 80, 90, 00, 10 en 20, van alle genres door elkaar. We stemmen vooraf af wat bij het publiek past.'),
       ('Hoe lang draaien jullie?', 'Dat spreken we per boeking af, van een set van een uur tot een hele avond.')]),
]

def srcset(f):
    if f.startswith('dj/'):
        b = f[:-4]
        return f' srcset="/fotos/{b}-900.jpg 900w, /fotos/{f} 1800w"'
    return ''

LINKIC = {'SoundCloud': 'golf', 'Instagram': 'kleur', 'Website': 'arrow'}

def offer(name, kicker, title='Boek ' , lead=None):
    o = gen.offer_html(name, '', kicker, 'x')
    o = re.sub(r'<div class="pick">.*?</div></div>', '', o, flags=re.S)
    o = o.replace('{QTY}', '<input id="f-aantal" name="aantal" maxlength="60" placeholder="Bijv. 120 gasten">').replace('<label for="f-aantal">Aantal</label>', '<label for="f-aantal">Aantal gasten</label>')
    o = o.replace('data-art=""', 'data-art="aanvraag via uniteav.nl"').replace('Huren voor je evenement?', title)
    o = o.replace('Laat weten wanneer en waar, dan krijg je een offerte op maat. Los of als complete set, met of zonder techniek.', lead or 'Laat weten wanneer en waar, dan krijg je een offerte op maat. Je hoort snel van ons.')
    o = o.replace('Wat wil je er nog bij? Bijvoorbeeld speakers, licht of opbouw.', 'Wat voor feest is het, en wil je er licht en geluid bij?')
    return o

def tail(out):
    out.append('</div>\n</main>')
    out.append('<div class="mbar"><a class="btn" href="#offerte">Boeken</a><a class="btn ghost" href="tel:+31624418139" aria-label="Bellen">' + ic('phone') + '</a></div>')
    out.append(FOOT)
    out.append('<script src="/verhuur/assets/verhuur.js" defer></script>\n</body>\n</html>\n')

def act_page(a):
    url = f"{BASE}/dj/{a['slug']}/"
    img = f"/fotos/{a['hero']}"
    ld = [{'@context': 'https://schema.org', '@type': 'MusicGroup', 'name': a['naam'], 'url': url, 'description': a['desc'],
           'image': [BASE + img] + [f'{BASE}/fotos/{g[0]}' for g in a['galerij'][:8]], 'genre': a['genre'], 'foundingDate': a['sinds'],
           'foundingLocation': {'@type': 'Place', 'name': 'Kampen'},
           'member': [{'@type': 'Person', 'name': n} for n, _, _ in a['leden']],
           'sameAs': [u for _, _, u in a['links']]},
          {'@context': 'https://schema.org', '@type': 'Service', 'name': f"DJ-duo {a['naam']} boeken", 'serviceType': 'DJ', 'url': url, 'provider': BIZ,
           'areaServed': [{'@type': 'City', 'name': x} for x in (a.get('plaatsen') or ['Kampen', 'Zwolle'])]},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': BASE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'DJ boeken', 'item': BASE + '/dj/'},
            {'@type': 'ListItem', 'position': 3, 'name': a['naam'], 'item': url}]},
          {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': t}} for q, t in a['faq']]}]
    out = [gen.head(a['title'], a['desc'], url, a['title'].split(' | ')[0], BASE + img, ogtype='profile', ld=ld)]
    out.append(f'<body class="d-page act act-{a["thema"]}">\n' + gen.NAV.replace('{cur}', ''))
    out.append('<main id="inhoud">\n<div class="wrap">')
    out.append(f'<nav class="crumbs" aria-label="Kruimelpad"><ol><li><a href="/">Home</a></li><li><a href="/dj/">DJ boeken</a></li><li aria-current="page">{esc(a["naam"])}</li></ol></nav>')
    out.append(f'''<section class="act-hero">
  <img class="act-bg" src="{img}"{srcset(a['hero'])} sizes="(max-width: 900px) 100vw, 1200px" alt="{esc(a['hero_alt'])}" fetchpriority="high">
  <div class="act-hero-txt">
    <div class="act-logo">{a['logo']}</div>
    <span class="chip cat">{esc(a['kicker'])}</span>
    <h1>{esc(a['h1'])}</h1>
    <p class="desc">{esc(a['lead'])}</p>
    <div class="cta"><a class="btn" href="#offerte">Boek {esc(a['naam'])}</a><a class="btn ghost" href="tel:+31624418139">{ic('phone')}06 2441 8139</a></div>
    <ul class="assure"><li>{ic('check')}Samen sinds {a['sinds']}</li><li>{ic('check')}Ook met licht en geluid</li><li>{ic('check')}★ 5,0 op Google</li></ul>
  </div>
</section>''')
    feiten = [('klok', 'Samen sinds', a['sinds']), ('golf', 'Muziek', a['stijl']), ('booth', 'Opzet', a['vorm'])]
    out.append('<section class="sec"><div class="dj-facts">' + ''.join(f'<div>{ic(i)}<small>{esc(k)}</small><strong>{esc(v)}</strong></div>' for i, k, v in feiten) + '</div></section>')
    stappen = ''.join(f'<li><strong>{esc(t)}</strong><span>{esc(x)}</span></li>' for t, x in a['opbouw'])
    out.append(f'<section class="sec"><h2>{esc(a["opbouw_titel"])}</h2><ol class="flow act-flow">{stappen}</ol></section>')
    if a['galerij']:
        n_meer = sum(1 for g in a['galerij'] if 'meer' in g[3])
        tegels = ''.join(f'<button type="button" class="dj-tegel {c}" data-full="/fotos/{f}" data-cap="{esc(cap)}"><img src="/fotos/{f[:-4]}-900.jpg" alt="{esc(alt)}" loading="lazy" decoding="async"><span>{esc(cap)}</span></button>' for f, alt, cap, c in a['galerij'])
        knop = f'<div class="dj-meer"><button type="button" class="btn ghost" aria-expanded="false" aria-controls="collage">Toon alle {len(a["galerij"])} foto\'s</button></div>' if n_meer else ''
        out.append(f'<section class="sec"><h2>Op het podium</h2><p class="desc">Van clubs en cafés tot tentfeesten, festivals en feesten op het water. Klik op een foto om hem groot te bekijken.</p><div class="dj-collage" id="collage">{tegels}</div>{knop}</section>')
        out.append('<dialog class="dj-lb" aria-label="Foto"><button type="button" class="dj-lb-x" aria-label="Sluiten">×</button><button type="button" class="dj-lb-n prev" aria-label="Vorige foto">‹</button><figure><img alt=""><figcaption></figcaption></figure><button type="button" class="dj-lb-n next" aria-label="Volgende foto">›</button></dialog>')
    if a['gespeeld']:
        items = ''.join(f'<li>{esc(g)}</li>' for g in a['gespeeld'])
        out.append(f'<section class="dj-ticker" aria-label="Gedraaid bij onder andere"><div class="dj-ticker-in"><ul>{items}</ul><ul aria-hidden="true">{items}</ul></div></section>')
    if a.get('plaatsen'):
        pl = a['plaatsen']; lijst = ', '.join(pl[:-1]) + ' en ' + pl[-1]
        out.append(f'''<section class="sec dj-regio"><div><h2>DJ-duo voor feesten in Kampen, Zwolle en omgeving</h2>
<p>{esc(a['naam'])} komt uit Kampen en draait door heel Overijssel, Flevoland en Gelderland. Van clubavonden en cafés tot tentfeesten, schoolfeesten, bruiloften en feesten op het water. We stonden onder andere in {esc(lijst)}.</p>
<p>Zoek je een DJ in de buurt van Kampen of Zwolle? Dan zijn we er snel, ook met eigen licht en geluid van UNITE AV.</p></div>
<ul class="dj-plaatsen">{''.join(f'<li>{esc(x)}</li>' for x in pl)}</ul></section>''')
    if a.get('duo_foto'):
        namen = ' en '.join(n for n, _, _ in a['leden'])
        tekst = ''.join(f'<div class="dj-duo-lid"><strong>{esc(n)}</strong><span>{esc(t)}</span></div>' for n, t, _ in a['leden'])
        out.append(f'<section class="sec"><h2>Wie zijn {esc(a["naam"])}?</h2><div class="dj-duo"><figure><img src="/fotos/{a["duo_foto"]}"{srcset(a["duo_foto"])} sizes="(max-width: 900px) 100vw, 700px" alt="{esc(namen)} van {esc(a["naam"])}" loading="lazy"></figure><div class="dj-duo-txt">{tekst}</div></div></section>')
    else:
        leden = ''.join(f'<figure class="dj-lid"><img src="/fotos/{f}" alt="{esc(n)} van {esc(a["naam"])}" loading="lazy"><figcaption><strong>{esc(n)}</strong><span>{esc(t)}</span></figcaption></figure>' for n, t, f in a['leden'])
        out.append(f'<section class="sec"><h2>Wie zijn {esc(a["naam"])}?</h2><div class="dj-leden">{leden}</div></section>')
    links = ''.join(f'<a class="dj-link" href="{esc(u)}" target="_blank" rel="noopener noreferrer">{ic(LINKIC[n])}<span><strong>{esc(n)}</strong><small>{esc(s)}</small></span>{ic("arrow")}</a>' for n, s, u in a['links'])
    out.append(f'<section class="sec"><h2>Luister en volg</h2><div class="dj-links">{links}</div></section>')
    ideal = ''.join(f'<span>{esc(x)}</span>' for x in a['ideal'])
    feats = ''.join(f'<div class="feat">{ic(i)}<h3>{esc(t)}</h3><p>{esc(x)}</p></div>' for i, t, x in [
        ('booth', 'DJ-booth', 'Pioneer-apparatuur in een strakke booth, passend bij de zaal.'),
        ('speaker', 'Geluid', 'Speakers en subwoofers afgestemd op de ruimte en het aantal gasten.'),
        ('led', 'Licht', 'Moving heads, pixel tubes en accu pars voor een volle dansvloer.')])
    out.append(f'<section class="sec"><h2>Compleet met licht en geluid</h2><p class="desc">{esc(a["naam"])} kan los geboekt worden, of compleet met licht en geluid van UNITE AV. Dan regelen wij alles, van opbouw tot de laatste plaat.</p><div class="feats f3">{feats}</div><div class="ideal d-ideal">{ideal}</div></section>')
    anders = [x for x in ACTS if x is not a and x['live']]
    ook = ''.join(f'<a href="/dj/{x["slug"]}/">{esc(x["naam"])}</a> of ' for x in anders)
    out.append(f'<section class="sec dj-ook"><p>Zoek je iets anders? Bekijk ook {ook}onze <a href="/drive-in-show/">drive-in show</a>, of <a href="/dj/">alle DJ\'s</a>.</p></section>')
    faq = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(t)}</p></details>' for q, t in a['faq'])
    out.append(f'<section class="sec"><h2>Veelgestelde vragen</h2><div class="d-faq">{faq}</div></section>')
    out.append(LB_JS)
    out.append(offer(a['naam'], 'DJ-boeking', f'{a["naam"]} boeken', 'Laat weten wanneer en waar je feest is. Je krijgt snel een voorstel, los of met licht en geluid.'))
    tail(out)
    dest = SITE / 'dj' / a['slug']; dest.mkdir(parents=True, exist_ok=True)
    (dest / 'index.html').write_text('\n'.join(out), encoding='utf-8')
    return url

def overview():
    url = f"{BASE}/dj/"
    title = 'DJ boeken in Kampen en Zwolle: DJ-duo en drive-in show | UNITE AV'
    desc = 'DJ boeken in Kampen, Zwolle en omgeving? Kies DJ-duo 2 SIDES of een complete drive-in show. Altijd met eigen licht en geluid mogelijk. ★ 5,0 op Google.'
    kaarten = [dict(href=f'/dj/{a["slug"]}/', img=a['hero'], alt=a['hero_alt'], cat=a['kicker'], h=a['naam'], p=a['stijl'] + '. ' + a['lead'].split('. ')[0] + '.', pill=f'Bekijk {a["naam"]}') for a in ACTS if a['live']]
    kaarten.append(dict(href='/drive-in-show/', img='g-bruiloft.jpg', alt='Drive-in show met witte DJ-booth en lichtzuilen', cat='Allround DJ', h='Drive-in show', p='Allround DJ met licht en geluid in één pakket. Ideaal voor bruiloften, verjaardagen en bedrijfsfeesten.', pill='Bekijk drive-in show'))
    ld = [{'@context': 'https://schema.org', '@type': 'Service', 'name': 'DJ boeken', 'serviceType': 'DJ', 'url': url, 'description': desc, 'provider': BIZ,
           'areaServed': [{'@type': 'City', 'name': p} for p in ['Kampen', 'IJsselmuiden', 'Zwolle', 'Dronten', 'Elburg', 'Hattem']]},
          {'@context': 'https://schema.org', '@type': 'ItemList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': k['h'], 'url': BASE + k['href']} for i, k in enumerate(kaarten)]},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': BASE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'DJ boeken', 'item': url}]}]
    out = [gen.head(title, desc, url, 'DJ boeken in Kampen en Zwolle | UNITE AV', f'{BASE}/fotos/{ACTS[0]["hero"]}', ogtype='website', ld=ld)]
    out.append('<body class="d-page">\n' + gen.NAV.replace('{cur}', ''))
    out.append('<main id="inhoud">\n<div class="wrap">')
    out.append('<nav class="crumbs" aria-label="Kruimelpad"><ol><li><a href="/">Home</a></li><li aria-current="page">DJ boeken</li></ol></nav>')
    out.append(f'<section class="sec p-head"><span class="chip cat">DJ boeken</span><h1>DJ boeken in Kampen en Zwolle</h1><p class="desc">Op zoek naar een DJ voor je feest? Kies DJ-duo 2 SIDES of een complete drive-in show. Altijd mogelijk met eigen licht en geluid, dus je hebt één aanspreekpunt.</p><div class="cta"><a class="btn" href="#offerte">Vraag beschikbaarheid aan</a><a class="btn ghost" href="tel:+31624418139">{ic("phone")}06 2441 8139</a></div></section>')
    cards = ''.join(f'''<a class="bcard" href="{k['href']}"><div class="bimg"><img src="/fotos/{k['img']}" alt="{esc(k['alt'])}" loading="lazy"><span class="bcat">{esc(k['cat'])}</span></div><div class="bbody"><strong>{esc(k['h'])}</strong><p>{esc(k['p'])}</p><span class="pill">{esc(k['pill'])} <i>{ic('arrow')}</i></span></div></a>''' for k in kaarten)
    out.append(f'<section class="sec"><div class="bgrid">{cards}</div></section>')
    kol = [x for x in ACTS if x['live']]
    muziek = {'2-sides': 'Moombahton, latin house, dance, uptempo', 'partyrush': 'Remixen van de jaren 80 tot nu'}
    past = {'2-sides': 'Club, feest, festival, afterparty', 'partyrush': 'Feest, festival, bedrijf, bruiloft'}
    rijen = [['Muziek'] + [muziek[x['thema']] for x in kol] + ['Allround, op verzoek'],
             ['Past bij'] + [past[x['thema']] for x in kol] + ['Bruiloft, verjaardag, bedrijf'],
             ['Licht en geluid'] + ['Los of compleet' for x in kol] + ['Altijd inbegrepen']]
    tab = ''.join(f'<tr><th scope="row">{esc(r[0])}</th>' + ''.join(f'<td>{esc(c)}</td>' for c in r[1:]) + '</tr>' for r in rijen)
    kop = ''.join(f'<th>{esc(x["naam"])}</th>' for x in kol)
    out.append(f'<section class="sec"><h2>Welke past bij jouw feest?</h2><div class="dj-tab"><table><thead><tr><th></th>{kop}<th>Drive-in show</th></tr></thead><tbody>{tab}</tbody></table></div></section>')
    faq = [('Wat kost een DJ boeken?', 'Dat hangt af van de duur, de locatie en of je licht en geluid erbij wilt. Je krijgt altijd vooraf een duidelijke offerte.'),
           ('In welke regio draaien jullie?', 'Vanuit Kampen draaien we vooral in Overijssel, Flevoland en Gelderland, van Zwolle tot Dronten. Verder weg kan ook.'),
           ('Kan ik ook alleen de DJ boeken, zonder licht en geluid?', 'Ja. Staat er op de locatie al goede apparatuur, dan komen we alleen draaien.')]
    out.append('<section class="sec"><h2>Veelgestelde vragen</h2><div class="d-faq">' + ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(t)}</p></details>' for q, t in faq) + '</div></section>')
    out.append(offer('DJ boeken', 'DJ-boeking', 'Vraag beschikbaarheid aan', 'Laat weten wanneer en waar je feest is, en welke DJ je zoekt. Je hoort snel van ons.'))
    tail(out)
    dest = SITE / 'dj'; dest.mkdir(parents=True, exist_ok=True)
    (dest / 'index.html').write_text('\n'.join(out), encoding='utf-8')
    return url

DJ_JS = '''(function(){
var c=document.getElementById('collage'),m=document.querySelector('.dj-meer button');
if(m&&c){m.addEventListener('click',function(){var o=c.classList.toggle('open');m.setAttribute('aria-expanded',o);m.textContent=o?'Toon minder foto\\'s':m.dataset.t;if(!o)c.scrollIntoView({block:'start'});});m.dataset.t=m.textContent;}
var d=document.querySelector('.dj-lb');if(!d||!d.showModal)return;
var i=d.querySelector('img'),p=d.querySelector('figcaption'),t=[].slice.call(document.querySelectorAll('.dj-tegel[data-full]')),k=0;
function toon(n){k=(n+t.length)%t.length;var b=t[k];i.src=b.dataset.full;i.alt=b.querySelector('img').alt;p.textContent=b.dataset.cap+'  ·  '+(k+1)+' / '+t.length;}
t.forEach(function(b,n){b.addEventListener('click',function(){toon(n);d.showModal();});});
d.querySelector('.prev').addEventListener('click',function(){toon(k-1);});
d.querySelector('.next').addEventListener('click',function(){toon(k+1);});
d.querySelector('.dj-lb-x').addEventListener('click',function(){d.close();});
d.addEventListener('keydown',function(e){if(e.key==='ArrowLeft')toon(k-1);if(e.key==='ArrowRight')toon(k+1);});
var x0=null;d.addEventListener('touchstart',function(e){x0=e.touches[0].clientX;},{passive:true});
d.addEventListener('touchend',function(e){if(x0===null)return;var dx=e.changedTouches[0].clientX-x0;if(Math.abs(dx)>40)toon(k+(dx<0?1:-1));x0=null;});
d.addEventListener('click',function(e){if(e.target===d)d.close();});
})();
'''
LB_JS = '<script src="/verhuur/assets/dj.js" defer></script>'

CSS = '''
/* ---------- DJ-acts ---------- */
/* menu met DJ boeken: niet laten afbreken op middelgrote schermen */
.nav ul a { white-space: nowrap; }
@media (min-width: 901px) and (max-width: 1180px) { .nav ul { gap: 18px; } .nav ul a { font-size: 15px; } }
.dj-facts { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
.dj-facts > div { background: var(--white); border: 1px solid var(--line); border-radius: 16px; padding: 20px 22px; display: grid; grid-template-columns: auto 1fr; column-gap: 14px; align-items: center; }
.dj-facts .ic { grid-row: span 2; color: var(--cyan-deep); width: 28px; height: 28px; }
.dj-facts small { color: var(--grey); font-size: 13px; text-transform: uppercase; letter-spacing: .08em; }
.dj-facts strong { font-size: 17px; line-height: 1.3; }
.dj-leden { display: grid; grid-template-columns: repeat(2, 1fr); gap: 20px; }
.dj-lid { background: var(--white); border: 1px solid var(--line); border-radius: 18px; overflow: hidden; display: grid; grid-template-columns: 180px 1fr; }
.dj-lid img { width: 100%; height: 100%; aspect-ratio: 1; object-fit: cover; background: #161616; }
.dj-lid figcaption { padding: 20px 22px; display: flex; flex-direction: column; justify-content: center; gap: 6px; }
.dj-lid strong { font-family: "Arial Black", Arial, sans-serif; font-size: 22px; }
.dj-lid span { color: var(--grey); font-size: 16px; }
.dj-links { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
.dj-link { display: flex; align-items: center; gap: 14px; padding: 18px 20px; background: var(--ink); color: #fff; border-radius: 16px; text-decoration: none; }
.dj-link > .ic:first-child { color: var(--cyan); width: 28px; height: 28px; }
.dj-link span { flex: 1; display: flex; flex-direction: column; }
.dj-link small { color: #AEB6BD; font-size: 14px; }
.dj-link:hover { outline: 2px solid var(--cyan); }
.dj-ook p { background: var(--white); border-left: 5px solid var(--cyan); border-radius: 10px; padding: 16px 20px; }
.dj-ook a { color: var(--cyan-deep); font-weight: bold; }
.dj-tab { overflow-x: auto; background: var(--white); border: 1px solid var(--line); border-radius: 16px; }
.dj-tab table { width: 100%; border-collapse: collapse; font-size: 16px; }
.dj-tab th, .dj-tab td { padding: 14px 18px; text-align: left; border-bottom: 1px solid var(--line); }
.dj-tab thead th { background: var(--ink); color: #fff; }
.dj-tab tbody th { color: var(--grey); font-weight: normal; width: 22%; }
.p-head .cta { margin-top: 20px; display: flex; gap: 12px; flex-wrap: wrap; }
/* Eigen kleuren per act, binnen de UNITE AV-pagina */
.act-2-sides { --act: #F94144; --act-deep: #C02B0A; --act-bg: #141515; --act-on: #FFFFFF; }
.act-partyrush { --act: #FFA200; --act-deep: #B86E00; --act-bg: #1C1408; --act-on: #1C1408; }
.act main { --cyan: var(--act); --cyan-deep: var(--act-deep); }
.act main .btn:not(.ghost) { background: var(--act); color: var(--act-on); }
.act-hero { position: relative; overflow: hidden; border-radius: 28px; background: var(--act-bg); color: #fff; min-height: 600px; display: flex; align-items: flex-end; margin-top: 8px; isolation: isolate; }
.act-bg { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; z-index: -2; }
.act-hero::before { content: ""; position: absolute; inset: 0; z-index: -1; background: linear-gradient(90deg, rgba(10,10,12,.92) 0%, rgba(10,10,12,.72) 45%, rgba(10,10,12,.15) 100%), linear-gradient(0deg, rgba(10,10,12,.85) 0%, rgba(10,10,12,0) 45%); }
.act-hero::after { content: ""; position: absolute; left: 0; right: 0; bottom: 0; height: 6px; background: var(--act); }
.act-hero-txt { padding: 56px; max-width: 640px; }
.act-hero h1 { color: #fff; font-size: clamp(34px, 4.6vw, 56px); line-height: 1.05; }
.act-hero .desc, .act-hero .assure li { color: #D5D8DB; }
.act-hero .assure { list-style: none; padding: 0; margin: 22px 0 0; display: flex; flex-wrap: wrap; gap: 8px 22px; }
.act-hero .assure li { display: flex; align-items: center; gap: 6px; font-size: 15px; }
.act-hero .assure .ic { color: var(--act); width: 18px; height: 18px; }
.act-hero h1 { margin: 14px 0 16px; }
.act-hero .cta { display: flex; flex-wrap: wrap; gap: 12px; margin-top: 24px; }
.act-hero .chip.cat { background: var(--act); color: var(--act-on); }
.act-hero .btn.ghost { background: rgba(255,255,255,.06); color: #fff; border-color: rgba(255,255,255,.35); }
.act-logo img { height: 72px; width: auto; display: block; }
.dj-collage { display: grid; grid-template-columns: repeat(4, 1fr); grid-auto-rows: 230px; grid-auto-flow: dense; gap: 12px; }
.dj-tegel { position: relative; overflow: hidden; border-radius: 16px; border: 0; padding: 0; background: #111; cursor: zoom-in; display: block; text-decoration: none; }
.dj-tegel.w2 { grid-column: span 2; } .dj-tegel.h2 { grid-row: span 2; }
.dj-tegel img { width: 100%; height: 100%; object-fit: cover; display: block; transition: transform .5s ease; }
.dj-tegel:hover img, .dj-tegel:focus-visible img { transform: scale(1.05); }
.dj-tegel span { position: absolute; left: 12px; bottom: 12px; background: rgba(10,10,12,.75); color: #fff; font-size: 13px; padding: 5px 12px 5px 22px; border-radius: 999px; }
.dj-tegel span::before { content: ""; position: absolute; left: 10px; top: 50%; width: 7px; height: 7px; margin-top: -3.5px; border-radius: 50%; background: var(--act); }
.dj-tegel:focus-visible { outline: 3px solid var(--act); outline-offset: 2px; }
.dj-cta { background: var(--act-bg); color: #fff; cursor: pointer; padding: 28px; display: flex; flex-direction: column; justify-content: center; gap: 8px; border-left: 6px solid var(--act); }
.dj-cta strong { font: 900 28px/1.1 "Arial Black", Arial, sans-serif; }
.dj-cta span::before { display: none; }
.dj-cta span { position: static; background: none; border: 0; padding: 0; color: #C9CDD1; font-size: 16px; }
.dj-cta i { font-style: normal; align-self: flex-start; margin-top: 6px; background: var(--act) !important; color: var(--act-on) !important; }
.dj-collage .meer { display: none; }
.dj-collage.open .meer { display: block; animation: djIn .5s ease both; }
@keyframes djIn { from { opacity: 0; transform: translateY(12px); } to { opacity: 1; transform: none; } }
.dj-meer { text-align: center; margin-top: 22px; }
.dj-tegel::after { content: ""; position: absolute; inset: 0; background: linear-gradient(0deg, rgba(10,10,12,.55), rgba(10,10,12,0) 45%); opacity: .7; transition: opacity .3s; pointer-events: none; }
.dj-tegel:hover::after { opacity: 1; }
.dj-tegel span { z-index: 1; }
.act-bg { animation: djKen 24s ease-in-out infinite alternate; transform-origin: 60% 50%; }
@keyframes djKen { from { transform: scale(1); } to { transform: scale(1.08); } }
.dj-ticker { margin: 56px 0 8px; overflow: hidden; background: var(--act-bg); border-radius: 18px; padding: 18px 0; -webkit-mask-image: linear-gradient(90deg, transparent, #000 8%, #000 92%, transparent); mask-image: linear-gradient(90deg, transparent, #000 8%, #000 92%, transparent); }
.dj-ticker-in { display: flex; width: max-content; animation: djTick 60s linear infinite; }
.dj-ticker:hover .dj-ticker-in { animation-play-state: paused; }
.dj-ticker ul { display: flex; list-style: none; margin: 0; padding: 0; }
.dj-ticker li { color: #fff; font: 900 22px/1 "Arial Black", Arial, sans-serif; white-space: nowrap; padding: 0 28px; display: flex; align-items: center; gap: 28px; }
.dj-ticker li::after { content: ""; width: 10px; height: 10px; border-radius: 50%; background: var(--act); }
@keyframes djTick { to { transform: translateX(-50%); } }
.dj-regio { display: grid; grid-template-columns: 1.5fr 1fr; gap: 32px; align-items: center; }
.dj-regio p { color: var(--grey); font-size: 17px; line-height: 1.6; margin-top: 12px; }
.dj-plaatsen { list-style: none; padding: 0; margin: 0; display: flex; flex-wrap: wrap; gap: 10px; }
.dj-plaatsen li { background: var(--white); border: 1px solid var(--line); border-radius: 999px; padding: 9px 16px; font-weight: bold; display: inline-flex; align-items: center; gap: 8px; }
.dj-plaatsen li::before { content: ""; width: 8px; height: 8px; border-radius: 50%; background: var(--act); }
@media (prefers-reduced-motion: reduce) { .act-bg, .dj-ticker-in, .dj-collage.open .meer { animation: none; } .dj-ticker-in { width: auto; } .dj-ticker-in ul[aria-hidden] { display: none; } .dj-ticker ul { flex-wrap: wrap; row-gap: 12px; } }
.dj-lb { border: 0; padding: 0; background: transparent; max-width: 96vw; max-height: 96vh; overflow: visible; }
.dj-lb figure { margin: 0; }
.dj-lb figcaption { color: #fff; text-align: center; margin-top: 10px; font-size: 15px; }
.dj-lb-n { position: fixed; top: 50%; transform: translateY(-50%); width: 52px; height: 52px; border-radius: 50%; border: 0; background: rgba(255,255,255,.12); color: #fff; font-size: 34px; line-height: 1; cursor: pointer; }
.dj-lb-n:hover { background: var(--act); }
.dj-lb-n.prev { left: 16px; } .dj-lb-n.next { right: 16px; }
.dj-lb::backdrop { background: rgba(5,5,7,.9); }
.dj-lb img { max-width: 92vw; max-height: 84vh; display: block; border-radius: 12px; }
.dj-lb-x { position: fixed; top: 16px; right: 20px; font-size: 36px; line-height: 1; color: #fff; background: none; border: 0; cursor: pointer; }
.dj-duo { display: grid; grid-template-columns: 1.4fr 1fr; gap: 20px; align-items: stretch; }
.dj-duo figure { margin: 0; border-radius: 18px; overflow: hidden; background: #111; }
.dj-duo img { width: 100%; height: 100%; object-fit: cover; display: block; }
.dj-duo-txt { display: grid; gap: 16px; }
.dj-duo-lid { background: var(--white); border: 1px solid var(--line); border-left: 5px solid var(--act); border-radius: 16px; padding: 22px 24px; display: flex; flex-direction: column; justify-content: center; gap: 6px; }
.dj-duo-lid strong { font: 900 22px/1.2 "Arial Black", Arial, sans-serif; }
.dj-duo-lid span { color: var(--grey); font-size: 16px; }
.dj-gespeeld span { display: inline-flex; align-items: center; gap: 8px; }
.dj-gespeeld span::before { content: ""; width: 8px; height: 8px; border-radius: 50%; background: var(--act); }
.act-logo { margin-bottom: 20px; }
.wm-2s { display: inline-block; background: #E63228; color: #fff; font: 900 30px/1 "Arial Black", Arial, sans-serif; letter-spacing: .02em; padding: 10px 16px; outline: 6px solid #141515; box-shadow: 0 0 0 9px #fff; }
.wm-pr { display: inline-block; color: #FFA200; font: 900 32px/1 "Arial Black", Arial, sans-serif; letter-spacing: .06em; border: 3px solid #FFA200; border-radius: 10px; padding: 8px 14px; }
.act-flow { grid-template-columns: repeat(5, 1fr); }
.act-flow li::before { background: var(--act) !important; color: var(--act-on) !important; }
.act .dj-link > .ic:first-child { color: var(--act); }
@media (max-width: 900px) { .act-hero { min-height: 560px; } .act-hero-txt { padding: 28px 22px; } .act-hero::before { background: linear-gradient(0deg, rgba(10,10,12,.95) 0%, rgba(10,10,12,.7) 60%, rgba(10,10,12,.3) 100%); } .dj-collage { grid-template-columns: 1fr 1fr; grid-auto-rows: 170px; } .act-flow { grid-template-columns: 1fr 1fr; } }
@media (max-width: 900px) { .dj-regio, .dj-duo, .dj-facts, .dj-links, .dj-leden { grid-template-columns: 1fr; } .dj-lid { grid-template-columns: 120px 1fr; } }
'''

if __name__ == '__main__':
    css = SITE / 'verhuur/assets/verhuur.css'
    t = css.read_text()
    i = t.find('\n/* ---------- DJ-acts')
    if i >= 0: t = t[:i]
    css.write_text(t.rstrip() + '\n' + CSS)
    (SITE / 'verhuur/assets/dj.js').write_text(DJ_JS, encoding='utf-8')
    urls = [overview()] + [act_page(a) for a in ACTS if a['live']]
    sm = SITE / 'sitemap.xml'; t = sm.read_text()
    for u in urls:
        if u not in t:
            t = t.replace('</urlset>', f'  <url>\n    <loc>{u}</loc>\n    <lastmod>2026-12-15</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.8</priority>\n  </url>\n</urlset>')
    sm.write_text(t)
    print('\n'.join(urls))
