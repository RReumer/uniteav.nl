#!/usr/bin/env python3
"""Bouwt de verhuurcatalogus van uniteav.nl uit het catalogus-pakket (gegevens/*.json, fotos/, productbladen/).
Alles statisch: geen externe scripts, geen koppelingen naar SharePoint, foto's en pdf's zonder metadata."""
import json, html, re, sys, os, shutil
from pathlib import Path
from PIL import Image
from pypdf import PdfReader, PdfWriter

SRC = Path('/tmp/cat/in')
OUT = Path('/home/claude/site/verhuur')
BASE = 'https://uniteav.nl'

# Per product: bron, url, merk/omschrijving, model, categorie en wat erbij past.
CATS = [('licht','Licht'), ('geluid','Geluid'), ('dj','DJ'), ('rigging','Rigging'), ('kabels','Kabels & stroom'), ('overig','Overig')]
CATL = dict(CATS)
P = {
 'par': dict(inzet=[('hanze-gevel.jpg', 'Gevel van Hanze1898 in Kampen aangelicht', '/projecten/hanze1898-kampen/'), ('hanze-tent.jpg', 'Tent in kerstkleuren bij Hanze1898', '/projecten/hanze1898-kampen/'), ('hanze-spot.jpg', 'Accu Par tussen de beplanting', '/projecten/hanze1898-kampen/')], slug='accu-par-rgbwa-uv', brand='Homeilight HM-12', model='Accu Par 12×18W RGBWA+UV', h1='Accu Par RGBWA+UV', kind='Accu LED-par', cat='licht',
     foto='UAV-L-001 Accu Par.jpg', pdf='Productblad - Accu Par 12x18W RGBWA+UV.pdf',
     seo_desc='Accu LED-par huren in Kampen en omgeving. Draadloos, IP65 en RGBWA+UV: ideaal voor uplighting, podium en gevel. 16 stuks beschikbaar. Vraag een offerte aan bij UNITE AV.',
     rel=['tube', 'dmx', 'kabels', 'rigging']),
 'tube': dict(slug='accu-pixel-tube-360', brand='Draadloze LED-tube', model='Accu Pixel Tube 360°', h1='Accu Pixel Tube 360°', kind='LED-tube', cat='licht',
     foto='UAV-L-002 Accu Pixel Tube 360.jpg', pdf='Productblad - Accu Pixel Tube 360.pdf',
     seo_desc='Accu pixel tubes huren in Kampen en omgeving. Draadloze LED-tubes met 360° licht en pixeleffecten, staand of hangend. Set van 8 in flightcase. Offerte bij UNITE AV.',
     rel=['par', 'dmx', 'kabels', 'rigging']),
 'dmx': dict(slug='draadloze-dmx-set', brand='Draadloos DMX512', model='Draadloze DMX-set', h1='Draadloze DMX-set', kind='DMX-set', cat='licht',
     foto='UAV-L-003 Draadloze DMX-set.jpg', pdf='Productblad - Draadloze DMX-set.pdf',
     seo_desc='Draadloze DMX-set huren in Kampen en omgeving: 1 zender en 6 ontvangers met accu. Geen DMX-kabels meer door de zaal. Vraag een offerte aan bij UNITE AV.',
     rel=['par', 'tube', 'kabels', 'rigging']),
 'sub615': dict(slug='db-technologies-sub-615', brand='dB Technologies', model='Sub 615', h1='dB Technologies Sub 615', kind='Actieve subwoofer', cat='geluid',
     foto='UAV-G-001 Sub 615.jpg', pdf='Productblad - dB Technologies Sub 615.pdf',
     seo_desc='dB Technologies Sub 615 huren in Kampen en omgeving. Actieve 15" subwoofer met strak, diep laag en een M20-paal voor je tops. Vraag een offerte aan bij UNITE AV.',
     rel=['bhype12', 'djm750mk2', 'lucasnano', 'kabels']),
 'bhype12': dict(slug='db-technologies-b-hype-12', brand='dB Technologies', model='B-Hype 12', h1='dB Technologies B-Hype 12', kind='Actieve speaker', cat='geluid',
     foto='UAV-G-002 B-Hype 12.jpg', pdf='Productblad - dB Technologies B-Hype 12.pdf',
     seo_desc='dB Technologies B-Hype 12 huren in Kampen en omgeving. Lichte actieve 12" speaker voor statief, paal of als monitor. Vraag een offerte aan bij UNITE AV.',
     rel=['sub615', 'djm750mk2', 'lucasnano', 'kabels']),
 'lucasnano': dict(slug='hk-audio-lucas-nano-605-fx', brand='HK Audio', model='Lucas Nano 605 FX', h1='HK Audio Lucas Nano 605 FX', kind='Speakerset 2.1', cat='geluid',
     foto='UAV-G-003 Lucas Nano 605 FX.jpg', pdf='Productblad - HK Audio Lucas Nano 605 FX.pdf',
     seo_desc='HK Audio Lucas Nano 605 FX huren in Kampen en omgeving. Compacte 2.1-speakerset met mixer en Bluetooth, ideaal voor kleinere feesten en speeches. Offerte bij UNITE AV.',
     rel=['everse8', 'bhype12', 'sub615', 'par']),
 'everse8': dict(slug='electro-voice-everse-8', brand='Electro-Voice', model='Everse 8', h1='Electro-Voice Everse 8', kind='Accu speaker', cat='geluid',
     foto='UAV-G-004 Everse 8.jpg', pdf='Productblad - Electro-Voice Everse 8.pdf',
     seo_desc='Electro-Voice Everse 8 huren in Kampen en omgeving. Accu-speaker met Bluetooth, mixer en tot 12 uur speeltijd, ook voor buiten. 2 stuks als stereoset. Offerte bij UNITE AV.',
     rel=['lucasnano', 'bhype12', 'sub615', 'par']),
 'cdj2000nxs': dict(slug='pioneer-cdj-2000nxs', brand='Pioneer DJ', model='CDJ-2000NXS', h1='Pioneer CDJ-2000NXS', kind='DJ-speler', cat='dj',
     foto='UAV-D-001 CDJ-2000NXS.jpg', pdf='Productblad - Pioneer DJ CDJ-2000NXS.pdf',
     seo_desc='Pioneer CDJ-2000NXS huren in Kampen en omgeving. Clubstandaard DJ-speler: USB, SD en cd, Pro DJ Link en rekordbox. Vraag vrijblijvend een offerte aan bij UNITE AV.',
     rel=['djm750mk2', 'xdj1000mk2', 'bhype12', 'booth']),
 'xdj1000mk2': dict(slug='pioneer-xdj-1000mk2', brand='Pioneer DJ', model='XDJ-1000MK2', h1='Pioneer XDJ-1000MK2', kind='DJ-speler', cat='dj',
     foto='UAV-D-002 XDJ-1000MK2.jpg', pdf='Productblad - Pioneer DJ XDJ-1000MK2.pdf',
     seo_desc='Pioneer XDJ-1000MK2 huren in Kampen en omgeving. USB-multiplayer met touchscreen en clubindeling, licht en compact. Vraag een offerte aan bij UNITE AV.',
     rel=['djm750mk2', 'cdj2000nxs', 'bhype12', 'booth']),
 'djm750mk2': dict(slug='pioneer-djm-750mk2', brand='Pioneer DJ', model='DJM-750MK2', h1='Pioneer DJM-750MK2', kind='DJ-mixer', cat='dj',
     foto='UAV-D-003 DJM-750MK2.jpg', pdf='Productblad - Pioneer DJ DJM-750MK2.pdf',
     seo_desc='Pioneer DJM-750MK2 huren in Kampen en omgeving. 4-kanaals clubmixer met effecten en mic-sectie, past perfect bij CDJ en XDJ. Vraag een offerte aan bij UNITE AV.',
     rel=['cdj2000nxs', 'xdj1000mk2', 'bhype12', 'booth']),
 'booth': dict(datum='2026-12-09', slug='liteconsole-xprs-v2-dj-booth', brand='LiteConsole', model='XPRS V2 ALU', h1='LiteConsole XPRS V2 DJ-booth', kind='DJ-booth', cat='dj',
     foto='UAV-D-004 DJ-booth.jpg', pdf='Productblad - LiteConsole XPRS V2.pdf',
     seo_desc='DJ-booth huren in Kampen en omgeving: LiteConsole XPRS V2 in aluminium, binnen een paar minuten opgebouwd zonder gereedschap. Ruimte voor 2 spelers en een mixer. Offerte bij UNITE AV.',
     rel=['cdj2000nxs', 'djm750mk2', 'xdj1000mk2', 'tube']),
 'tussenpaal': dict(datum='2026-12-09', slug='speaker-tussenpaal-m20', brand='Innox', model='IVA 07 M20 Pro', h1='Speaker-tussenpaal M20', kind='Speakerpaal', cat='geluid',
     foto='UAV-T-001 Tussenpaal M20.jpg', pdf='Productblad - Speaker-tussenpaal M20.pdf', foto_noot='Afbeelding fabrikant',
     seo_desc='Speaker-tussenpaal M20 huren in Kampen en omgeving: Innox IVA 07 met luchtvering, om je top op de subwoofer te zetten. Max. 50 kg. Vraag een offerte aan bij UNITE AV.',
     rel=['sub615', 'bhype12', 'everse8', 'kabels']),
 'kabelbrug': dict(datum='2026-12-09', slug='kabelbrug-2-kanalen', brand='Kabelbescherming', model='Kabelbrug 2 kanalen', h1='Kabelbrug 2 kanalen', kind='Kabelbrug', cat='overig',
     foto='UAV-O-001 Kabelbrug.jpg', pdf='Productblad - Kabelbrug 2 kanalen.pdf',
     seo_desc='Kabelbrug huren in Kampen en omgeving: 2 kanalen met geel deksel, om kabels veilig over looproutes te leggen. 10 stuks beschikbaar. Vraag een offerte aan bij UNITE AV.',
     rel=['kabels', 'par', 'booth', 'bhype12']),
 'rigging': dict(datum='2026-12-09', slug='rigging-hijsband-harpsluiting', brand='Showtec', model='Hijsband en harpsluiting', h1='Rigging materiaal: hijsband en harpsluiting', kind='Rigging', cat='rigging',
     foto='UAV-R-002 en 003 Rigging.jpg', pdf='Productblad - Rigging.pdf', stock='4 hijsbanden en 4 harpsluitingen',
     seo_desc='Rigging materiaal en hijsmateriaal huren in Kampen en omgeving: zwarte hijsbanden 2 t en harpsluitingen 4,75 t om truss en licht veilig op te hangen. Offerte bij UNITE AV.',
     rel=['truss', 'windup', 'par', 'mhwash']),
 'kabels': dict(datum='2026-12-09', slug='kabels-powercon-true1', brand='powerCON TRUE1 · 2,5 mm²', model='Kabels powerCON TRUE1', h1='Kabels powerCON TRUE1', kind='Stroom- en combikabels', cat='kabels',
     foto='UAV-S Kabels powerCON.jpg', foto_noot='Afbeelding fabrikant', pdf='Productblad - Kabels powerCON TRUE1.pdf', stock='64 kabels op voorraad',
     seo_desc='powerCON TRUE1-stroomkabels en combikabels stroom + DMX huren in Kampen en omgeving. 2,5 mm², vaste lengtes van 1,5 tot 10 m. Vraag een offerte aan bij UNITE AV.',
     rel=['verdeler', 'flatpar', 'par', 'kabelbrug']),
 'verdeler': dict(datum='2026-12-09', slug='stroomverdeler-true1-4x-schuko', brand='powerCON TRUE1 in en uit', model='Stroomverdeler 4× schuko', h1='Stroomverdeler TRUE1 4× schuko', kind='Stroomverdeler', cat='kabels',
     foto='UAV-S-010 Stroomverdeler.jpg', foto_noot='Afbeelding fabrikant', pdf='Productblad - Stroomverdeler TRUE1 4x schuko.pdf',
     seo_desc='Stroomverdeler huren in Kampen en omgeving: powerCON TRUE1 in en uit om door te lussen, met 4 schuko-contacten met klep. 16 stuks. Vraag een offerte aan bij UNITE AV.',
     rel=['kabels', 'kabelbrug', 'booth', 'bhype12']),
 'flatpar': dict(slug='flat-par-7x18w-rgbwa-uv', brand='SHEHDS', model='LED Flat Par 7×18W', h1='Flat Par 7×18W RGBWA+UV', kind='LED-par', cat='licht',
     foto='UAV-L-004 Flat Par.jpg', foto_noot='Afbeelding fabrikant', pdf='Productblad - Flat Par 7x18W RGBWA+UV.pdf',
     seo_desc='LED-par huren in Kampen en omgeving: compacte Flat Par 7×18W RGBWA+UV voor uplighting, DJ-booth en podium binnen. 8 stuks. Vraag een offerte aan bij UNITE AV.',
     rel=['par', 'mhwash', 'blinder', 'kabels']),
 'mhwash': dict(slug='moving-head-wash-7x12w-rgbw', brand='SHEHDS', model='LED Moving Head Wash 7×12W', h1='Moving head wash 7×12W RGBW', kind='Moving head', cat='licht',
     foto='UAV-L-005 Moving Head Wash.jpg', foto_noot='Afbeelding fabrikant', pdf='Productblad - Moving Head Wash 7x12W RGBW.pdf',
     seo_desc='Moving head huren in Kampen en omgeving: compacte LED wash 7×12W RGBW met pan 540° en tilt 270°. DMX, automatisch of op de muziek. Offerte bij UNITE AV.',
     rel=['flatpar', 'blinder', 'tube', 'booth']),
 'blinder': dict(slug='cob-blinder-2x100w', brand='SHEHDS', model='2 Eyes LED COB Blinder', h1='COB blinder 2×100W warm/koud wit', kind='Blinder', cat='licht',
     foto='UAV-L-006 COB Blinder.jpg', foto_noot='Afbeelding fabrikant', pdf='Productblad - COB Blinder 2x100W.pdf',
     seo_desc='Blinder huren in Kampen en omgeving: COB blinder 2×100W in warm en koud wit, voor publieksverlichting en felle flitsen. DMX. Vraag een offerte aan bij UNITE AV.',
     rel=['mhwash', 'flatpar', 'par', 'rigging']),
 'truss': dict(datum='2026-12-09', slug='prolyte-x30d-driehoek-truss-2m', brand='Prolyte', model='X30D driehoek truss 2 m', h1='Prolyte X30D driehoek truss 2 m', kind='Driehoek truss', cat='rigging',
     foto='UAV-R-001 Truss X30D.jpg', foto_noot='Afbeelding fabrikant', pdf='Productblad - Prolyte X30D truss.pdf', stock='8 delen (16 m) beschikbaar',
     seo_title='Driehoek truss huren: Prolyte X30D 2 m – Kampen e.o. | UNITE AV',
     seo_desc='Driehoek truss huren in Kampen en omgeving: Prolyte X30D driehoek truss, 2 m per deel, 8 delen. Voor een lichtbrug boven de dansvloer of op wind-up statieven. Offerte bij UNITE AV.',
     rel=['windup', 'adapter', 'rigging', 'par']),
 'windup': dict(datum='2026-12-09', slug='duratruss-st-3800b-wind-up-statief', brand='DuraTruss', model='ST-3800B wind-up statief', h1='Wind-up statief 3,8 m', kind='Wind-up statief', cat='rigging',
     foto='UAV-T-002 Wind-up statief.jpg', foto_noot='Afbeelding fabrikant', pdf='Productblad - DuraTruss ST-3800B.pdf',
     seo_desc='Wind-up statief huren in Kampen en omgeving: DuraTruss ST-3800B tot 3,8 m en 80 kg, met truss-adapter. Samen met truss een lichtbrug zonder plafondpunten. Offerte bij UNITE AV.',
     rel=['truss', 'adapter', 'par', 'blinder']),
 'djstand': dict(datum='2026-12-09', slug='prodjuser-dj-stand', brand='ProDJuser', model='DJ Stand', h1='ProDJuser DJ-stand inklapbaar', kind='DJ-meubel', cat='dj',
     foto='UAV-D-005 DJ-stand.jpg', foto_noot='Afbeelding fabrikant', pdf='Productblad - ProDJuser DJ Stand.pdf',
     seo_desc='DJ-stand huren in Kampen en omgeving: ProDJuser opvouwbaar DJ-meubel met bovenblad van 137,5 cm voor mixer en twee spelers. Klapt plat in. Offerte bij UNITE AV.',
     rel=['xdj1000mk2', 'djm750mk2', 'booth', 'tube']),
 'statafel': dict(datum='2026-12-09', slug='statafel-inklapbaar-zwart', brand='Statafel', model='Statafel inklapbaar', h1='Statafel inklapbaar zwart', kind='Statafel', cat='overig',
     foto='UAV-O-002 Statafel.jpg', foto_noot='Afbeelding fabrikant', pdf='Productblad - Statafel inklapbaar zwart.pdf',
     seo_desc='Statafels huren in Kampen en omgeving: inklapbare zwarte statafel, draagkracht tot 75 kg. Handig voor borrels, verjaardagen en feesten. 4 stuks. Offerte bij UNITE AV.',
     rel=['everse8', 'par', 'tube', 'kabelbrug']),
 'adapter': dict(datum='2026-12-09', slug='truss-adapter-statief', brand='Truss-adapter', model='Truss-adapter voor statief', h1='Truss-adapter voor statief', kind='Truss-adapter', cat='rigging',
     foto='UAV-R-004 Truss-adapter.jpg', foto_noot='Afbeelding fabrikant', pdf='Productblad - Truss-adapter voor statief.pdf',
     seo_desc='Truss-adapter huren in Kampen en omgeving: verstelbare adapter om een truss op een wind-up statief te leggen. Samen een lichtbrug zonder plafondpunten. Offerte bij UNITE AV.',
     rel=['windup', 'truss', 'rigging', 'par']),
}
# Wel in het overzicht, geen eigen pagina
EXTRA = []

