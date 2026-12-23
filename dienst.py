#!/usr/bin/env python3
"""Dienstpagina's voor uniteav.nl in dezelfde stijl als de verhuurcatalogus."""
import json, html, re
from pathlib import Path
import gen
from dienst_extra import EXTRA
from gen import ic, BASE, P, FOOT

SITE = Path('/home/claude/site')
BIZ = {'@id': 'https://uniteav.nl/#bedrijf'}
PLAATSEN = ['Kampen', 'IJsselmuiden', 'Zwolle', 'Dronten', 'Lelystad', 'Emmeloord', 'Steenwijk', 'Meppel', 'Hattem',
            'Elburg', 'Harderwijk', 'Deventer', 'Apeldoorn', 'Genemuiden', 'Hasselt', 'Urk']

D = [
 dict(slug='drive-in-show', nav='Drive-in show',
  title='DJ in Kampen huren: drive-in show met licht en geluid | UNITE AV',
  desc='DJ in Kampen nodig? Drive-in show met DJ, licht en geluid in één pakket voor je bruiloft, verjaardag of feest. Wij bouwen op, verzorgen de avond en bouwen af. ★ 5,0 op Google.',
  kicker='Drive-in show en DJ', h1='DJ en drive-in show voor je feest in Kampen, Zwolle en omgeving',
  lead='Een DJ in Kampen of omgeving nodig? Je krijgt DJ, licht en geluid in één pakket. Wij bouwen op, verzorgen de avond en bouwen weer af. Jij hoeft alleen te feesten.',
  hero='g-bruiloft.jpg', hero_alt='Drive-in show met witte DJ-booth en lichtzuilen in een feestzaal',
  form='Drive-in show met DJ',
  feats=[('booth', 'Complete DJ-booth', 'Pioneer DJ-apparatuur in een strakke booth, passend bij de aankleding van je feest.'),
         ('speaker', 'Geluid op maat', 'Speakers en subwoofers afgestemd op de zaal en het aantal gasten. Ook een microfoon voor speeches.'),
         ('led', 'Licht en sfeer', 'Lichtzuilen, accu pars en moving heads. Draadloos, dus snel opgebouwd en geen kabels door de zaal.'),
         ('truck', 'Alles geregeld', 'Opbouwen, de avond verzorgen en afbouwen. Je hebt één aanspreekpunt van aanvraag tot laatste plaat.')],
  steps=[('Aanvraag', 'Vertel wanneer, waar en wat voor feest het is.'), ('Offerte vooraf', 'Je krijgt een duidelijke offerte, zonder verrassingen achteraf.'),
         ('Voorbereiding', 'We stemmen muziek, tijden en opstelling met je af.'), ('De avond', 'We bouwen op tijd op, draaien de avond en bouwen weer af.')],
  gallery=[('klus-1.jpg', 'DJ-booth met lichtzuilen en ballonnen'), ('case-2.jpg', 'Gekleurd licht op de dansvloer'), ('g-decor.jpg', 'DJ-booth bij de aankleding van het feest')],
  ideal=['Bruiloften', 'Verjaardagen en jubilea', 'Afterparty', 'Tent- en schuurfeesten', 'Bedrijfsfeesten'],
  rel=['booth', 'mhwash', 'tube', 'flatpar'],
  faq=[('Wat kost een drive-in show?', 'Dat hangt af van de duur, de locatie en hoeveel licht en geluid je wilt. Je krijgt altijd vooraf een duidelijke offerte, zonder verrassingen achteraf.'),
       ('Hoe ver van tevoren moet ik boeken?', 'Hoe eerder hoe beter, zeker voor zaterdagen in het hoogseizoen. Op korte termijn kan soms ook: bel gerust, dan kijken we wat er mogelijk is.'),
       ('Kan ik zelf muziekwensen doorgeven?', 'Ja. We stemmen vooraf met je af wat je wel en niet wilt horen, en tijdens de avond spelen we in op de dansvloer.'),
       ('Kan er ook een microfoon bij voor speeches?', 'Ja. Een microfoon voor speeches of een ceremonie kan altijd mee in de opstelling.')]),
 dict(slug='bruiloft-dj', nav='Bruiloft',
  title='Bruiloft DJ in Kampen: DJ, licht en geluid voor ceremonie en feest | UNITE AV',
  desc='DJ, licht en geluid voor je bruiloft: van ceremonie en speeches tot het feest. Eén aanspreekpunt, heldere offerte vooraf. Vanuit Kampen door heel Nederland.',
  kicker='Bruiloft', h1='DJ, licht en geluid voor je bruiloft',
  lead='Van de speeches tot de laatste plaat. We denken mee over de opzet, bereiden alles zorgvuldig voor en zijn op tijd, zodat jullie je nergens zorgen over hoeven te maken.',
  hero='g-water.jpg', hero_alt='Feestzaal klaar voor een bruiloftsfeest met DJ-set en geluid',
  form='Drive-in show met DJ',
  feats=[('speaker', 'Ceremonie en speeches', 'Geluid en een microfoon voor de ceremonie, het diner en de speeches.'),
         ('booth', 'DJ voor het feest', 'Een DJ die de dansvloer leest, met een strakke booth die past bij jullie aankleding.'),
         ('led', 'Licht dat sfeer maakt', 'Uplighting langs de muren en licht op de dansvloer, draadloos en netjes weggewerkt.'),
         ('check', 'Eén aanspreekpunt', 'Je hebt direct contact met degene die het werk uitvoert. Afspraken over tijden en draaiboek regelen we samen.')],
  steps=[('Kennismaken', 'Vertel over jullie dag: locatie, tijden en wat jullie belangrijk vinden.'), ('Offerte vooraf', 'Je krijgt een duidelijke offerte, zonder verrassingen achteraf.'),
         ('Draaiboek', 'We stemmen muziek, momenten en opstelling af met jullie en de locatie.'), ('De dag zelf', 'Op tijd opgebouwd, de avond verzorgd en netjes afgebouwd.')],
  gallery=[('g-bruiloft.jpg', 'DJ-booth en lichtzuilen in een feestzaal'), ('case-1.jpg', 'Opbouw in een feestzaal'), ('klus-1.jpg', 'Klaar voor het feest')],
  extra=('Geluid bij de ceremonie', 'Het jawoord moet iedereen goed kunnen verstaan, binnen in een zaal of buiten in de tuin. Daarom zorgen we voor geluid dat past bij jullie ceremonie.',
         [('speaker', 'Microfoon voor het jawoord', 'Een bekabelde microfoon voor de trouwambtenaar en eentje voor speeches of een lied. Netjes weggewerkt, zodat het niet opvalt.'),
          ('booth', 'Muziek op het juiste moment', 'Muziek bij binnenkomst, het jawoord en het tekenen. Jullie kiezen de nummers, wij zorgen dat ze goed klinken.'),
          ('check', 'Binnen of buiten', 'Ook buiten, met speakers op accu als er geen stroom in de buurt is. Tijden en opstelling stemmen we vooraf af met jullie en de locatie.'),
          ('speaker', 'Daarna de speeches', 'Dezelfde microfoons gebruiken we later voor de speeches tijdens het diner. Zo is alles in één keer geregeld.')]),
  ideal=['Ceremonie', 'Diner en speeches', 'Openingsdans', 'Feestavond', 'Afterparty'],
  rel=['booth', 'par', 'everse8', 'bhype12'],
  faq=[('Kunnen jullie ook de ceremonie verzorgen?', 'Ja. Geluid en een microfoon voor de ceremonie en de speeches kunnen we ook regelen, binnen of buiten. Voor buiten zijn er accu speakers, zonder stroomkabel.'),
       ('Stemmen jullie af met de locatie?', 'Ja. We stemmen tijden, opstelling en stroom vooraf af, zodat het op de dag zelf soepel loopt.'),
       ('Hoe ver van tevoren moeten we boeken?', 'Hoe eerder hoe beter, zeker voor zaterdagen in het hoogseizoen. Op korte termijn kan soms ook: bel gerust.'),
       ('Wat kost een DJ voor een bruiloft?', 'Dat hangt af van de duur, de locatie en hoeveel licht en geluid jullie willen. Je krijgt altijd vooraf een duidelijke offerte.')]),
 dict(slug='bedrijfsevent', nav='Bedrijfsevent',
  title='Licht, geluid en techniek voor bedrijfsevents – Kampen e.o. | UNITE AV',
  desc='Licht, geluid en techniek voor bedrijfsfeesten, openingen, open dagen, presentaties en congressen. Apparatuur, desgewenst inclusief technicus. Vanuit Kampen door heel Nederland.',
  kicker='Techniek voor events', h1='Licht, geluid en techniek voor je bedrijfsevent',
  lead='Van bedrijfsfeest en borrel tot opening, open dag, presentatie of congres. Apparatuur, desgewenst inclusief technicus, zodat jij je op je gasten kunt richten.',
  hero='g-manege.jpg', hero_alt='Evenementenhal met licht voor een groot zakelijk event',
  form='Techniek voor een event',
  feats=[('speaker', 'Spraak en muziek', 'Heldere spraak voor presentaties en speeches, en muziek voor de borrel of het feest.'),
         ('led', 'Licht voor elke ruimte', 'Van sfeerlicht in een kantine tot licht voor een grote hal of een podium.'),
         ('mixer', 'Met technicus', 'Een technicus die opbouwt, bedient en afbouwt. Jij hoeft niets met de techniek te doen.'),
         ('check', 'Strak geregeld', 'Heldere offerte vooraf, apparatuur getest en op tijd. Eén aanspreekpunt voor alles.')],
  steps=[('Briefing', 'Vertel wat er gebeurt: programma, ruimte en aantal gasten.'), ('Voorstel en offerte', 'Je krijgt een voorstel met een duidelijke offerte vooraf.'),
         ('Opbouw', 'We bouwen op tijd op en testen alles voordat de gasten komen.'), ('Uitvoering', 'Bediening tijdens het event en afbouw na afloop.')],
  gallery=[('g-tent.jpg', 'Truss, licht, geluid en podium in een tent'), ('dienst-verhuur.jpg', 'Podium met truss en licht'), ('g-theater.jpg', 'Moving heads op een truss')],
  ideal=['Bedrijfsfeesten en borrels', 'Openingen', 'Open dagen', 'Presentaties', 'Congressen'],
  rel=['everse8', 'sub615', 'blinder', 'verdeler'],
  faq=[('Kunnen jullie ook een technicus leveren?', 'Ja. Apparatuur kan desgewenst inclusief technicus, voor opbouw, bediening en afbouw.'),
       ('Doen jullie ook kleine events?', 'Ja. Van een borrel met een paar speakers en een microfoon tot een volledig ingericht podium.'),
       ('Kan het ook buiten?', 'Ja. Er zijn accu speakers en accu verlichting, dus ook zonder stroom in de buurt kan er veel.'),
       ('Wat kost techniek voor een event?', 'Dat hangt af van het programma, de ruimte en hoeveel apparatuur en bediening nodig is. Je krijgt altijd vooraf een duidelijke offerte.')]),
 dict(slug='technicus-inhuren', nav='Technicus inhuren',
  title='Licht- en geluidstechnicus inhuren – freelance | UNITE AV',
  desc='Freelance licht- en geluidstechnicus inhuren voor verhuurbedrijven, theaters en productiebedrijven. Opbouwen, programmeren, mixen en bedienen. Vanuit Kampen door heel Nederland.',
  kicker='Freelance technicus', h1='Licht- en geluidstechnicus inhuren',
  lead='Extra technicus nodig? Ik werk als freelancer voor verhuurbedrijven, theaters en productiebedrijven. Voor een losse dag of een hele productie: ik sluit aan bij jouw team en werkwijze, en zorg dat de show staat.',
  hero='g-ma.jpg', hero_alt='Technicus achter de lichttafel in een theaterzaal',
  form='Freelance technicus',
  feats=[('led', 'Licht', 'Opbouwen, programmeren en bedienen.'),
         ('speaker', 'Geluid', 'Opbouwen, mixen en bedienen.'),
         ('truck', 'Opbouw en afbouw', 'Extra handen bij laden, lossen, op- en afbouwen.'),
         ('booth', 'Theater', 'Ondersteuning van gezelschappen tijdens de voorstelling.')],
  steps=[('Aanvraag', 'Stuur de datum, tijden en wat er moet gebeuren.'), ('Afspraken', 'We stemmen taken, werkwijze en tarief af.'),
         ('Aansluiten', 'Ik sluit aan bij je team en werk volgens jullie planning.'), ('Show staat', 'Opgebouwd, bediend en weer netjes afgebouwd.')],
  gallery=[('freelance.jpg', 'Technicus achter de mengtafel'), ('g-theater.jpg', 'Moving heads opbouwen en programmeren'), ('huur-licht.jpg', 'Licht klaar voor de voorstelling')],
  ideal=['Verhuurbedrijven', 'Theaters', 'Productiebedrijven', 'Festivals en events', 'Losse dagen of hele producties'],
  rel=[],
  faq=[('Voor welke klussen kan ik je inhuren?', 'Voor licht, geluid, opbouw en afbouw, en ondersteuning in het theater. Voor een losse dag of een hele productie.'),
       ('Werk je met de apparatuur van ons bedrijf?', 'Ja. Ik sluit aan bij jouw team, werkwijze en apparatuur. Eigen apparatuur kan ook mee als dat handig is.'),
       ('In welke regio werk je?', 'Vanuit Kampen door heel Nederland. Het meeste werk doe ik in Overijssel en de regio\'s eromheen.'),
       ('Hoe vraag ik je aan?', 'Bel of app 06 2441 8139, of stuur een mail naar info@uniteav.nl met de datum, tijden en wat er moet gebeuren.')]),
 dict(slug='licht-en-geluid-huren-kampen', nav='Licht en geluid huren Kampen',
  title='Licht en geluid huren in Kampen | UNITE AV',
  desc='Licht en geluid huren in Kampen en IJsselmuiden: speakers, LED-verlichting, DJ-sets en complete drive-in shows. Ophalen, laten bezorgen of laten opbouwen. Vraag een offerte aan.',
  kicker='Kampen en omgeving', h1='Licht en geluid huren in Kampen',
  lead='UNITE AV zit in Kampen. Je huurt hier speakers, LED-verlichting en DJ-sets, los of als complete set. Ophalen, laten bezorgen of laten opbouwen en bedienen: in Kampen en IJsselmuiden ben je zo geholpen.',
  hero='dienst-verhuur.jpg', hero_alt='Podium met truss, licht en geluid, verzorgd door UNITE AV uit Kampen',
  form='Licht en geluid huren in Kampen',
  feats=[('speaker', 'Geluid huren', 'Actieve speakers en subwoofers, accu speakers voor buiten en een complete set met mixer voor kleine feesten.'),
         ('led', 'Licht huren', 'Draadloze accu pars, pixel tubes, moving heads en blinders. Snel neergezet, zonder kabels door de zaal.'),
         ('booth', 'DJ-set huren', 'Pioneer CDJ- en XDJ-spelers, een DJM-mixer en een strakke DJ-booth.'),
         ('truck', 'Bezorgen en opbouwen', 'Kort op de weg in Kampen en IJsselmuiden. Desgewenst bouwen we op, bedienen we de techniek en halen we alles weer op.')],
  steps=[('Kies je spullen', 'Zet producten op je lijst in de verhuurcatalogus, of vertel wat voor feest het is.'), ('Offerte vooraf', 'Je krijgt een duidelijke offerte, zonder verrassingen achteraf.'),
         ('Ophalen of bezorgen', 'Haal het op in Kampen, of laat het bezorgen en opbouwen.'), ('Feest', 'Na afloop leveren we alles weer in of halen we het op.')],
  gallery=[('klus-1.jpg', 'DJ-booth met lichtzuilen en ballonnen'), ('g-tent.jpg', 'Truss, licht, geluid en podium in een tent'), ('case-2.jpg', 'Gekleurd licht op de dansvloer')],
  ideal=['Verjaardagen en feesten', 'Bruiloften', 'Bedrijfsfeesten', 'Verenigingen en open dagen', 'Schuur- en tentfeesten'],
  rel=['everse8', 'flatpar', 'booth', 'sub615'],
  faq=[('Kan ik licht en geluid ophalen in Kampen?', 'Ja. Ophalen in Kampen kan in overleg. Je kunt het ook laten bezorgen, opbouwen en na afloop laten ophalen.'),
       ('Bezorgen jullie ook in IJsselmuiden en de rest van de regio?', 'Ja. In Kampen en IJsselmuiden zijn we zo bij je, en we rijden ook naar Zwolle, Dronten, Lelystad, Emmeloord en verder door heel Nederland.'),
       ('Wat kost licht en geluid huren in Kampen?', 'Dat hangt af van wat je huurt, hoe lang en of je het laat bezorgen of opbouwen. Je krijgt altijd vooraf een duidelijke offerte.'),
       ('Kan er ook een DJ of technicus bij?', 'Ja. Je kunt ook een complete drive-in show met DJ boeken, of een technicus die opbouwt en de techniek bedient.')]),
 dict(slug='dj-licht-geluid-ijsselmuiden', nav='DJ en licht in IJsselmuiden',
  title='DJ, licht en geluid in IJsselmuiden | UNITE AV',
  desc='DJ, drive-in show, licht en geluid voor je feest in IJsselmuiden. UNITE AV komt hier vandaan: sinds 2019 eerst als R-Event Services, nu als UNITE AV. Vraag een offerte aan.',
  kicker='IJsselmuiden', h1='DJ, licht en geluid in IJsselmuiden',
  lead='Hier is het begonnen. In juli 2019 startte Remco in IJsselmuiden met R-Event Services, nu gaat het verder als UNITE AV. Voor een feest in IJsselmuiden zijn we dus altijd dichtbij: snel ter plekke, ook voor een laatste check of een extra speaker.',
  hero='g-bruiloft.jpg', hero_alt='Drive-in show met DJ-booth en lichtzuilen in een feestzaal',
  form='DJ, licht en geluid in IJsselmuiden',
  feats=[('booth', 'Drive-in show met DJ', 'DJ, licht en geluid in één pakket. Wij bouwen op, verzorgen de avond en bouwen weer af.'),
         ('speaker', 'Geluid voor speeches', 'Een microfoon en speakers voor een receptie, ceremonie of buurtfeest. Ook met accu speakers, zonder stroom in de buurt.'),
         ('led', 'Licht dat sfeer maakt', 'Uplighting en draadloze lichtzuilen, snel neergezet en netjes weggewerkt.'),
         ('truck', 'Altijd dichtbij', 'We zitten zelf in IJsselmuiden. Kort rijden, dus flexibel met tijden voor opbouwen en afbouwen.')],
  steps=[('Even bellen', 'Vertel wat voor feest het is, waar en wanneer.'), ('Offerte vooraf', 'Je krijgt een duidelijke offerte, zonder verrassingen achteraf.'),
         ('Afstemmen', 'Tijden, opstelling en stroom stemmen we vooraf met je af.'), ('Feest', 'Op tijd opgebouwd, de avond verzorgd en netjes afgebouwd.')],
  gallery=[('klus-1.jpg', 'DJ-booth met lichtzuilen en ballonnen'), ('case-1.jpg', 'Opbouw in een feestzaal'), ('g-decor.jpg', 'DJ-booth bij de aankleding van het feest')],
  ideal=['Verjaardagen en jubilea', 'Bruiloften', 'Buurt- en straatfeesten', 'Verenigingen', 'Afterparty'],
  rel=['booth', 'tube', 'everse8', 'par'],
  faq=[('Komen jullie echt uit IJsselmuiden?', 'Ja. UNITE AV is in juli 2019 in IJsselmuiden begonnen, toen nog als R-Event Services. Inmiddels werken we door heel Nederland, maar IJsselmuiden is thuis.'),
       ('Kunnen jullie een DJ regelen voor een feest in IJsselmuiden?', 'Ja. Met een complete drive-in show heb je DJ, licht en geluid in één keer geregeld.'),
       ('Kan ik ook alleen licht en geluid huren?', 'Ja. Bekijk de verhuurcatalogus of de pagina over licht en geluid huren in Kampen en IJsselmuiden.'),
       ('Wat kost een DJ of drive-in show in IJsselmuiden?', 'Dat hangt af van de duur, de locatie en hoeveel licht en geluid je wilt. Je krijgt altijd vooraf een duidelijke offerte.')]),
]

