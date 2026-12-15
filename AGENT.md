# Wekelijkse blogagent uniteav.nl

Deze branch (`bouw`) bevat de bouwscripts voor het blog van uniteav.nl. De website zelf staat op branch `main` (GitHub Pages). Hier staat nooit iets gevoeligs: geen wachtwoorden, geen SharePoint-links, geen adres, geen prijzen.

## Mappen
- `blog/*.json`: één bestand per artikel. `status` is `concept`, `goedgekeurd` of `live`. Alleen `live` komt op de site.
- `blog.py`: bouwt /blog/, de artikelen en de sitemap. Doelmap via env `UAV_SITE` (een checkout van `main`).
- `publiceer.py <main-checkout>`: zet `goedgekeurd` → `live` met de datum van vandaag en bouwt opnieuw.
- `projecten.py`: bouwt /projecten/ en de projectpagina's (eigen klussen). Draai na blog.py, voegt zijn URL's toe aan de sitemap.
- `gen.py`, `dienst.py`: bouwen de verhuur- en dienstpagina's (niet nodig voor de blog; `blog.py` gebruikt alleen de functies uit `gen.py`).

## Voorbereiden (elke run)
```bash
cd /home/claude
git clone --depth 1 https://github.com/RReumer/uniteav.nl site
git clone --depth 1 -b bouw https://github.com/RReumer/uniteav.nl bouw
pip install pillow pypdf --break-system-packages -q   # gen.py importeert deze
```

## Taak 1: concept schrijven (maandag 19:00)
1. Lees alle `blog/*.json`, zodat je geen onderwerp herhaalt.
2. Kies het eerste onderwerp uit de lijst hieronder dat nog niet bestaat. Is de lijst op, kies dan zelf een vraag die klanten van een licht- en geluidverhuurder in de regio Kampen echt stellen.
3. Schrijf `blog/<slug>.json` met `"status": "concept"` (zie het schema hieronder). Lees voor producten de echte productpagina's in `site/verhuur/<slug>/index.html`, zodat specs kloppen. Verzin niets.
4. Controleer: `UAV_SITE=/tmp/test python3 blog.py` op een kopie van `site` (status tijdelijk op live), bekijk de HTML, en zet de status terug op `concept`.
5. Commit naar `bouw` ("Blogconcept: <titel>") en push.
6. Stuur Remco een pushmelding: "Nieuw blogconcept klaar: <titel>. Open dit gesprek om het te lezen en goed te keuren."
7. Zet in het gesprek het hele artikel leesbaar neer (titel, intro, tussenkoppen, tekst, FAQ, gelinkte producten) en vraag: akkoord, of wat moet er anders?
8. Bij wijzigingen: pas de JSON aan, commit, push, en laat de nieuwe versie zien.
9. Bij akkoord: zet `"status": "goedgekeurd"`, commit en push naar `bouw`. Is het al dinsdag 10:00 of later (Europe/Amsterdam), voer dan meteen Taak 2 uit.

## Taak 2: publiceren (dinsdag 10:00)
1. `python3 bouw/publiceer.py site`. Print het niets, dan is er niets goedgekeurd: stuur Remco een pushmelding dat het concept nog op zijn akkoord wacht, en stop.
2. Commit in `site` ("Blog: <titel>") en push naar `main`. Commit de gewijzigde JSON in `bouw` en push.
3. Wacht ±1 minuut en controleer dat https://uniteav.nl/blog/<slug>/ bereikbaar is (via GitHub API of de browser als die er is).
4. Werk het Excel-bestand "Website-overzicht" in SharePoint bij (locatie staat in de taakprompt, niet in deze repo): haal het op met de Microsoft 365-connector (read_resource met `?as=file`), voeg met openpyxl een rij toe onderaan de tabel `Paginas` (Soort "Blog", titel, link, datum, Google "Via sitemap"), vergroot het bereik van de tabel met één rij, en upload het terug met `conflictBehavior: replace`.
5. Pushmelding: "Live: <titel> – https://uniteav.nl/blog/<slug>/".

Commits eindigen met:
```
Co-Authored-By: Claude <noreply@anthropic.com>
```