ICON = {
 'scherm': '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
 'jog': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4"/><circle cx="12" cy="12" r=".6"/>',
 'usb': '<path d="M12 3v14M9.5 5.5 12 3l2.5 2.5M7 9v3l5 3M17 8v3l-5 3"/><circle cx="12" cy="19" r="2"/>',
 'aansluiting': '<path d="M9 15l6-6M10.5 6.5l1.2-1.2a4 4 0 015.7 5.7l-1.2 1.2M13.5 17.5l-1.2 1.2a4 4 0 01-5.7-5.7l1.2-1.2"/>',
 'klok': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'gewicht': '<path d="M5.5 20h13l-2-10.5h-9z"/><circle cx="12" cy="6" r="2.2"/>',
 'speaker': '<rect x="6" y="3" width="12" height="18" rx="2"/><circle cx="12" cy="14.5" r="3.5"/><circle cx="12" cy="7.5" r="1.2"/>',
 'bliksem': '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
 'golf': '<path d="M2 12c2-5 4-5 6 0s4 5 6 0 4-5 6 0"/>',
 'db': '<path d="M4 18V12M8 18V8M12 18V4M16 18V9M20 18v-4"/>',
 'paal': '<path d="M12 3v18M8 21h8M9.5 7h5"/>',
 'mixer': '<path d="M6 4v16M12 4v16M18 4v16"/><rect x="4" y="13" width="4" height="3" rx="1"/><rect x="10" y="7" width="4" height="3" rx="1"/><rect x="16" y="15" width="4" height="3" rx="1"/>',
 'kleur': '<circle cx="9" cy="10" r="5"/><circle cx="15" cy="10" r="5"/><circle cx="12" cy="15" r="5"/>',
 'led': '<circle cx="12" cy="12" r="4"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M5 19l2-2M17 7l2-2"/>',
 'druppel': '<path d="M12 3s6 6.8 6 11a6 6 0 01-12 0c0-4.2 6-11 6-11z"/>',
 'accu': '<rect x="3" y="7" width="16" height="10" rx="2"/><path d="M21 10.5v3M7 10v4M11 10v4"/>',
 'dmx': '<circle cx="12" cy="12" r="9"/><circle cx="8" cy="10" r=".8"/><circle cx="16" cy="10" r=".8"/><circle cx="12" cy="8" r=".8"/><circle cx="9.5" cy="15" r=".8"/><circle cx="14.5" cy="15" r=".8"/>',
 'draadloos': '<path d="M4.5 10a11 11 0 0115 0M7.5 13.5a6.5 6.5 0 019 0"/><circle cx="12" cy="17.5" r="1.3"/>',
 'pixel': '<rect x="9" y="2" width="6" height="20" rx="3"/><path d="M9 7h6M9 12h6M9 17h6"/>',
 'booth': '<path d="M3 9h18v11H3zM3 9l2-4h14l2 4"/>',
 'haak': '<path d="M12 3v6M12 9a5 5 0 105 5"/>',
 'check': '<path d="M5 12.5l4.2 4.2L19 7"/>',
 'download': '<path d="M12 3v12M7 10l5 5 5-5M4 20h16"/>',
 'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 'phone': '<path d="M5 3h4l2 5-2.5 1.5a11 11 0 006 6L16 13l5 2v4a2 2 0 01-2 2A16 16 0 013 5a2 2 0 012-2z"/>',
 'truck': '<path d="M3 6h11v10H3zM14 9h4l3 3v4h-7"/><circle cx="7" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>',
 'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
}
def ic(name, cls='ic'):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICON.get(name, ICON["check"])}</svg>'