EXTRA_IC = {
 'booth': '<path d="M3 9h18v11H3zM3 9l2-4h14l2 4"/>',
 'mixer': '<path d="M6 4v16M12 4v16M18 4v16"/><path d="M4.5 14h3M10.5 8h3M16.5 16h3"/>',
}
gen.ICON.update({k: v for k, v in EXTRA_IC.items() if k not in gen.ICON})

def esc(s): return html.escape(s, quote=True)

def page(d):
    url = f"{BASE}/{d['slug']}/"
    img = f"/fotos/{d['hero']}"
    ld = [
        {'@context': 'https://schema.org', '@type': 'Service', 'name': d['h1'], 'serviceType': d['kicker'], 'url': url,
         'description': d['desc'], 'provider': BIZ, 'image': BASE + img,
         'areaServed': [{'@type': 'City', 'name': p} for p in PLAATSEN[:8]] + [{'@type': 'Country', 'name': 'Nederland'}]},
        {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': BASE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': d['nav'], 'item': url}]},
        {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in d['faq'] + EXTRA.get(d['slug'], {}).get('faq', [])]},
    ]
    out = [gen.head(d['title'], d['desc'], url, d['title'].split(' | ')[0] + ' | UNITE AV', BASE + img, ogtype='website', ld=ld)]
    out.append('<body class="d-page">\n' + gen.NAV.replace('{cur}', ''))
    out.append('<main id="inhoud">\n<div class="wrap">')
    out.append(f'<nav class="crumbs" aria-label="Kruimelpad"><ol><li><a href="/">Home</a></li><li aria-current="page">{esc(d["nav"])}</li></ol></nav>')
    out.append(f'''<section class="d-hero">
  <div class="d-txt">
    <span class="chip cat">{esc(d['kicker'])}</span>
    <h1>{esc(d['h1'])}</h1>
    <p class="desc">{esc(d['lead'])}</p>
    <div class="cta"><a class="btn" href="#offerte">Offerte aanvragen</a><a class="btn ghost" href="tel:+31624418139">{ic('phone')}06 2441 8139</a></div>
    <ul class="assure"><li>{ic('check')}Heldere offerte vooraf</li><li>{ic('check')}Eigen apparatuur, getest en op tijd</li><li>{ic('check')}★ 5,0 op Google</li></ul>
  </div>
  <figure class="d-photo"><img src="{img}" alt="{esc(d['hero_alt'])}" fetchpriority="high"></figure>
</section>''')
    feats = ''.join(f'<div class="feat">{ic(i)}<h3>{esc(t)}</h3><p>{esc(x)}</p></div>' for i, t, x in d['feats'])
    out.append(f'<section class="sec"><h2>Wat je krijgt</h2><div class="feats">{feats}</div></section>')
    if d.get('extra'):
        h, intro, blokken = d['extra']
        ex = ''.join(f'<div class="feat">{ic(i)}<h3>{esc(t)}</h3><p>{esc(x)}</p></div>' for i, t, x in blokken)
        out.append(f'<section class="sec"><h2>{esc(h)}</h2><p class="desc">{esc(intro)}</p><div class="feats">{ex}</div></section>')
    x = EXTRA.get(d['slug'], {})
    if x.get('uitleg'):
        h, alineas = x['uitleg']
        out.append(f'<section class="sec d-uitleg"><h2>{esc(h)}</h2>' + ''.join(f'<p>{esc(t)}</p>' for t in alineas) + '</section>')
    if x.get('opst'):
        h, intro, kaarten = x['opst']
        k = ''.join(f'<div class="feat opst"><h3>{esc(t)}</h3><p>{esc(v)}</p><ul>' + ''.join(f'<li>{esc(i)}</li>' for i in items) + '</ul></div>' for t, v, items in kaarten)
        out.append(f'<section class="sec"><h2>{esc(h)}</h2><p class="desc">{esc(intro)}</p><div class="feats f3">{k}</div></section>')
    steps = ''.join(f'<li><strong>{esc(t)}</strong><span>{esc(x)}</span></li>' for t, x in d['steps'])
    out.append(f'<section class="sec"><h2>Zo werkt het</h2><ol class="flow">{steps}</ol></section>')
    gal = ''.join(f'<figure><img src="/fotos/{f}" alt="{esc(c)}" loading="lazy"><figcaption>{esc(c)}</figcaption></figure>' for f, c in d['gallery'])
    ideal = ''.join(f'<span>{esc(x)}</span>' for x in d['ideal'])
    out.append(f'<section class="sec"><h2>Uit eerdere klussen</h2><div class="gal">{gal}</div><div class="ideal d-ideal">{ideal}</div></section>')
    if x.get('projecten'):
        import projecten
        pr = {p['slug']: p for p in projecten.PR}
        kaarten = ''.join(f'<a href="/projecten/{q}/"><figure><img src="/fotos/{pr[q]["hero"]}" alt="{esc(pr[q]["hero_alt"])}" loading="lazy"><figcaption>{esc(pr[q]["kort"])}</figcaption></figure></a>' for q in x['projecten'])
        out.append(f'<section class="sec"><div class="sec-head"><h2>Projecten</h2><a class="more-link" href="/projecten/">Alle projecten {ic("arrow")}</a></div><div class="gal">{kaarten}</div></section>')
    if d['rel']:
        cards = ''.join(f'''<a class="card" href="/verhuur/{P[r]['slug']}/"><div class="v"><img src="/verhuur/img/{P[r]['slug']}-600.jpg" width="600" height="600" alt="{esc(P[r]['h1'])}" loading="lazy"></div><div class="b"><small>{esc(P[r]['kind'])}</small><strong>{esc(P[r]['h1'])}</strong></div></a>''' for r in d['rel'])
        out.append(f'<section class="sec"><div class="sec-head"><h2>Apparatuur die we gebruiken</h2><a class="more-link" href="/verhuur/">Bekijk alle verhuur {ic("arrow")}</a></div><div class="rel">{cards}</div></section>')
    chips = ''.join(f'<span>{p}</span>' for p in PLAATSEN)
    out.append(f'''<section class="sec d-area"><div><h2>Door heel Nederland</h2><p class="desc">Het meeste werk doen we in Overijssel, Flevoland en Gelderland. Maar voor een goed feest of een productie rijden we net zo makkelijk naar de Randstad, Limburg of Zeeland.</p></div><div class="places">{chips}<span class="more">en verder</span></div></section>''')
    if x.get('lees'):
        li = ''.join(f'<li><a href="/blog/{u}/">{esc(t)}</a></li>' for u, t in x['lees'])
        out.append(f'<section class="sec d-lees"><h2>Lees ook</h2><ul>{li}</ul></section>')
    faqs = d['faq'] + x.get('faq', [])
    faq = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faqs)
    out.append(f'<section class="sec"><h2>Veelgestelde vragen</h2><div class="d-faq">{faq}</div></section>')
    offer = gen.offer_html(d['form'], '', d['kicker'], 'x')
    offer = re.sub(r'<div class="pick">.*?</div></div>', '', offer, flags=re.S)
    offer = offer.replace('{QTY}', '<input id="f-aantal" name="aantal" maxlength="60" placeholder="Bijv. 120 gasten">').replace('<label for="f-aantal">Aantal</label>', '<label for="f-aantal">Aantal gasten</label>')
    offer = offer.replace('data-art=""', 'data-art="aanvraag via uniteav.nl"').replace('Huren voor je evenement?', 'Vraag een offerte aan')
    offer = offer.replace('Laat weten wanneer en waar, dan krijg je een offerte op maat. Los of als complete set, met of zonder techniek.', 'Laat weten wanneer en waar, dan krijg je een offerte op maat. Je hoort snel van ons.')
    out.append(offer)
    out.append('</div>\n</main>')
    out.append('<div class="mbar"><a class="btn" href="#offerte">Offerte aanvragen</a><a class="btn ghost" href="tel:+31624418139" aria-label="Bellen">' + ic('phone') + '</a></div>')
    out.append(FOOT)
    out.append('<script src="/verhuur/assets/verhuur.js" defer></script>\n</body>\n</html>\n')
    dest = SITE / d['slug']; dest.mkdir(parents=True, exist_ok=True)
    (dest / 'index.html').write_text('\n'.join(out), encoding='utf-8')
    return url

if __name__ == '__main__':
    urls = [page(d) for d in D]
    sm = SITE / 'sitemap.xml'; t = sm.read_text()
    for u in urls:
        if u not in t:
            t = t.replace('</urlset>', f'  <url>\n    <loc>{u}</loc>\n    <lastmod>2026-12-07</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.9</priority>\n  </url>\n</urlset>')
    sm.write_text(t)
    print('\n'.join(urls))