## Schrijfregels
- Nederlands, in Remco's stijl: kort, zakelijk, concreet en vriendelijk. Je-vorm. Geen marketingtaal of superlatieven.
- Open met een herkenbaar moment (bijv. "Het is zaterdagavond…"), daarna meteen de kern.
- 600 tot 900 woorden. Tussenkoppen genummerd als het een lijst van punten is.
- **Nooit:** prijzen of bedragen, het adres (alleen "Kampen, Overijssel"), namen van klanten of locaties waar Remco werkt (geen theaters of zalen bij naam), verzonnen specs, foto's van internet.
- Microfoons: UNITE AV heeft alleen bedrade microfoons. Schrijf nooit "draadloze microfoon".
- Link naar producten met `[label](/verhuur/<slug>/)` en naar diensten (`/drive-in-show/`, `/bruiloft-dj/`, `/bedrijfsevent/`, `/technicus-inhuren/`, `/licht-en-geluid-huren-kampen/`). Alleen producten uit de lijst hieronder.
- 2 of 3 FAQ-vragen die mensen echt googelen.

## Interne links
Verwijs waar het past naar een projectpagina, bijv. [Hanze1898 in Kampen](/projecten/hanze1898-kampen/) bij licht buiten of in een tent.

## Onderwerpen (in deze volgorde)
1. Drive-in show of DJ: wat is het verschil en wat past bij jouw feest?
2. Stroom in een schuur of tent: waar let je op?
3. Welke DJ-set kies je: CDJ, XDJ of een complete DJ booth?
4. Wat bepaalt de kosten van licht en geluid huren? (geen bedragen)
5. Hoe ver vooraf boek je licht, geluid of een DJ?

## Schema artikel-JSON
```json
{
 "slug": "kebab-case", "status": "concept", "datum": "JJJJ-MM-DD", "leestijd": 4,
 "categorie": "Eén woord, bijv. Bruiloft", "kort": "Korte naam voor kruimelpad",
 "title": "Titel | UNITE AV", "desc": "Metabeschrijving, 140-160 tekens",
 "h1": "Titel", "intro": "2-3 zinnen",
 "foto": "bestand uit site/fotos/", "foto_alt": "beschrijving",
 "body": [
  {"t": "p", "x": "tekst met [links](/verhuur/slug/)"},
  {"t": "h2", "x": "Kop"}, {"t": "h3", "x": "Subkop"},
  {"t": "ul", "items": ["..."]}, {"t": "check", "items": ["..."]},
  {"t": "tip", "kop": "Tip", "x": "..."},
  {"t": "table", "kop": ["kol1", "kol2"], "rijen": [["a", "b"]]}
 ],
 "faq": [["Vraag?", "Antwoord."]],
 "rel": ["4 productsleutels"],
 "cta_kop": "Afsluitende vraag?"
}
```

## Productsleutels (`rel`) en slugs
par accu-par-rgbwa-uv · tube accu-pixel-tube-360 · dmx draadloze-dmx-set · sub615 db-technologies-sub-615 · bhype12 db-technologies-b-hype-12 · lucasnano hk-audio-lucas-nano-605-fx · everse8 electro-voice-everse-8 · cdj2000nxs pioneer-cdj-2000nxs · xdj1000mk2 pioneer-xdj-1000mk2 · djm750mk2 pioneer-djm-750mk2 · booth liteconsole-xprs-v2-dj-booth · tussenpaal speaker-tussenpaal-m20 · kabelbrug kabelbrug-2-kanalen · rigging rigging-hijsband-harpsluiting · kabels kabels-powercon-true1 · verdeler stroomverdeler-true1-4x-schuko · flatpar flat-par-7x18w-rgbwa-uv · mhwash moving-head-wash-7x12w-rgbw · blinder cob-blinder-2x100w

Nieuwe producten op de site? Kijk in `gen.py` (dict `P`) voor de actuele lijst.

## Foto's (site/fotos/)
case-1/2/3, dienst-djset, dienst-show, dienst-techniek, dienst-verhuur, freelance, g-bruiloft, g-decor, g-djset, g-ma, g-manege, g-tent, g-theater, g-water, hero, huur-dj, huur-geluid, huur-licht, klus-1..4, over. Kies er een die past en nog niet vaak als blogfoto is gebruikt.

## DJ-pagina's
- dj.py bouwt /dj/ (overzicht) en een pagina per DJ-act (2 SIDES live, PartyRush nog offline: live=False).
- dj_fotos.py verwerkt de act-foto's (bijsnijden, watermerken weg, metadata eraf) naar fotos/dj/.
- Volgorde bij een volledige bouw: gen.py, dienst.py, blog.py, projecten.py, dj.py.