def safe(s):
    """Escape alles, sta alleen <small> toe."""
    t = html.escape(str(s), quote=True)
    return re.sub(r'&lt;(/?)small&gt;', r'<\1small>', t)
def plain(s):
    return re.sub(r'<[^>]+>', '', str(s)).replace('  ', ' ').strip()
def attr(s):
    return html.escape(plain(s), quote=True)

def load(key):
    return json.load(open(SRC / 'gegevens' / f'{key}.json'))

FOOT = '''<footer>
  <div class="wrap">
    <div class="foot">
      <div>
        <img src="/logo-wit.svg" alt="UNITE AV, licht, geluid, techniek" width="210" height="46">
        <p>Licht, geluid en DJ voor bruiloften, feesten en bedrijfsevents. Drive-in shows, verhuur van licht en geluid en een technicus voor theater en producties. Vanuit Kampen, door heel Nederland.</p>
      </div>
      <div><h4>Verhuur</h4><ul><li><a href="/verhuur/#licht">Licht</a></li><li><a href="/verhuur/#geluid">Geluid</a></li><li><a href="/verhuur/#dj">DJ</a></li><li><a href="/verhuur/#rigging">Rigging</a></li><li><a href="/verhuur/#kabels">Kabels &amp; stroom</a></li><li><a href="/verhuur/#overig">Overig</a></li></ul></div>
      <div><h4>Diensten</h4><ul><li><a href="/dj/">DJ boeken</a></li><li><a href="/dj/2-sides/">DJ-duo 2 SIDES</a></li><li><a href="/dj/partyrush/">DJ-duo PartyRush</a></li><li><a href="/drive-in-show/">DJ en drive-in show</a></li><li><a href="/bruiloft-dj/">DJ voor je bruiloft</a></li><li><a href="/bedrijfsevent/">Techniek voor events</a></li><li><a href="/technicus-inhuren/">Technicus inhuren</a></li><li><a href="/licht-en-geluid-huren-kampen/">Licht en geluid in Kampen</a></li><li><a href="/dj-licht-geluid-ijsselmuiden/">DJ, licht en geluid in IJsselmuiden</a></li><li><a href="/projecten/">Projecten</a></li><li><a href="/blog/">Tips en blog</a></li></ul></div>
      <div><h4>Contact</h4><ul><li><a href="tel:+31624418139">06 2441 8139</a></li><li><a href="mailto:info@uniteav.nl">info@uniteav.nl</a></li><li>Kampen, Overijssel</li><li>KvK 75213974</li></ul></div>
    </div>
    <div class="foot-bottom"><span>&copy; <span id="year">2026</span> UNITE AV</span><span>Specificaties onder voorbehoud</span></div>
  </div>
</footer>'''

def make_images(slug, foto):
    d = OUT / 'img'; d.mkdir(parents=True, exist_ok=True)
    if (d / f'{slug}.jpg').exists(): return
    im = Image.open(SRC / 'fotos' / foto).convert('RGB')   # opnieuw opslaan = geen metadata
    for w, suf in [(1200, ''), (600, '-600'), (160, '-160')]:
        (im if w == 1200 else im.resize((w, w), Image.LANCZOS)).save(d / f"{slug}{suf}.jpg", 'JPEG', quality=86, optimize=True, progressive=True)

def make_pdf(key):
    p = P[key]; d = OUT / 'productbladen'; d.mkdir(parents=True, exist_ok=True)
    r = PdfReader(SRC / 'productbladen' / p['pdf']); w = PdfWriter()
    for pg in r.pages: w.add_page(pg)
    w.add_metadata({'/Title': f"{p['h1']} – Productblad UNITE AV", '/Author': 'UNITE AV'})
    out = d / f"{p['slug']}.pdf"
    with open(out, 'wb') as f: w.write(f)
    return out.stat().st_size

NAV = '''<a class="skip" href="#inhoud">Naar de inhoud</a>
<header class="nav" id="nav">
  <div class="wrap">
    <a href="/" class="nav-logo" aria-label="UNITE AV, naar de homepage"><img src="/logo-zwart-kort.svg" alt="UNITE AV" width="148" height="24"></a>
    <button class="menu" id="menuBtn" aria-expanded="false" aria-controls="menuList">Menu</button>
    <ul id="menuList">
      <li><a href="/#diensten">Diensten</a></li>
      <li><a href="/verhuur/"{cur}>Verhuur</a></li>
      <li><a href="/dj/">DJ boeken</a></li>
      <li><a href="/projecten/">Projecten</a></li>
      <li><a href="/#werkgebied">Werkgebied</a></li>
      <li><a href="/#over">Over</a></li>
      <li><a href="#offerte" class="btn">Offerte aanvragen</a></li>
    </ul>
  </div>
</header>'''

def head(title, desc, url, ogtitle, img, ogtype='product', preload=None, ld=None):
    pre = ''
    if preload:
        pre = f'<link rel="preload" as="image" href="{preload}" imagesrcset="{preload[:-4]}-600.jpg 600w, {preload} 1200w" imagesizes="(max-width: 900px) 100vw, 600px">\n'
    ldt = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace("</", "<\\\\/")}</script>\n' if ld else ''
    return f'''<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; connect-src 'none'; object-src 'none'; base-uri 'self'; form-action 'none'; upgrade-insecure-requests">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{html.escape(title)}</title>
<meta name="description" content="{attr(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#F2F3F5">
<meta property="og:type" content="{ogtype}">
<meta property="og:locale" content="nl_NL">
<meta property="og:site_name" content="UNITE AV">
<meta property="og:title" content="{attr(ogtitle)}">
<meta property="og:description" content="{attr(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
{pre}<link rel="stylesheet" href="/verhuur/assets/verhuur.css">
{ldt}</head>
'''

def block_html(b):
    t = b.get('type')
    if t == 'stappen':
        return f'<div class="blk"><h3>{safe(b["titel"])}</h3><ol class="steps">' + ''.join(f'<li>{safe(s)}</li>' for s in b['items']) + '</ol></div>'
    if t == 'tip':
        return f'<aside class="blk tip"><h3>{safe(b["titel"])}</h3>' + ''.join(f'<p>{safe(s)}</p>' for s in b['items']) + '</aside>'
    if t == 'tabel':
        kop = ''.join(f'<th scope="col">{safe(k)}</th>' for k in b['kop'])
        rows = ''.join('<tr>' + ''.join(f'<td>{safe(c) if c else "<span class=\'dash\'>–</span>"}</td>' for c in r) + '</tr>' for r in b['rijen'])
        noot = f'<p class="noot">{safe(b["noot"])}</p>' if b.get('noot') else ''
        return f'<div class="blk wide"><h3>{safe(b["titel"])}</h3><div class="tscroll" tabindex="0" role="region" aria-label="{attr(b["titel"])}"><table class="grid"><thead><tr>{kop}</tr></thead><tbody>{rows}</tbody></table></div>{noot}</div>'
    return ''

def card(slug, img, h1, kind, cat, keys='', href=True, art='', extra_txt=''):
    tag = 'a' if href else 'div'
    hattr = f' href="/verhuur/{slug}/"' if href else ''
    more = '<span class="go">Bekijk' + ic('arrow') + '</span>' if href else '<span class="go muted">Op aanvraag</span>'
    txt = f'<p class="ct">{html.escape(extra_txt)}</p>' if extra_txt else ''
    return (f'<article class="item" data-cat="{cat}" data-name="{attr(h1)}" data-art="{attr(art)}">'
            f'<{tag} class="card"{hattr}><div class="v"><img src="/verhuur/img/{img}-600.jpg" width="600" height="600" alt="{attr(h1)}" loading="lazy"></div>'
            f'<div class="b"><small>{html.escape(kind)}</small><strong>{html.escape(h1)}</strong>{keys}{txt}{more}</div></{tag}>'
            f'<button class="add" type="button" aria-pressed="false" aria-label="{attr(h1)} op mijn lijst zetten"><span class="plus" aria-hidden="true"></span><span class="lbl">Op mijn lijst</span></button></article>')

def product_page(key):
    d = load(key); p = P[key]
    url = f"{BASE}/verhuur/{p['slug']}/"
    imgrel = f"/verhuur/img/{p['slug']}.jpg"; imgrel600 = f"/verhuur/img/{p['slug']}-600.jpg"
    make_images(p['slug'], p['foto'])
    pdf_kb = round(make_pdf(key) / 1024) if p.get('pdf') else 0
    title = p.get('seo_title') or f"{p['h1']} huren – Kampen e.o. | UNITE AV"
    desc = p['seo_desc']
    aantal = d.get('aantal')
    stock = p.get('stock') or (f"{aantal} {'stuk' if aantal == 1 else 'stuks'} beschikbaar" if aantal else '')
    noot = p.get('foto_noot') or d.get('foto_noot')
    cat = p['cat']; catl = CATL[cat]

    ld = [{
        '@context': 'https://schema.org', '@type': 'Service', 'name': p['h1'] + ' huren', 'serviceType': 'Verhuur ' + p['kind'].lower(),
        'category': plain(d['categorie']), 'image': [BASE + imgrel], 'description': plain(d['beschrijving']), 'url': url,
        'provider': {'@id': BASE + '/#bedrijf'},
        'areaServed': [{'@type': 'City', 'name': n} for n in ('Kampen', 'IJsselmuiden', 'Zwolle')],
        'isRelatedTo': [{'@type': 'Service', 'name': P[r]['h1'] + ' huren', 'url': f"{BASE}/verhuur/{P[r]['slug']}/"} for r in p['rel'] if r in P]
    }, {
        '@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': BASE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Verhuur', 'item': BASE + '/verhuur/'},
            {'@type': 'ListItem', 'position': 3, 'name': catl, 'item': f"{BASE}/verhuur/#{cat}"},
            {'@type': 'ListItem', 'position': 4, 'name': p['h1'], 'item': url}]
    }]

    out = [head(title, desc, url, f"{p['h1']} huren | UNITE AV", BASE + imgrel, preload=imgrel, ld=ld)]
    out.append('<body>\n' + NAV.replace('{cur}', ''))
    out.append('<main id="inhoud">\n<div class="wrap">')
    out.append(f'''<nav class="crumbs" aria-label="Kruimelpad"><ol>
  <li><a href="/">Home</a></li><li><a href="/verhuur/">Verhuur</a></li><li><a href="/verhuur/#{cat}">{html.escape(catl)}</a></li><li aria-current="page">{html.escape(p['model'])}</li></ol></nav>''')

    chips = ''.join(f'<span class="chip">{safe(l)}</span>' for l in d.get('labels', [])[1:])
    tags = ''
    if stock: tags += f'<span class="stock">{html.escape(stock)}</span>'
    tags += f'<span>Art. {html.escape(d["artikelnummer"])}</span>'
    if noot: tags += f'<span>{html.escape(noot)}</span>'
    h1 = f'<span class="brand">{html.escape(p["brand"])}</span>'
    h1 += f'<span class="nw">{html.escape(p["model"])}</span>' if len(p['model']) < 16 else html.escape(p['model'])
    dl = f'<a class="btn ghost" href="/verhuur/productbladen/{p["slug"]}.pdf" download>{ic("download")}Download productblad</a>' if pdf_kb else ''
    dl_li = f'<li>{ic("download")}Productblad als PDF ({pdf_kb} kB), handig om door te sturen</li>' if pdf_kb else ''
    out.append(f'''<section class="p-top">
  <div class="vitrine">
    <img src="{imgrel}" srcset="{imgrel600} 600w, {imgrel} 1200w" sizes="(max-width: 900px) 100vw, 600px" width="1200" height="1200" alt="{attr(p['h1'])}, {attr(p['kind']).lower()} te huur bij UNITE AV" fetchpriority="high">
    <div class="tag">{tags}</div>
  </div>
  <div class="p-info">
    <div class="chips"><span class="chip cat">{html.escape(catl)}</span>{chips}</div>
    <h1>{h1}</h1>
    <p class="sub">{html.escape(p['kind'])} huren · Kampen e.o.</p>
    <p class="desc">{safe(d['beschrijving'])}</p>
    <div class="cta">
      <a class="btn" href="#offerte">Offerte aanvragen</a>
      {dl}
    </div>
    <ul class="assure">
      <li>{ic('check')}Vrijblijvende offerte, je hoort snel van ons</li>
      <li>{ic('truck')}Ophalen in Kampen, of laten bezorgen en opbouwen</li>
      <li>{ic('check')}Getest en schoon, klaar voor gebruik</li>
      {dl_li}
    </ul>
  </div>
</section>''')

    keys = ''.join(f'<div class="key">{ic(k.get("icoon"))}<strong>{safe(k["waarde"])}</strong><span>{safe(k["label"])}</span></div>' for k in d['kerncijfers'])
    out.append(f'<section class="keys k{len(d["kerncijfers"])}" aria-label="Kerncijfers">{keys}</section>')

    rows = ''.join(f'<tr><th scope="row">{safe(a)}</th><td>{safe(b)}</td></tr>' for a, b in d['specs'])
    tech = ''.join(f'<tr><th scope="row">{safe(a)}</th><td>{safe(b)}</td></tr>' for a, b in d.get('specs_techniek', []))
    side = []
    if d.get('toepassingen'):
        side.append('<div class="block"><h3>Ideaal voor</h3><div class="ideal">' + ''.join(f'<span>{safe(t)}</span>' for t in d['toepassingen']) + '</div></div>')
    if d.get('kleuren'):
        side.append('<div class="block"><h3>Kleuren</h3><ul class="swatches">' + ''.join(
            f'<li><span class="sw sw-{re.sub("[^a-z]", "", k["naam"].lower())}"></span>{html.escape(k["naam"])}</li>' for k in d['kleuren']) + '</ul></div>')
    if d.get('besturing_klant'):
        side.append('<div class="block"><h3>Zo werkt het</h3><ul class="ticks">' + ''.join(f'<li><span>{safe(t)}</span></li>' for t in d['besturing_klant']) + '</ul></div>')
    if d.get('inbegrepen'):
        side.append('<div class="block"><h3>Inbegrepen</h3><ul class="ticks">' + ''.join(f'<li><span>{safe(t)}</span></li>' for t in d['inbegrepen']) + '</ul></div>')
    more = f'<details class="more"><summary>Alle technische gegevens</summary><table class="specs"><tbody>{tech}</tbody></table></details>' if tech else ''
    out.append(f'''<section class="sec two" id="specs">
  <div>
    <h2>Specificaties</h2>
    <table class="specs"><tbody>{rows}</tbody></table>
    {more}
  </div>
  <div class="side">{''.join(side)}</div>
</section>''')

    blocks = d.get('specs_blokken', [])
    if blocks:
        bl = ''.join(block_html(b) for b in blocks)
        out.append(f'<section class="sec" id="gebruik"><h2>Handig om te weten</h2><div class="blocks">{bl}</div></section>')

    rel = [r for r in p['rel'] if r in P]
    if rel:
        cards = []
        for r in rel:
            q = P[r]; make_images(q['slug'], q['foto'])
            cards.append(f'''<a class="card" href="/verhuur/{q['slug']}/"><div class="v"><img src="/verhuur/img/{q['slug']}-600.jpg" width="600" height="600" alt="{attr(q['h1'])}" loading="lazy"></div><div class="b"><small>{html.escape(q['kind'])}</small><strong>{html.escape(q['h1'])}</strong></div></a>''')
        if p.get('inzet'):
            gi = ''.join(f'<a href="{l}"><figure><img src="/fotos/{f}" alt="{html.escape(c)}" loading="lazy"><figcaption>{html.escape(c)}</figcaption></figure></a>' for f, c, l in p['inzet'])
            out.append(f'<section class="sec" id="inzet"><h2>In gebruik</h2><div class="gal">{gi}</div></section>')
        out.append(f'<section class="sec" id="combineer"><h2>Maak de set compleet</h2><div class="rel">{"".join(cards)}</div></section>')

    if aantal:
        qty = f'<select id="f-aantal" name="aantal">' + ''.join(f'<option{" selected" if i == 1 else ""}>{i}</option>' for i in range(1, aantal + 1)) + '</select>'
    else:
        qty = '<input id="f-aantal" name="aantal" maxlength="60" placeholder="Bijv. 4 stuks of welke lengtes">'
    out.append(offer_html(p['h1'], d['artikelnummer'], p['kind'], p['slug']).replace('{QTY}', qty))
    out.append('</div>\n</main>')
    mdl = f'''<a class="btn ghost" href="/verhuur/productbladen/{p['slug']}.pdf" download aria-label="Download productblad">{ic('download')}</a>''' if pdf_kb else ''
    out.append(f'''<div class="mbar"><a class="btn" href="#offerte">Offerte aanvragen</a>{mdl}</div>''')
    out.append(FOOT)
    out.append('<script src="/verhuur/assets/verhuur.js" defer></script>\n</body>\n</html>\n')
    dest = OUT / p['slug']; dest.mkdir(parents=True, exist_ok=True)
    (dest / 'index.html').write_text('\n'.join(out), encoding='utf-8')
    return url

def offer_html(name, art, kind, slug):
    return f'''<section class="offer" id="offerte" aria-labelledby="offerte-titel">
  <div>
    <h2 id="offerte-titel">Huren voor je evenement?</h2>
    <p class="lead">Laat weten wanneer en waar, dan krijg je een offerte op maat. Los of als complete set, met of zonder techniek.</p>
    <div class="pick"><img src="/verhuur/img/{slug}-160.jpg" width="72" height="72" alt=""><div><strong>{html.escape(name)}</strong><span>{html.escape(kind)} · Art. {html.escape(art)}</span></div></div>
    <div class="direct">
      <a href="tel:+31624418139">{ic('phone')}06 2441 8139 · bellen of WhatsApp</a>
      <a href="mailto:info@uniteav.nl">{ic('mail')}info@uniteav.nl</a>
    </div>
  </div>
  <form class="form" id="quoteForm" data-product="{attr(name)}" data-art="{attr(art)}" novalidate>
    <div><label for="f-aantal">Aantal</label>{{QTY}}</div>
    <div><label for="f-datum">Datum</label><input id="f-datum" name="datum" type="date"></div>
    <div><label for="f-naam">Naam</label><input id="f-naam" name="naam" required autocomplete="name" maxlength="80"></div>
    <div><label for="f-tel">Telefoon</label><input id="f-tel" name="telefoon" type="tel" autocomplete="tel" maxlength="20"></div>
    <div class="full"><label for="f-plaats">Plaats en soort event</label><input id="f-plaats" name="plaats" placeholder="Bijv. bruiloft in Kampen" maxlength="120"></div>
    <div class="full"><label for="f-bericht">Vertel meer</label><textarea id="f-bericht" name="bericht" maxlength="2000" placeholder="Wat wil je er nog bij? Bijvoorbeeld speakers, licht of opbouw."></textarea></div>
    <div class="full"><button class="btn" type="submit">Aanvraag versturen</button></div>
    <p class="note full">Je mailprogramma opent met je aanvraag al ingevuld. Er wordt niets opgeslagen.</p>
  </form>
</section>'''

def overview():
    url = f'{BASE}/verhuur/'
    items = []
    for cat, label in CATS:
        for k, p in P.items():
            if p['cat'] != cat: continue
            d = load(k)
            kc = d['kerncijfers'][:2]
            keys = '<span class="kc">' + ' · '.join(plain(x['waarde']) for x in kc) + '</span>'
            items.append(card(p['slug'], p['slug'], p['h1'], p['kind'], cat, keys, True, d['artikelnummer']))
        for e in EXTRA:
            if e['cat'] != cat: continue
            make_images(e['slug'], e['foto'])
            items.append(card(e['slug'], e['slug'], e['h1'], e['kind'], cat, '', False, e['art'], e['tekst']))
    n = len(items)
    counts = {c: sum(1 for k in P if P[k]['cat'] == c) + sum(1 for e in EXTRA if e['cat'] == c) for c, _ in CATS}
    filt = f'<button type="button" class="f" data-f="alles" aria-pressed="true">Alles <span>{n}</span></button>' + ''.join(
        f'<button type="button" class="f" data-f="{c}" aria-pressed="false">{html.escape(l)} <span>{counts[c]}</span></button>' for c, l in CATS)
    ld = {'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Licht, geluid en DJ huren', 'url': url,
          'mainEntity': {'@type': 'ItemList', 'itemListElement': [
              {'@type': 'ListItem', 'position': i + 1, 'url': f"{BASE}/verhuur/{p['slug']}/", 'name': p['h1']} for i, p in enumerate(P.values())]}}
    desc = 'Licht, geluid en DJ-apparatuur huren in Kampen en omgeving: accu pars, pixel tubes, actieve speakers, Pioneer CDJ, XDJ en DJM, rigging en kabels. Vraag een offerte aan.'
    out = [head('Licht, geluid en DJ huren – Kampen e.o. | UNITE AV', desc, url, 'Verhuur licht, geluid en DJ | UNITE AV', f'{BASE}/verhuur/img/pioneer-cdj-2000nxs.jpg', ogtype='website', ld=ld)]
    out.append('<body class="cat-page">\n' + NAV.replace('{cur}', ' aria-current="page"'))
    out.append('<main id="inhoud">\n<div class="wrap">')
    out.append('<nav class="crumbs" aria-label="Kruimelpad"><ol><li><a href="/">Home</a></li><li aria-current="page">Verhuur</li></ol></nav>')
    out.append(f'''<section class="c-hero">
  <div>
    <h1>Licht, geluid en <span class="nw">DJ huren</span></h1>
    <p class="desc">Professionele apparatuur die we zelf gebruiken: getest, schoon en klaar voor gebruik. Huur los of als complete set, ophalen in Kampen of laten bezorgen en opbouwen.</p>
  </div>
  <ul class="c-facts">
    <li><strong>{len(P) + len(EXTRA)}</strong><span>soorten apparatuur</span></li>
    <li><strong>130+</strong><span>stuks op voorraad</span></li>
    <li><strong>{ic('download')}</strong><span>productblad per product</span></li>
  </ul>
</section>
<div class="filters" role="toolbar" aria-label="Filter op categorie">{filt}</div>
<p class="sr" id="fstatus" aria-live="polite"></p>
<section class="catalog" id="catalogus" aria-label="Apparatuur">{''.join(items)}</section>
<p class="c-note">Geen prijzen online: elke klus is anders. Zet producten op je lijst en vraag in één keer een offerte aan.</p>''')
    out.append(f'''<section class="offer" id="offerte" aria-labelledby="offerte-titel">
  <div>
    <h2 id="offerte-titel">Stel je set samen</h2>
    <p class="lead">Kies hierboven wat je nodig hebt met <strong>Op mijn lijst</strong>. Liever alles geregeld? Vraag dan naar een complete drive-in show met DJ.</p>
    <ul class="mylist" id="myList" aria-live="polite"><li class="empty">Nog niets op je lijst.</li></ul>
    <div class="direct">
      <a href="tel:+31624418139">{ic('phone')}06 2441 8139 · bellen of WhatsApp</a>
      <a href="mailto:info@uniteav.nl">{ic('mail')}info@uniteav.nl</a>
    </div>
  </div>
  <form class="form" id="quoteForm" data-product="Verhuur" data-art="" data-list="1" novalidate>
    <div><label for="f-datum">Datum</label><input id="f-datum" name="datum" type="date"></div>
    <div><label for="f-tel">Telefoon</label><input id="f-tel" name="telefoon" type="tel" autocomplete="tel" maxlength="20"></div>
    <div class="full"><label for="f-naam">Naam</label><input id="f-naam" name="naam" required autocomplete="name" maxlength="80"></div>
    <div class="full"><label for="f-plaats">Plaats en soort event</label><input id="f-plaats" name="plaats" placeholder="Bijv. bruiloft in Kampen" maxlength="120"></div>
    <div class="full"><label for="f-bericht">Vertel meer</label><textarea id="f-bericht" name="bericht" maxlength="2000" placeholder="Aantallen, tijden, binnen of buiten, opbouw nodig?"></textarea></div>
    <div class="full"><button class="btn" type="submit">Aanvraag versturen</button></div>
    <p class="note full">Je mailprogramma opent met je lijst en aanvraag al ingevuld. Er wordt niets opgeslagen.</p>
  </form>
</section>''')
    out.append('</div>\n</main>')
    out.append('<a class="listbtn" id="listBtn" href="#offerte" hidden><span class="n" id="listN">0</span> op je lijst · Offerte aanvragen</a>')
    out.append(FOOT)
    out.append('<script src="/verhuur/assets/verhuur.js" defer></script>\n</body>\n</html>\n')
    (OUT / 'index.html').write_text('\n'.join(out), encoding='utf-8')
    return url

def sitemap(urls):
    sm = Path('/home/claude/site/sitemap.xml')
    datum = {f"{BASE}/verhuur/{p['slug']}/": p.get('datum', '2026-12-05') for p in P.values()}
    body = '\n'.join(f'  <url>\n    <loc>{u}</loc>\n    <lastmod>{datum.get(u, "2026-12-05")}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>{pr}</priority>\n  </url>' for u, pr in urls)
    sm.write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}\n</urlset>\n', encoding='utf-8')

if __name__ == '__main__':
    shutil.rmtree(OUT / 'img', ignore_errors=True)
    urls = [(f'{BASE}/', '1.0')]
    urls.append((overview(), '0.9'))
    for k in P:
        urls.append((product_page(k), '0.8'))
    sitemap(urls)
    print('\n'.join(u for u, _ in urls))
