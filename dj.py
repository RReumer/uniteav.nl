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
  title='2 SIDES boeken: DJ-duo voor feest, club en festival in heel Nederland | UNITE AV',
  desc='Boek 2 SIDES, het DJ-duo van Remco en Jarnick uit Kampen. Van moombahton tot hardhouse, op feesten door heel Nederland en daarbuiten. Ook met licht en geluid.',
  live=True, duo_foto='dj/2sides-duo.jpg', kicker='DJ-duo uit Kampen', h1='2 SIDES: DJ-duo voor club, feest en festival',
  lead='2 SIDES zijn Remco en Jarnick. Twee DJ\'s die elkaar als vrienden vonden en sinds 2022 samen draaien. We beginnen rustig en bouwen de avond stap voor stap op, van moombahton en latin house naar dance en hardhouse.',
  hero='dj/2sides-sail.jpg', hero_alt='2 SIDES draaien in de verlichte muziektent tijdens Sail Kampen',
  sinds='2022', stijl='Moombahton tot hardhouse', vorm='Back-to-back',
  boeken=[('Losse set', 'Een set op jouw feest of event', 'Een half uur, een uur, anderhalf of twee uur: alles kan. Als opener, als hoogtepunt van de avond of als afsluiter. We bouwen de set op van moombahton tot hardhouse.', ['30 minuten', '1 uur', '1,5 uur', '2 uur']),
          ('Hele avond', 'Van de eerste tot de laatste plaat', 'Voor allerlei feesten: privé, in cafés, kroegen en clubs. We lezen de zaal en draaien wat het publiek wil horen. Alles is mogelijk.', ['Jaren 80 en 90', 'Jaren 00 en 10', 'Hits van nu', 'Nederlandstalig', 'House', 'Hardstyle'])],
  thema='2-sides', logo='<img src="/fotos/dj/2sides-logo.png" alt="2 SIDES" width="200" height="72">',
  gespeeld=['Heaven Presents, Kampen', "'t Ukien, Kampen", 'Dragon Events, Kampen', 'Anthem, Kampen', 'Sail, Kampen', 'Kamper Uit, Kampen', 'De Leuke Hanzestad, Kampen', 'Majesteit, Kampen', 'Hanze 1898, Kampen', 'Abdij 1472, Kampen', 'Fatih, Kampen', 'Barbaars, Kampen', 'Tentfeest oud en nieuw, IJsselmuiden', 'Tentfeest, Kamperveen', 'Havenplein, Dronten', 'Cultin IIN, Dronten', 'De Rede van Dronten', 'Café de Zwetser, Steenwijk', 'Confetti, Apeldoorn', 'Swing, Gouda', 'Coyote, Breda', 'Bootfeest op het water', 'Bruiloft, Wageningen'],
  plaatsen=['Kampen', 'IJsselmuiden', 'Kamperveen', 'Dronten', 'Steenwijk', 'Apeldoorn', 'Wageningen'],
  galerij=[('dj/2sides-anthem.jpg', 'Remco en Jarnick wijzen naar het publiek achter de draaitafels op Anthem van Dragon Events', 'Anthem, Kampen', ''),
           ('dj/2sides-anthem-duo.jpg', 'Remco en Jarnick met microfoon achter de draaitafels op Anthem in Kampen', 'Anthem, Kampen', ''),
           ('dj/2sides-hero.jpg', '2 SIDES op het podium voor een volle zaal bij Heaven Presents in Kampen', 'Heaven Presents, Kampen', 'w2 h2'),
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
  opbouw=[('Moombahton', 'We starten rustig, laag in bpm.'), ('Latin house', 'Het tempo gaat geleidelijk omhoog.'), ('Dance', 'Bekende dance, vaak in een remix.'), ('Hardhouse', 'Tegen het einde sneller en harder.')],
  leden=[('Remco', 'Begon op zijn 17e te draaien in kroegen en clubs. Is ook de technicus achter UNITE AV.', 'dj/2sides-remco.jpg'),
         ('Jarnick', 'Keek als kind al op naar de grote DJ\'s. Nu staat hij er zelf, samen met Remco.', 'dj/2sides-jarnick.jpg')],
  genre=['Moombahton', 'Latin house', 'Dance', 'Hard house'],
  ideal=['Clubavonden', 'Feesten en partys', 'Festivals', 'Verenigingsfeesten', 'Afterparty'],
  links=[('SoundCloud', 'Luister mixen', 'https://soundcloud.com/2-sides-912875557'),
         ('Instagram', '@2sidesdj', 'https://www.instagram.com/2sidesdj/'),
         ('Website', '2sidesdj.nl', 'https://2sidesdj.nl/')],
  faq=[('Kan 2 SIDES ook met eigen licht en geluid komen?', 'Ja. Via UNITE AV nemen we het complete licht en geluid mee: speakers, DJ-booth en licht, afgestemd op de zaal. Je hebt dan één aanspreekpunt.'),
       ('Welke muziek draaien jullie?', 'We beginnen laag in bpm met moombahton en latin house, en bouwen op via dance naar hardhouse. We stemmen vooraf af wat bij het publiek en de avond past.'),
       ('Hoe lang draaien jullie?', 'Alles kan. Een losse set van een half uur, een uur, anderhalf of twee uur, of de hele avond. Bij een hele avond draaien we wat bij de zaal past, van de jaren 80 tot nu, Nederlandstalig, house en hardstyle.')]),
 dict(slug='partyrush', naam='PartyRush', kort='PartyRush',
  title='PartyRush boeken: DJ-duo met hits van de jaren 80 tot nu | UNITE AV',
  desc='Boek PartyRush, het DJ-duo van Remco en Lars uit Kampen. Energieke remixen van de jaren 80 tot nu, voor feesten, cafés, clubs en bruiloften door heel Nederland.',
  live=True, duo_foto='dj/partyrush-duo.jpg', kicker='DJ-duo uit Kampen', h1='PartyRush: van de jaren 80 tot de hits van nu',
  lead='PartyRush zijn Remco en Lars, een DJ-duo uit Kampen, samen sinds 2019. We draaien energieke remixen uit de jaren 80, 90, 00, 10 en 20, van alles door elkaar. Een set of de hele avond: alles kan.',
  hero='dj/partyrush-hero.jpg', hero_alt='Remco en Lars van PartyRush achter de DJ-booth, met een vlammenwerper ernaast',
  sinds='2019', stijl='Remixen van de jaren 80 tot nu', vorm='Duo, ook live shows',
  boeken=[('Losse set', 'Een set op jouw feest of event', 'Een half uur, een uur, anderhalf of twee uur: alles kan. Een energieke set vol remixen van de jaren 80 tot de hits van nu.', ['30 minuten', '1 uur', '1,5 uur', '2 uur']),
          ('Hele avond', 'Van de eerste tot de laatste plaat', 'Voor allerlei feesten: privé, in cafés, kroegen en clubs. We lezen de zaal en draaien wat het publiek wil horen. Alles is mogelijk.', ['Jaren 80 en 90', 'Jaren 00 en 10', 'Hits van nu', 'Nederlandstalig', 'House', 'Hardstyle'])],
  thema='partyrush', logo='<img src="/fotos/dj/partyrush-logo.png" alt="PartyRush" width="130" height="144">',
  gespeeld=['Hanzefestival, Kampen', 'Kamper Uit, Kampen', 'Barbaars, Kampen', 'Loods, Kampen', 'Tentfeest oud en nieuw, IJsselmuiden', 'The Rits, Hengelo'],
  galerij=[('dj/partyrush-kamperuit-duo.jpg', 'Remco en Lars van PartyRush arm in arm achter de draaitafels, met oranje pixel tubes', 'Kamper Uit, Kampen', ''),
          ('dj/partyrush-hanze-podium.jpg', 'PartyRush op het grote podium van het Hanzefestival', 'Hanzefestival, Kampen', ''),
          ('dj/partyrush-tent-publiek.jpg', 'PartyRush vanaf het podium met een volle feesttent voor zich', 'Tentfeest oud en nieuw, IJsselmuiden', ''),
          ('dj/partyrush-rits-duo.jpg', 'Remco wijst naar het publiek vanuit de DJ-booth van The Rits', 'The Rits, Hengelo', ''),
          ('dj/partyrush-kamperuit-arm.jpg', 'Remco en Lars van PartyRush met de armen omhoog onder de tent', 'Kamper Uit, Kampen', ''),
          ('dj/partyrush-hanze-duo.jpg', 'Remco en Lars lachen naar de camera bij de DJ-booth op het Hanzefestival', 'Hanzefestival, Kampen', ''),
          ('dj/partyrush-loods-vlam.jpg', 'PartyRush achter de DJ-booth tussen twee vlammenwerpers', 'Loods, Kampen', ''),
          ('dj/partyrush-tent-duo.jpg', 'Remco en Lars juichen achter de draaitafels in de feesttent, in blauw licht', 'Tentfeest oud en nieuw, IJsselmuiden', ''),
          ('dj/partyrush-tent-podium.jpg', 'Remco en Lars op het podium in de feesttent', 'Tentfeest oud en nieuw, IJsselmuiden', ''),
          ('dj/partyrush-hanze-mic.jpg', 'Lars met de microfoon op het podium, Remco achter de booth', 'Hanzefestival, Kampen', ''),
          ('dj/partyrush-kamperuit-wijs.jpg', 'Remco en Lars wijzen naar het publiek', 'Kamper Uit, Kampen', ''),
          ('dj/partyrush-rits-decks.jpg', 'Remco achter de draaitafels in The Rits', 'The Rits, Hengelo', ''),
          ('dj/partyrush-barbaars.jpg', 'PartyRush in rood licht achter de draaitafels', 'Barbaars, Kampen', ''),
          ('dj/partyrush-loods.jpg', 'Remco en Lars in actie achter de booth, met vlammen ernaast', 'Loods, Kampen', '')],
  plaatsen=['Kampen', 'IJsselmuiden', 'Hengelo'],
  podium_tekst='Van feestcafés en festivals tot tentfeesten en straatfeesten.', gespeeld_tekst='Van feestcafés en festivals tot tentfeesten',
  regio_soorten='Van feestcafés en clubs tot tentfeesten, festivals, bruiloften en privéfeesten.',
  regio_extra='Van een feesttent om de hoek tot een feestcafé in Hengelo: we stonden al op allerlei plekken.',
  opbouw_titel='Vijf decennia op één avond',
  opbouw=[('Jaren 80', 'Klassiekers, opnieuw geremixt.'), ('Jaren 90', 'Dance en pop uit de jaren 90.'), ('Jaren 00', 'Feesthits van rond 2000.'), ('Jaren 10', 'Grote hits uit de jaren 10.'), ('Jaren 20', 'De hits van nu.')],
  leden=[('Remco', 'Draait al sinds zijn 17e en zorgt bij UNITE AV ook voor licht en geluid.', ''),
         ('Lars', 'De andere helft van PartyRush, samen met Remco sinds 2019.', '')],
  genre=['Party', 'Remixen', 'Jaren 80', 'Jaren 90', 'Jaren 00'],
  ideal=['Feesten en partys', 'Cafés en kroegen', 'Clubs', 'Privéfeesten', 'Bruiloften'],
  links=[('SoundCloud', 'Luister mixen', 'https://soundcloud.com/partyrushofficial'),
         ('Instagram', '@partyrushofficial', 'https://instagram.com/partyrushofficial'),
         ('Website', 'partyrushofficial.com', 'https://partyrushofficial.com/')],
  faq=[('Kan PartyRush ook met eigen licht en geluid komen?', 'Ja. Via UNITE AV nemen we het complete licht en geluid mee, afgestemd op de zaal of tent. Je hebt dan één aanspreekpunt.'),
       ('Wat voor muziek draaien jullie?', 'Energieke remixen uit de jaren 80, 90, 00, 10 en 20, van alle genres door elkaar. We stemmen vooraf af wat bij het publiek past.'),
       ('Hoe lang draaien jullie?', 'Alles kan. Een losse set van een half uur, een uur, anderhalf of twee uur, of de hele avond. Bij een hele avond draaien we wat bij de zaal past, van de jaren 80 tot nu, Nederlandstalig, house en hardstyle.')]),
]

NL_D = "M409.2 67.7 L409.6 72.5 L409.6 75.1 L409.2 77.6 L408.5 80.7 L407.0 84.4 L407.0 85.5 L407.0 87.5 L407.4 88.6 L407.7 89.5 L408.1 91.2 L409.2 103.0 L408.8 108.9 L408.1 114.3 L405.9 119.9 L397.4 132.9 L396.7 135.2 L395.6 138.0 L394.8 143.6 L393.7 161.7 L393.0 167.6 L391.1 171.0 L387.5 169.9 L386.0 169.3 L380.8 170.2 L375.7 168.5 L365.7 168.8 L362.4 169.6 L360.5 171.0 L358.7 172.4 L359.4 174.1 L359.4 175.5 L359.1 176.9 L359.1 178.4 L359.8 179.5 L363.1 182.3 L357.2 185.1 L355.7 185.1 L356.8 188.0 L357.2 190.8 L357.6 193.9 L357.9 196.4 L360.2 198.7 L362.7 200.1 L370.9 201.2 L376.0 203.2 L379.0 203.5 L381.9 203.5 L384.1 202.6 L385.2 201.8 L386.0 200.7 L392.6 210.5 L394.1 214.8 L393.4 221.0 L391.1 225.5 L390.4 228.0 L390.4 231.1 L391.5 234.8 L391.9 235.9 L391.9 237.3 L387.5 239.9 L386.3 241.3 L383.8 245.2 L381.9 246.9 L377.5 248.9 L375.7 251.2 L373.1 255.7 L372.0 256.8 L365.7 257.7 L363.5 258.5 L362.0 260.5 L361.3 261.3 L360.5 263.6 L359.8 264.4 L358.3 265.3 L356.5 265.6 L355.7 267.5 L356.1 270.1 L357.6 271.2 L359.8 271.8 L366.4 275.4 L369.0 278.3 L369.8 279.1 L370.1 280.2 L369.8 282.5 L368.6 283.1 L367.9 283.9 L365.3 288.1 L363.1 291.0 L360.2 292.7 L351.3 292.9 L341.0 296.3 L335.8 300.3 L334.3 301.1 L332.1 301.1 L325.5 299.2 L326.6 302.8 L325.9 304.5 L322.2 305.6 L321.8 303.1 L320.3 302.0 L316.3 301.4 L314.8 298.9 L314.1 298.0 L313.0 298.0 L310.0 298.9 L306.3 297.2 L303.0 294.6 L299.7 292.9 L296.4 294.9 L297.5 296.0 L301.5 300.0 L303.0 302.3 L301.2 301.7 L298.6 301.1 L295.3 300.3 L291.2 301.4 L289.7 302.3 L287.5 303.7 L285.7 304.5 L281.6 305.4 L279.8 306.5 L279.4 308.2 L281.6 309.9 L283.1 313.3 L283.1 316.4 L281.2 318.1 L280.9 318.9 L280.5 320.6 L281.6 320.9 L284.6 320.9 L285.7 321.4 L288.2 323.1 L289.0 324.3 L287.9 329.1 L290.1 332.2 L297.1 335.3 L295.6 338.9 L295.3 341.2 L295.6 343.5 L302.6 353.1 L306.7 357.9 L307.4 363.2 L307.8 366.3 L307.4 369.7 L306.7 373.1 L306.7 376.2 L308.2 378.2 L307.4 379.6 L307.1 383.3 L306.7 385.2 L305.6 386.9 L303.0 388.6 L301.9 389.7 L296.7 399.6 L294.5 402.4 L293.4 404.1 L292.7 407.5 L292.3 411.2 L293.0 414.3 L295.6 415.7 L300.4 412.0 L303.0 412.9 L302.3 413.5 L299.7 415.4 L301.9 417.4 L300.4 419.7 L294.5 422.8 L284.9 430.4 L283.8 432.1 L281.6 436.3 L280.5 437.7 L278.7 438.0 L277.2 436.6 L276.1 434.9 L274.6 434.3 L271.7 435.7 L272.4 439.7 L273.9 444.5 L273.9 448.7 L275.3 448.4 L277.9 447.0 L279.4 446.8 L280.9 446.8 L283.5 447.9 L287.1 447.3 L287.5 448.2 L286.8 449.6 L286.4 451.0 L286.4 453.2 L286.8 454.7 L287.5 455.5 L290.1 457.2 L293.4 458.3 L293.0 459.2 L292.7 460.0 L292.3 461.1 L293.4 464.5 L293.4 465.9 L292.7 467.6 L291.6 469.0 L289.4 468.8 L287.9 469.6 L286.8 471.3 L287.1 472.7 L287.1 474.1 L286.8 476.1 L285.3 477.5 L283.5 477.2 L284.2 479.5 L284.9 480.9 L286.0 481.5 L286.4 482.6 L286.4 484.6 L284.2 485.1 L276.8 484.9 L275.7 484.6 L274.6 484.0 L265.8 484.3 L264.6 483.4 L262.4 481.2 L261.3 480.9 L260.6 481.5 L259.5 483.2 L259.1 484.0 L258.0 484.3 L256.9 484.0 L255.1 482.9 L255.8 478.9 L256.2 477.0 L254.7 476.7 L252.5 475.5 L251.7 475.0 L249.9 473.8 L248.4 471.3 L248.1 467.6 L255.4 458.9 L256.5 458.6 L258.0 458.0 L259.9 455.5 L261.3 451.8 L262.8 449.6 L261.7 449.0 L260.6 449.0 L258.4 449.6 L262.4 443.1 L263.9 438.9 L262.8 437.2 L262.8 434.9 L263.5 433.2 L264.3 432.6 L265.4 433.8 L266.1 432.6 L266.9 431.5 L267.6 429.3 L267.2 428.4 L266.9 426.7 L268.0 427.0 L269.1 426.7 L270.2 426.2 L270.9 425.6 L268.7 423.0 L269.1 421.1 L270.5 419.7 L270.2 418.8 L269.4 416.8 L267.6 416.6 L264.3 417.4 L263.2 416.3 L261.0 413.2 L259.1 412.3 L258.0 412.0 L253.6 412.9 L251.7 412.9 L250.6 412.0 L249.9 410.9 L248.4 410.1 L242.5 408.1 L241.0 406.7 L240.3 406.1 L239.9 402.4 L239.2 399.1 L237.4 396.5 L234.8 395.1 L232.6 394.8 L230.7 395.7 L226.3 398.8 L224.1 399.6 L212.3 399.1 L209.0 399.9 L206.4 399.6 L206.4 393.7 L204.5 391.4 L202.7 391.2 L198.6 391.4 L197.2 390.6 L196.4 389.5 L195.3 385.8 L194.9 384.4 L191.3 380.4 L190.9 378.7 L191.3 375.1 L192.4 372.5 L192.7 369.7 L190.5 365.8 L187.6 363.5 L185.7 363.5 L185.0 364.6 L184.6 366.3 L183.9 368.3 L182.4 370.8 L179.8 374.2 L177.2 376.8 L175.0 377.3 L171.3 375.6 L169.5 375.1 L162.1 374.8 L159.9 373.9 L160.6 371.7 L161.8 371.7 L166.2 373.7 L165.4 370.8 L165.8 368.3 L166.6 366.0 L166.2 363.5 L165.4 362.1 L163.6 361.0 L161.8 360.1 L160.3 360.1 L157.0 361.8 L148.8 371.7 L147.7 372.5 L146.6 373.1 L144.8 373.1 L141.5 372.2 L138.5 372.8 L137.4 372.8 L135.2 371.4 L135.6 369.7 L136.3 367.4 L136.7 364.6 L135.6 363.5 L134.5 363.2 L131.5 363.5 L126.0 365.8 L120.5 368.9 L121.9 370.3 L121.6 371.4 L120.8 372.8 L120.8 374.5 L121.6 375.9 L124.1 378.7 L124.5 380.4 L124.1 383.3 L122.3 384.4 L117.5 384.1 L115.3 383.3 L111.6 381.3 L108.7 381.3 L107.5 378.7 L107.2 376.8 L107.2 375.1 L107.2 373.7 L106.1 372.8 L105.0 374.5 L102.4 375.1 L93.2 374.8 L91.3 374.2 L89.1 372.8 L83.6 368.0 L81.7 367.2 L77.7 366.6 L76.2 367.7 L73.2 373.4 L71.8 375.4 L70.3 376.2 L66.6 376.5 L65.5 377.3 L64.4 377.6 L63.3 377.0 L60.3 373.9 L54.1 370.8 L50.0 366.9 L48.5 366.9 L44.5 368.3 L41.9 368.6 L36.4 367.2 L34.5 366.0 L32.7 363.8 L31.6 361.2 L30.1 359.3 L26.8 356.2 L25.7 354.5 L25.3 351.6 L26.4 350.2 L36.7 343.5 L64.4 340.6 L66.6 340.9 L68.1 341.8 L69.9 343.2 L71.4 345.4 L72.1 347.7 L71.4 348.3 L69.6 349.4 L68.8 350.0 L68.8 351.1 L78.8 352.2 L83.6 354.2 L87.6 357.9 L89.1 360.7 L91.3 366.3 L92.8 368.3 L95.0 369.1 L100.5 368.3 L102.4 369.4 L104.6 368.9 L107.9 368.9 L109.0 368.6 L110.9 368.0 L112.3 364.3 L111.6 360.7 L109.4 357.9 L106.4 356.2 L102.0 355.3 L97.6 353.6 L96.1 353.3 L92.8 353.6 L91.3 353.6 L88.7 351.9 L80.6 344.3 L86.2 341.5 L88.7 340.9 L98.0 341.2 L100.9 342.0 L103.1 344.3 L102.8 341.2 L101.3 339.8 L96.9 339.5 L95.7 339.2 L95.0 338.4 L93.9 337.5 L93.5 336.1 L93.2 334.1 L93.2 332.2 L93.5 330.8 L95.0 329.3 L96.5 328.5 L100.2 328.2 L99.1 327.1 L96.5 325.4 L89.1 323.1 L87.6 320.9 L87.3 315.2 L85.4 311.9 L82.8 309.6 L79.9 307.6 L78.0 309.0 L75.5 309.9 L72.9 309.9 L71.0 310.4 L69.9 311.3 L68.8 311.3 L67.7 306.5 L70.7 304.5 L77.3 302.5 L78.0 301.4 L80.3 301.1 L83.6 302.0 L86.5 303.4 L87.6 303.4 L88.7 303.1 L89.8 302.0 L89.1 300.3 L86.5 296.6 L85.8 296.0 L85.0 294.4 L85.0 293.2 L85.8 292.1 L86.5 291.0 L86.2 288.4 L83.9 281.9 L82.8 279.1 L83.6 277.7 L84.3 276.9 L89.1 277.7 L93.2 277.1 L96.5 274.9 L111.2 256.8 L123.8 238.5 L134.1 219.6 L140.4 201.2 L141.1 196.7 L141.1 195.3 L142.9 191.1 L147.4 158.6 L149.2 150.4 L149.6 147.9 L150.7 142.5 L154.7 131.5 L155.9 126.1 L155.9 123.0 L156.2 118.8 L157.0 115.4 L158.4 114.0 L164.7 115.1 L165.8 114.0 L166.6 115.4 L164.7 120.5 L167.3 123.3 L171.3 124.7 L175.4 124.5 L178.0 123.0 L182.0 119.4 L184.3 118.5 L188.3 118.0 L192.4 116.3 L213.0 98.2 L214.5 96.2 L216.3 94.8 L221.1 93.7 L223.3 92.3 L225.2 88.3 L228.1 76.8 L230.3 71.7 L233.7 67.7 L235.9 65.8 L239.9 64.1 L241.4 62.1 L243.3 59.8 L245.1 58.1 L246.9 57.3 L252.1 56.4 L255.4 53.3 L272.0 47.1 L275.7 44.3 L277.9 44.3 L284.9 40.6 L294.9 40.4 L306.0 40.1 L314.8 39.8 L315.9 40.1 L317.8 41.5 L318.9 42.0 L322.2 39.8 L337.3 35.3 L361.6 31.6 L371.6 33.3 L373.8 34.1 L375.7 36.1 L379.0 49.9 L381.9 51.9 L382.7 52.5 L383.4 53.3 L384.1 54.2 L387.1 55.3 L391.1 57.6 L393.0 57.0 L394.1 57.8 L395.2 58.1 L396.3 57.8 L397.4 57.0 L398.1 58.1 L397.0 58.7 L396.7 59.8 L397.4 61.2 L397.4 64.1 L400.7 65.8 L408.1 67.7 L409.2 67.7ZM15.3 380.1 L31.9 374.8 L33.4 373.4 L34.9 373.4 L41.5 377.6 L51.5 380.4 L54.8 383.5 L57.0 384.4 L61.1 384.4 L64.8 385.5 L67.3 385.2 L77.3 380.7 L78.8 379.0 L79.5 375.9 L80.3 374.2 L82.5 374.5 L85.0 375.4 L86.5 376.2 L87.3 377.3 L88.4 379.9 L89.1 381.0 L90.2 381.3 L92.8 381.8 L93.9 382.7 L98.0 383.3 L99.8 380.4 L100.5 379.9 L102.4 380.1 L104.6 381.3 L103.9 386.1 L103.1 387.8 L99.1 393.4 L94.3 397.4 L81.4 403.9 L76.9 407.8 L74.4 408.4 L62.2 408.7 L61.1 408.1 L59.6 406.1 L59.2 404.4 L59.6 402.4 L58.9 400.5 L57.0 399.1 L44.5 394.8 L41.9 394.3 L39.3 394.5 L35.3 395.4 L33.8 395.7 L32.3 396.0 L31.2 397.1 L30.8 399.1 L31.2 401.0 L30.8 402.7 L26.0 403.6 L22.7 403.0 L20.5 401.9 L17.2 398.8 L15.7 394.5 L15.7 390.9 L16.1 386.6 L15.3 380.1ZM85.8 328.2 L89.8 329.6 L92.1 330.8 L92.1 333.6 L90.9 335.3 L89.5 336.4 L87.6 337.3 L79.5 338.7 L78.0 338.7 L74.0 337.3 L71.8 335.6 L71.0 333.3 L70.3 331.3 L68.5 329.9 L64.8 328.2 L64.0 327.7 L63.3 326.8 L62.6 326.0 L61.1 326.0 L58.5 329.1 L57.8 329.6 L53.3 329.9 L51.1 329.1 L50.0 327.1 L50.0 321.7 L53.7 319.2 L62.6 318.1 L64.8 318.1 L65.9 318.6 L75.8 318.9 L78.0 319.5 L79.5 320.9 L83.6 325.7 L83.9 326.5 L84.7 327.4 L85.8 328.2ZM173.6 90.0 L173.6 91.2 L175.4 91.2 L174.7 93.4 L173.6 95.9 L170.6 100.2 L165.8 104.1 L163.6 108.6 L159.9 109.5 L156.2 108.1 L154.4 103.9 L155.1 99.6 L157.0 94.5 L159.5 90.6 L164.3 86.4 L166.9 81.3 L169.5 77.3 L172.8 77.3 L173.2 78.5 L173.2 80.1 L172.8 81.0 L174.3 83.2 L175.0 86.1 L175.0 88.9 L173.6 90.0ZM172.1 71.7 L176.1 66.3 L183.1 60.1 L190.2 56.2 L194.9 57.0 L194.9 58.1 L192.4 58.1 L191.3 58.7 L188.3 59.8 L180.2 67.7 L178.0 70.8 L175.0 73.1 L172.1 71.7ZM227.8 36.7 L229.2 35.6 L244.4 32.7 L241.8 36.1 L239.2 37.0 L232.9 37.2 L233.7 38.9 L232.6 40.4 L228.1 40.6 L223.7 42.6 L220.0 43.5 L205.6 49.7 L202.7 49.7 L201.6 47.1 L202.7 44.3 L208.2 42.3 L210.1 40.6 L212.3 40.6 L225.9 38.1 L227.8 36.7ZM253.6 30.5 L277.9 29.3 L282.3 31.6 L272.0 33.9 L261.3 33.9 L258.7 34.4 L254.0 36.7 L251.4 36.1 L249.5 33.6 L250.3 31.3 L251.7 29.9 L253.6 30.5ZM308.5 23.7 L318.5 22.6 L321.4 23.7 L321.4 24.8 L320.0 24.8 L302.6 30.2 L300.4 32.7 L300.1 31.9 L300.4 30.5 L299.3 28.2 L301.9 26.0 L306.0 24.3 L308.5 23.7ZM332.1 15.5 L333.6 15.2 L339.1 17.8 L338.0 18.3 L334.0 17.8 L332.1 16.6 L332.1 15.5Z"
NL_K = (277.7, 183.0)
NL_BOGEN = [(331.4, 139.6, 345.2, 71.9), (291.4, 127.0, 266.3, 75.2), (230.9, 127.9, 159.8, 115.3), (220.3, 179.8, 174.1, 213.9), (180.9, 193.0, 112.7, 262.4), (128.1, 228.7, 42.0, 359.3), (222.1, 268.3, 233.6, 369.4), (215.1, 321.4, 255.1, 468.0), (317.8, 229.1, 378.0, 239.0), (253.1, 241.6, 271.5, 302.5)]
NL_UIT = [(507.1, 200.6), (184.4, 568.3)]

def nl_kaart():
    kx, ky = NL_K
    bogen = ''.join(f'<path class="nl-boog" d="M{kx} {ky} Q{cx} {cy} {ex} {ey}"/>' for cx, cy, ex, ey in NL_BOGEN)
    flits = ''.join(f'<path class="nl-flits d{i}" pathLength="100" d="M{kx} {ky} Q{cx} {cy} {ex} {ey}"/>' for i, (cx, cy, ex, ey) in enumerate(NL_BOGEN))
    doelen = ''.join(f'<circle class="nl-doel" cx="{ex}" cy="{ey}" r="3"/>' for cx, cy, ex, ey in NL_BOGEN)
    return (f'<figure class="dj-kaart"><svg viewBox="-6 4 432 500" role="img" aria-label="Kaart van Nederland met thuisbasis Kampen en optredens door het hele land">'
            '<defs><pattern id="nl-stip" width="6" height="6" patternUnits="userSpaceOnUse"><circle cx="3" cy="3" r="1" class="nl-stipje"/></pattern>'
            '<radialGradient id="nl-gloed"><stop offset="0" class="nl-g0"/><stop offset="1" class="nl-g1"/></radialGradient></defs>'
            f'<path class="nl-land" d="{NL_D}"/><path class="nl-rand" d="{NL_D}"/>'
            f'<circle cx="{kx}" cy="{ky}" r="120" fill="url(#nl-gloed)"/>'
            f'{bogen}{flits}{doelen}'
            f'<circle class="nl-puls" cx="{kx}" cy="{ky}" r="7"/><circle class="nl-pin" cx="{kx}" cy="{ky}" r="7"/>'
            f'<text class="nl-txt" x="{kx-16}" y="{ky+5}" text-anchor="end">Kampen</text>'
            '</svg></figure>')

def maat(f):
    from PIL import Image
    try:
        with Image.open(SITE / 'fotos' / (f[:-4] + '-900.jpg')) as im: return im.size
    except Exception: return (900, 600)

def srcset(f):
    if f.startswith('dj/'):
        b = f[:-4]
        return f' srcset="/fotos/{b}-900.jpg 900w, /fotos/{f} 1800w"'
    return ''

BRAND = {
 'SoundCloud': '<svg class="dj-merk sc" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M23.999 14.165c-.052 1.796-1.612 3.169-3.4 3.169h-8.18a.68.68 0 0 1-.675-.683V7.862a.747.747 0 0 1 .452-.724s.75-.513 2.333-.513a5.364 5.364 0 0 1 2.763.755 5.433 5.433 0 0 1 2.57 3.54c.282-.08.574-.121.868-.12.884 0 1.73.358 2.347.992s.948 1.49.922 2.373ZM10.721 8.421c.247 2.98.427 5.697 0 8.672a.264.264 0 0 1-.53 0c-.395-2.946-.22-5.718 0-8.672a.264.264 0 0 1 .53 0ZM9.072 9.448c.285 2.659.37 4.986-.006 7.655a.277.277 0 0 1-.55 0c-.331-2.63-.256-5.02 0-7.655a.277.277 0 0 1 .556 0Zm-1.663-.257c.27 2.726.39 5.171 0 7.904a.266.266 0 0 1-.532 0c-.38-2.69-.257-5.21 0-7.904a.266.266 0 0 1 .532 0Zm-1.647.77a26.108 26.108 0 0 1-.008 7.147.272.272 0 0 1-.542 0 27.955 27.955 0 0 1 0-7.147.275.275 0 0 1 .55 0Zm-1.67 1.769c.421 1.865.228 3.5-.029 5.388a.257.257 0 0 1-.514 0c-.21-1.858-.398-3.549 0-5.389a.272.272 0 0 1 .543 0Zm-1.655-.273c.388 1.897.26 3.508-.01 5.412-.026.28-.514.283-.54 0-.244-1.878-.347-3.54-.01-5.412a.283.283 0 0 1 .56 0Zm-1.668.911c.4 1.268.257 2.292-.026 3.572a.257.257 0 0 1-.514 0c-.241-1.262-.354-2.312-.023-3.572a.283.283 0 0 1 .563 0Z"/></svg>',
 'Instagram': '<svg class="dj-merk ig" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M7.0301.084c-1.2768.0602-2.1487.264-2.911.5634-.7888.3075-1.4575.72-2.1228 1.3877-.6652.6677-1.075 1.3368-1.3802 2.127-.2954.7638-.4956 1.6365-.552 2.914-.0564 1.2775-.0689 1.6882-.0626 4.947.0062 3.2586.0206 3.6671.0825 4.9473.061 1.2765.264 2.1482.5635 2.9107.308.7889.72 1.4573 1.388 2.1228.6679.6655 1.3365 1.0743 2.1285 1.38.7632.295 1.6361.4961 2.9134.552 1.2773.056 1.6884.069 4.9462.0627 3.2578-.0062 3.668-.0207 4.9478-.0814 1.28-.0607 2.147-.2652 2.9098-.5633.7889-.3086 1.4578-.72 2.1228-1.3881.665-.6682 1.0745-1.3378 1.3795-2.1284.2957-.7632.4966-1.636.552-2.9124.056-1.2809.0692-1.6898.063-4.948-.0063-3.2583-.021-3.6668-.0817-4.9465-.0607-1.2797-.264-2.1487-.5633-2.9117-.3084-.7889-.72-1.4568-1.3876-2.1228C21.2982 1.33 20.628.9208 19.8378.6165 19.074.321 18.2017.1197 16.9244.0645 15.6471.0093 15.236-.005 11.977.0014 8.718.0076 8.31.0215 7.0301.0839m.1402 21.6932c-1.17-.0509-1.8053-.2453-2.2287-.408-.5606-.216-.96-.4771-1.3819-.895-.422-.4178-.6811-.8186-.9-1.378-.1644-.4234-.3624-1.058-.4171-2.228-.0595-1.2645-.072-1.6442-.079-4.848-.007-3.2037.0053-3.583.0607-4.848.05-1.169.2456-1.805.408-2.2282.216-.5613.4762-.96.895-1.3816.4188-.4217.8184-.6814 1.3783-.9003.423-.1651 1.0575-.3614 2.227-.4171 1.2655-.06 1.6447-.072 4.848-.079 3.2033-.007 3.5835.005 4.8495.0608 1.169.0508 1.8053.2445 2.228.408.5608.216.96.4754 1.3816.895.4217.4194.6816.8176.9005 1.3787.1653.4217.3617 1.056.4169 2.2263.0602 1.2655.0739 1.645.0796 4.848.0058 3.203-.0055 3.5834-.061 4.848-.051 1.17-.245 1.8055-.408 2.2294-.216.5604-.4763.96-.8954 1.3814-.419.4215-.8181.6811-1.3783.9-.4224.1649-1.0577.3617-2.2262.4174-1.2656.0595-1.6448.072-4.8493.079-3.2045.007-3.5825-.006-4.848-.0608M16.953 5.5864A1.44 1.44 0 1 0 18.39 4.144a1.44 1.44 0 0 0-1.437 1.4424M5.8385 12.012c.0067 3.4032 2.7706 6.1557 6.173 6.1493 3.4026-.0065 6.157-2.7701 6.1506-6.1733-.0065-3.4032-2.771-6.1565-6.174-6.1498-3.403.0067-6.156 2.771-6.1496 6.1738M8 12.0077a4 4 0 1 1 4.008 3.9921A3.9996 3.9996 0 0 1 8 12.0077"/></svg>',
 'Website': '<svg class="dj-merk www" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="9.5"/><path d="M2.5 12h19M12 2.5c2.6 2.8 3.9 6 3.9 9.5s-1.3 6.7-3.9 9.5c-2.6-2.8-3.9-6-3.9-9.5S9.4 5.3 12 2.5z"/></svg>',
}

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
           'areaServed': [{'@type': 'Country', 'name': 'Nederland'}] + [{'@type': 'City', 'name': x} for x in (a.get('plaatsen') or ['Kampen'])]},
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
    feiten = [('Samen sinds', a['sinds']), ('Muziek', a['stijl']), ('Opzet', a['vorm'])]
    stappen = ''.join(f'<li><strong>{esc(t)}</strong><span>{esc(x)}</span></li>' for t, x in a['opbouw'])
    if a.get('boeken'):
        kaarten = ''.join(f'<article class="dj-boek b{i}"><p class="dj-label">{esc(l)}</p><h3>{esc(h)}</h3><p>{esc(t)}</p><ul>' + ''.join(f'<li>{esc(c)}</li>' for c in chips) + '</ul></article>' for i, (l, h, t, chips) in enumerate(a['boeken'], 1))
        out.append(f'<section class="sec"><h2>Een set of de hele avond</h2><p class="desc">Boek ons voor een strakke set of laat ons de hele avond draaien. Je kiest zelf.</p><div class="dj-boeken">{kaarten}</div></section>')
    out.append(f'<section class="sec"><h2>{esc(a["opbouw_titel"])}</h2><ol class="flow act-flow n{len(a['opbouw'])}">{stappen}</ol></section>')
    if a['galerij']:
        n_meer = sum(1 for g in a['galerij'] if 'meer' in g[3])
        tegels = ''.join(f'<figure class="dj-tegel"><img src="/fotos/{f[:-4]}-900.jpg" alt="{esc(alt)}" width="{maat(f)[0]}" height="{maat(f)[1]}" loading="lazy" decoding="async"><figcaption>{esc(cap)}</figcaption></figure>' for f, alt, cap, c in a['galerij'])
        out.append(f'<section class="sec"><h2>Op het podium</h2><p class="desc">{esc(a.get("podium_tekst", "Van clubs en cafés tot tentfeesten, festivals en feesten op het water."))}</p><div class="dj-collage" id="collage">{tegels}</div></section>')
    soorten = [('Bruiloften', 'Van de openingsdans tot de laatste plaat'), ('Privéfeesten', 'Thuis, in de tuin of in een zaal'),
               ('Clubavonden', 'Een volle dansvloer tot sluitingstijd'), ('Verjaardagen', 'Van een klein feest tot een groot jubileum'),
               ('Afterparty\'s', 'Na het diner, de show of de uitreiking'), ('Tentfeesten', 'Dorpsfeest, buurtfeest of oud en nieuw'), ('Schoolfeesten', 'Gala, eindfeest of schoolfeest')]
    kaartjes = ''.join(f'<li><strong>{esc(t)}</strong><span>{esc(x)}</span></li>' for t, x in soorten) + f'<li class="dj-soort-cta"><a class="dj-soort-link" href="#offerte"><strong>Jouw feest?</strong><span>Boek {esc(a["naam"])} →</span></a></li>'
    soortblok = f'<div class="dj-soorten"><p class="dj-label">{"En daarnaast" if a["gespeeld"] else "Voor elk feest"}</p><h3>Talloze bruiloften, privéfeesten, clubavonden, verjaardagen en afterparty\'s</h3><p>Elk feest is anders, en dat hoor je terug in onze set. We lezen de zaal, spelen in op het publiek en zorgen dat de dansvloer vol blijft.</p><ul>{kaartjes}</ul></div>'
    if a['gespeeld']:
        out.append('<section class="sec"><h2>Gedraaid bij onder andere</h2><p class="desc">' + esc(a.get('gespeeld_tekst', 'Van clubs en festivals tot feesten op het water')) + ': hier stonden we de afgelopen jaren achter de draaitafels.</p><ul class="dj-gespeeld">' + ''.join(f'<li>{esc(g)}</li>' for g in a['gespeeld']) + '</ul>' + soortblok + '</section>')
    else:
        out.append(f'<section class="sec">{soortblok}</section>')
    if a.get('plaatsen'):
        pl = a['plaatsen']; lijst = ', '.join(pl[:-1]) + ' en ' + pl[-1]
        out.append(f'''<section class="sec dj-regio"><div><h2>DJ-duo uit Kampen, te boeken door heel Nederland</h2>
<p>{esc(a['naam'])} komt uit Kampen, maar draait door heel Nederland en ook over de grens. {esc(a.get('regio_soorten', 'Van clubavonden en cafés tot tentfeesten, schoolfeesten, bruiloften en feesten op het water.'))} {esc(a.get('regio_extra', 'Van een volle club in Kampen tot een feest aan de andere kant van het land: we stonden onder andere in Dronten, Steenwijk en Apeldoorn.'))}</p>
<p>Waar je feest ook is: we komen naar je toe, desgewenst met eigen licht en geluid van UNITE AV.</p></div>
{nl_kaart()}</section>''')
    if a.get('duo_foto'):
        namen = ' en '.join(n for n, _, _ in a['leden'])
        tekst = ''.join(f'<div class="dj-duo-lid l{i}" tabindex="0"><strong>{esc(n)}</strong><span>{esc(t)}</span></div>' for i, (n, t, _) in enumerate(a['leden'], 1))
        lagen = ''.join(f'<span class="dj-spot s{i}" aria-hidden="true"></span><span class="dj-hot h{i}" aria-hidden="true"></span><span class="dj-naam n{i}" aria-hidden="true">{esc(n)}</span>' for i, (n, _, _) in enumerate(a['leden'], 1))
        out.append(f'<section class="sec"><h2>Wie zijn {esc(a["naam"])}?</h2><div class="dj-duo"><figure><img src="/fotos/{a["duo_foto"]}"{srcset(a["duo_foto"])} sizes="(max-width: 900px) 100vw, 700px" alt="{esc(namen)} van {esc(a["naam"])}" loading="lazy">{lagen}</figure><div class="dj-duo-txt">{tekst}</div></div></section>')
    else:
        tekst = ''.join(f'<div class="dj-duo-lid"><strong>{esc(n)}</strong><span>{esc(t)}</span></div>' for n, t, _ in a['leden'])
        out.append(f'<section class="sec"><h2>Wie zijn {esc(a["naam"])}?</h2><div class="dj-duo-txt dj-duo-solo">{tekst}</div></section>')
    links = ''.join(f'<a class="dj-link" href="{esc(u)}" target="_blank" rel="noopener noreferrer">{BRAND[n]}<span><strong>{esc(n)}</strong><small>{esc(s)}</small></span>{ic("arrow")}</a>' for n, s, u in a['links'])
    out.append(f'<section class="sec"><h2>Luister en volg</h2><div class="dj-links">{links}</div></section>')
    ideal = ''.join(f'<li>{esc(x)}</li>' for x in a['ideal'])
    feats = ''.join(f'<div class="feat">{ic(i)}<h3>{esc(t)}</h3><p>{esc(x)}</p></div>' for i, t, x in [
        ('booth', 'DJ-booth', 'Pioneer-apparatuur in een strakke booth, passend bij de zaal.'),
        ('speaker', 'Geluid', 'Speakers en subwoofers afgestemd op de ruimte en het aantal gasten.'),
        ('led', 'Licht', 'Moving heads, pixel tubes en accu pars voor een volle dansvloer.')])
    out.append(f'<section class="sec"><h2>Compleet met licht en geluid</h2><p class="desc">{esc(a["naam"])} kan los geboekt worden, of compleet met licht en geluid van UNITE AV. Dan regelen wij alles, van opbouw tot de laatste plaat.</p><div class="feats f3">{feats}</div><p class="dj-label">Ideaal voor</p><ul class="dj-gespeeld dj-voor">{ideal}</ul></section>')
    anders = [x for x in ACTS if x is not a and x['live']]
    ook = ''.join(f'<a href="/dj/{x["slug"]}/">{esc(x["naam"])}</a> of ' for x in anders)
    out.append(f'<section class="sec dj-ook"><p>Zoek je iets anders? Bekijk ook {ook}onze <a href="/drive-in-show/">drive-in show</a>, of <a href="/dj/">alle DJ\'s</a>.</p></section>')
    faq = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(t)}</p></details>' for q, t in a['faq'])
    out.append(f'<section class="sec"><h2>Veelgestelde vragen</h2><div class="d-faq">{faq}</div></section>')
    out.append(offer(a['naam'], 'DJ-boeking', f'{a["naam"]} boeken', 'Laat weten wanneer en waar je feest is. Je krijgt snel een voorstel, los of met licht en geluid.'))
    tail(out)
    dest = SITE / 'dj' / a['slug']; dest.mkdir(parents=True, exist_ok=True)
    (dest / 'index.html').write_text('\n'.join(out).replace('/verhuur/assets/verhuur.css"', f'/verhuur/assets/verhuur.css?v={CSSV}"'), encoding='utf-8')
    return url

def overview():
    url = f"{BASE}/dj/"
    title = 'DJ boeken: DJ-duo\'s en drive-in show, vanuit Kampen door heel Nederland | UNITE AV'
    desc = 'DJ boeken voor je feest? Kies DJ-duo 2 SIDES, PartyRush of een complete drive-in show, met eigen licht en geluid. Vanuit Kampen door heel Nederland. ★ 5,0 op Google.'
    kaarten = [dict(href=f'/dj/{a["slug"]}/', img=a['hero'], alt=a['hero_alt'], cat=a['kicker'], h=a['naam'], p=a['stijl'] + '. ' + a['lead'].split('. ')[0] + '.', pill=f'Bekijk {a["naam"]}') for a in ACTS if a['live']]
    kaarten.append(dict(href='/drive-in-show/', img='g-bruiloft.jpg', alt='Drive-in show met witte DJ-booth en lichtzuilen', cat='Allround DJ', h='Drive-in show', p='Allround DJ met licht en geluid in één pakket. Ideaal voor bruiloften, verjaardagen en bedrijfsfeesten.', pill='Bekijk drive-in show'))
    ld = [{'@context': 'https://schema.org', '@type': 'Service', 'name': 'DJ boeken', 'serviceType': 'DJ', 'url': url, 'description': desc, 'provider': BIZ,
           'areaServed': [{'@type': 'City', 'name': p} for p in ['Kampen', 'IJsselmuiden', 'Zwolle', 'Dronten', 'Elburg', 'Hattem']]},
          {'@context': 'https://schema.org', '@type': 'ItemList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': k['h'], 'url': BASE + k['href']} for i, k in enumerate(kaarten)]},
          {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': BASE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'DJ boeken', 'item': url}]}]
    out = [gen.head(title, desc, url, 'DJ boeken | UNITE AV', f'{BASE}/fotos/{ACTS[0]["hero"]}', ogtype='website', ld=ld)]
    out.append('<body class="d-page">\n' + gen.NAV.replace('{cur}', ''))
    out.append('<main id="inhoud">\n<div class="wrap">')
    out.append('<nav class="crumbs" aria-label="Kruimelpad"><ol><li><a href="/">Home</a></li><li aria-current="page">DJ boeken</li></ol></nav>')
    out.append(f'<section class="sec p-head"><span class="chip cat">DJ boeken</span><h1>DJ boeken voor je feest</h1><p class="desc">Op zoek naar een DJ voor je feest? Kies DJ-duo 2 SIDES, PartyRush of een complete drive-in show. Altijd mogelijk met eigen licht en geluid, dus je hebt één aanspreekpunt. Vanuit Kampen door heel Nederland.</p><div class="cta"><a class="btn" href="#offerte">Vraag beschikbaarheid aan</a><a class="btn ghost" href="tel:+31624418139">{ic("phone")}06 2441 8139</a></div></section>')
    cards = ''.join(f'''<a class="bcard" href="{k['href']}"><div class="bimg"><img src="/fotos/{k['img']}" alt="{esc(k['alt'])}" loading="lazy"><span class="bcat">{esc(k['cat'])}</span></div><div class="bbody"><strong>{esc(k['h'])}</strong><p>{esc(k['p'])}</p><span class="pill">{esc(k['pill'])} <i>{ic('arrow')}</i></span></div></a>''' for k in kaarten)
    out.append(f'<section class="sec"><div class="bgrid">{cards}</div></section>')
    kol = [x for x in ACTS if x['live']]
    muziek = {'2-sides': 'Moombahton, latin house, dance, hardhouse', 'partyrush': 'Remixen van de jaren 80 tot nu'}
    past = {'2-sides': 'Club, feest, festival, afterparty', 'partyrush': 'Feest, café, club, bruiloft'}
    rijen = [['Muziek'] + [muziek[x['thema']] for x in kol] + ['Allround, op verzoek'],
             ['Past bij'] + [past[x['thema']] for x in kol] + ['Bruiloft, verjaardag, bedrijf'],
             ['Licht en geluid'] + ['Los of compleet' for x in kol] + ['Altijd inbegrepen']]
    tab = ''.join(f'<tr><th scope="row">{esc(r[0])}</th>' + ''.join(f'<td>{esc(c)}</td>' for c in r[1:]) + '</tr>' for r in rijen)
    kop = ''.join(f'<th>{esc(x["naam"])}</th>' for x in kol)
    out.append(f'<section class="sec"><h2>Welke past bij jouw feest?</h2><div class="dj-tab"><table><thead><tr><th></th>{kop}<th>Drive-in show</th></tr></thead><tbody>{tab}</tbody></table></div></section>')
    faq = [('Wat kost een DJ boeken?', 'Dat hangt af van de duur, de locatie en of je licht en geluid erbij wilt. Je krijgt altijd vooraf een duidelijke offerte.'),
           ('In welke regio draaien jullie?', 'We komen uit Kampen en draaien door heel Nederland, en ook over de grens.'),
           ('Kan ik ook alleen de DJ boeken, zonder licht en geluid?', 'Ja. Staat er op de locatie al goede apparatuur, dan komen we alleen draaien.')]
    out.append('<section class="sec"><h2>Veelgestelde vragen</h2><div class="d-faq">' + ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(t)}</p></details>' for q, t in faq) + '</div></section>')
    out.append(offer('DJ boeken', 'DJ-boeking', 'Vraag beschikbaarheid aan', 'Laat weten wanneer en waar je feest is, en welke DJ je zoekt. Je hoort snel van ons.'))
    tail(out)
    dest = SITE / 'dj'; dest.mkdir(parents=True, exist_ok=True)
    (dest / 'index.html').write_text('\n'.join(out).replace('/verhuur/assets/verhuur.css"', f'/verhuur/assets/verhuur.css?v={CSSV}"'), encoding='utf-8')
    return url

DJ_JS = '''(function(){
var c=document.getElementById('collage'),m=document.querySelector('.dj-meer button');
if(m&&c){m.addEventListener('click',function(){var o=c.classList.toggle('open');m.setAttribute('aria-expanded',o);m.textContent=o?'Toon minder foto\\'s':m.dataset.t;if(!o)c.scrollIntoView({block:'start'});});m.dataset.t=m.textContent;}
var d=document.querySelector('var i=d.querySelector('img'),p=d.querySelector('figcaption'),t=[].slice.call(document.querySelectorAll('.dj-tegel[data-full]')),k=0;
function toon(n){k=(n+t.length)%t.length;var b=t[k];i.src=b.dataset.full;i.alt=b.querySelector('img').alt;p.textContent=b.dataset.cap+'  ·  '+(k+1)+' / '+t.length;}
t.forEach(function(b,n){b.addEventListener('click',function(){toon(n);d.showModal();});});
d.querySelector('.prev').addEventListener('click',function(){toon(k-1);});
d.querySelector('.next').addEventListener('click',function(){toon(k+1);});
d.querySelector('d.addEventListener('keydown',function(e){if(e.key==='ArrowLeft')toon(k-1);if(e.key==='ArrowRight')toon(k+1);});
var x0=null;d.addEventListener('touchstart',function(e){x0=e.touches[0].clientX;},{passive:true});
d.addEventListener('touchend',function(e){if(x0===null)return;var dx=e.changedTouches[0].clientX-x0;if(Math.abs(dx)>40)toon(k+(dx<0?1:-1));x0=null;});
d.addEventListener('click',function(e){if(e.target===d)d.close();});
})();
'''
LB_JS = '<script src="/verhuur/assets/dj.js" defer></script>'

import hashlib
CSS = '''
/* ---------- DJ-acts ---------- */
/* menu met DJ boeken: niet laten afbreken op middelgrote schermen */
.nav ul a { white-space: nowrap; }
@media (min-width: 901px) and (max-width: 1180px) { .nav ul { gap: 18px; } .nav ul a { font-size: 15px; } }
.dj-facts { display: grid; grid-template-columns: repeat(3, 1fr); margin: 0; border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); }
.dj-facts > div { padding: 22px 28px; }
.dj-facts > div + div { border-left: 1px solid var(--line); }
.dj-facts > div:first-child { padding-left: 0; }
.dj-facts dt { color: var(--grey); font-size: 13px; text-transform: uppercase; letter-spacing: .1em; margin-bottom: 6px; }
.dj-facts dd { margin: 0; font: 900 clamp(20px, 2.2vw, 28px)/1.15 "Arial Black", Arial, sans-serif; color: var(--ink); }
.dj-leden { display: grid; grid-template-columns: repeat(2, 1fr); gap: 20px; }
.dj-lid { background: var(--white); border: 1px solid var(--line); border-radius: 18px; overflow: hidden; display: grid; grid-template-columns: 180px 1fr; }
.dj-lid img { width: 100%; height: 100%; aspect-ratio: 1; object-fit: cover; background: #161616; }
.dj-lid figcaption { padding: 20px 22px; display: flex; flex-direction: column; justify-content: center; gap: 6px; }
.dj-lid strong { font-family: "Arial Black", Arial, sans-serif; font-size: 22px; }
.dj-lid span { color: var(--grey); font-size: 16px; }
.dj-links { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
.dj-link { display: flex; align-items: center; gap: 14px; padding: 18px 20px; background: var(--ink); color: #fff; border-radius: 16px; text-decoration: none; }
.dj-link .dj-merk { width: 30px; height: 30px; flex: none; }
.dj-merk.sc { color: #FF5500; } .dj-merk.ig { color: #E4405F; } .dj-merk.www { color: var(--act, var(--cyan)); }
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
.act main { --cyan: var(--act); --cyan-deep: var(--act-deep); --link-on: var(--act-on); }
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
.dj-collage { columns: 3 300px; column-gap: 14px; margin-top: 18px; }
.dj-tegel { position: relative; overflow: hidden; border-radius: 16px; margin: 0 0 14px; background: #111; break-inside: avoid; display: block; }
.dj-tegel img { width: 100%; height: auto; display: block; transition: transform .5s ease; }
.dj-tegel:hover img { transform: scale(1.03); }
.dj-tegel figcaption { position: absolute; left: 12px; bottom: 12px; z-index: 1; background: rgba(10,10,12,.78); color: #fff; font-size: 13px; padding: 5px 12px 5px 24px; border-radius: 999px; }
.dj-tegel figcaption::before { content: ""; position: absolute; left: 10px; top: 50%; width: 8px; height: 8px; margin-top: -4px; border-radius: 50%; background: var(--act); }
.dj-cta { background: var(--act-bg); color: #fff; cursor: pointer; padding: 28px; display: flex; flex-direction: column; justify-content: center; gap: 8px; border-left: 6px solid var(--act); }
.dj-cta strong { font: 900 28px/1.1 "Arial Black", Arial, sans-serif; }
.dj-cta span::before { display: none; }
.dj-cta span { position: static; background: none; border: 0; padding: 0; color: #C9CDD1; font-size: 16px; }
.dj-cta i { font-style: normal; align-self: flex-start; margin-top: 6px; background: var(--act) !important; color: var(--act-on) !important; }
@keyframes djIn { from { opacity: 0; transform: translateY(12px); } to { opacity: 1; transform: none; } }
.dj-meer { text-align: center; margin-top: 22px; }
.act-bg { animation: djKen 24s ease-in-out infinite alternate; transform-origin: 60% 50%; }
@keyframes djKen { from { transform: scale(1); } to { transform: scale(1.08); } }
.dj-regio { display: grid; grid-template-columns: 1.5fr 1fr; gap: 32px; align-items: center; }
.dj-regio p { color: var(--grey); font-size: 17px; line-height: 1.6; margin-top: 12px; }
.act .sec > .desc + .dj-gespeeld { margin-top: 18px; }
.dj-soorten { margin-top: 36px; background: var(--act-bg); color: #fff; border-radius: 24px; padding: 36px; position: relative; overflow: hidden; }
.dj-soorten::before { content: ""; position: absolute; right: -80px; top: -80px; width: 260px; height: 260px; border-radius: 50%; background: radial-gradient(circle, color-mix(in srgb, var(--act) 35%, transparent), transparent 70%); pointer-events: none; }
.dj-boeken { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; margin-top: 20px; }
.dj-boek { border-radius: 22px; padding: 30px; background: var(--white); border: 1px solid var(--line); }
.dj-boek.b2 { background: var(--act-bg); color: #fff; border-color: var(--act-bg); }
.dj-boek .dj-label { margin: 0 0 8px; color: var(--act); }
.dj-boek h3 { font: 900 24px/1.2 "Arial Black", Arial, sans-serif; margin: 0 0 10px; }
.dj-boek.b2 h3 { color: #fff; }
.dj-boek > p:not(.dj-label) { color: var(--grey); font-size: 16px; line-height: 1.6; margin: 0; }
.dj-boek.b2 > p:not(.dj-label) { color: #C9CDD1; }
.dj-boek ul { list-style: none; padding: 0; margin: 20px 0 0; display: flex; flex-wrap: wrap; gap: 8px; }
.dj-boek li { border: 1px solid var(--line); border-radius: 999px; padding: 7px 14px; font-size: 14px; font-weight: bold; }
.dj-boek.b2 li { border-color: rgba(255,255,255,.16); background: rgba(255,255,255,.05); }
@media (max-width: 900px) { .dj-boeken { grid-template-columns: 1fr; } .dj-boek { padding: 24px 20px; } }
.dj-soorten .dj-label { margin: 0 0 8px; color: var(--act); }
.dj-soorten h3 { font: 900 clamp(22px, 2.6vw, 30px)/1.15 "Arial Black", Arial, sans-serif; color: #fff; max-width: 760px; margin: 0; }
.dj-soorten > p:not(.dj-label) { color: #C9CDD1; font-size: 17px; line-height: 1.6; max-width: 720px; margin: 12px 0 0; }
.dj-soorten ul { list-style: none; padding: 0; margin: 26px 0 0; display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; }
.dj-soorten li.dj-soort-cta { padding: 0; background: var(--act); border-color: var(--act); }
.dj-soort-cta a { display: flex; flex-direction: column; gap: 4px; padding: 16px 18px; height: 100%; color: var(--act-on); text-decoration: none; }
.dj-soorten li.dj-soort-cta span { color: var(--act-on); opacity: .9; font-weight: bold; }
.dj-soorten li.dj-soort-cta:hover { background: var(--act-deep); }
.dj-soorten li { background: rgba(255,255,255,.05); border: 1px solid rgba(255,255,255,.08); border-left: 4px solid var(--act); border-radius: 14px; padding: 16px 18px; display: flex; flex-direction: column; gap: 4px; transition: background .3s, transform .3s; }
.dj-soorten li:hover { background: rgba(255,255,255,.09); transform: translateY(-2px); }
.dj-soorten li strong { font-size: 17px; }
.dj-soorten li span { color: #AEB6BD; font-size: 14px; }
@media (max-width: 900px) { .dj-soorten { padding: 26px 20px; } .dj-soorten ul { grid-template-columns: 1fr 1fr; } }
@media (max-width: 520px) { .dj-soorten ul { grid-template-columns: 1fr; } }
.dj-label { margin: 28px 0 12px; font-size: 13px; font-weight: bold; text-transform: uppercase; letter-spacing: .08em; color: var(--grey); }
.dj-gespeeld.dj-voor { margin-top: 0; }
.act .sec > .desc + .feats { margin-top: 18px; }
.dj-regio { grid-template-columns: 1fr 1.1fr; }
.dj-kaart { margin: 0; background: var(--act-bg); border-radius: 24px; padding: 26px; position: relative; overflow: hidden; }
.dj-kaart svg { width: 100%; max-width: 460px; height: auto; display: block; margin: 0 auto; }
.nl-stipje { fill: rgba(255,255,255,.16); }
.nl-land { fill: url(#nl-stip); }
.nl-rand { fill: rgba(255,255,255,.025); stroke: rgba(255,255,255,.22); stroke-width: 1; stroke-linejoin: round; }
.nl-g0 { stop-color: var(--act); stop-opacity: .28; } .nl-g1 { stop-color: var(--act); stop-opacity: 0; }
.nl-boog { fill: none; stroke: var(--act); stroke-opacity: .28; stroke-width: 1.1; stroke-linecap: round; }
.nl-flits { fill: none; stroke: #fff; stroke-width: 1.8; stroke-linecap: round; stroke-dasharray: 6 100; stroke-dashoffset: 6; opacity: .9; animation: nlFlits 4.8s ease-in-out infinite; }
.nl-flits.d1 { animation-delay: .45s; } .nl-flits.d2 { animation-delay: .9s; } .nl-flits.d3 { animation-delay: 1.35s; } .nl-flits.d4 { animation-delay: 1.8s; }
.nl-flits.d5 { animation-delay: 2.25s; } .nl-flits.d6 { animation-delay: 2.7s; } .nl-flits.d7 { animation-delay: 3.15s; } .nl-flits.d8 { animation-delay: 3.6s; } .nl-flits.d9 { animation-delay: 4.05s; }
@keyframes nlFlits { 0% { stroke-dashoffset: 6; opacity: 0; } 8% { opacity: .9; } 55% { stroke-dashoffset: -100; opacity: .9; } 60%, 100% { stroke-dashoffset: -100; opacity: 0; } }
.nl-doel { fill: var(--act); }
.nl-pin { fill: var(--act); stroke: #fff; stroke-width: 2.5; }
.nl-puls { fill: none; stroke: var(--act); stroke-width: 1.5; transform-box: fill-box; transform-origin: center; animation: nlPuls 2.8s ease-out infinite; }
@keyframes nlPuls { from { transform: scale(1); opacity: .8; } to { transform: scale(3.6); opacity: 0; } }
.nl-txt { fill: #fff; font: bold 15px Arial, sans-serif; letter-spacing: .02em; }
.dj-kaart figcaption { display: flex; justify-content: space-between; gap: 12px; flex-wrap: wrap; color: #AEB6BD; font-size: 13px; letter-spacing: .06em; text-transform: uppercase; border-top: 1px solid rgba(255,255,255,.08); padding-top: 14px; margin-top: 8px; }
.dj-kaart figcaption span:first-child { color: #fff; display: inline-flex; align-items: center; gap: 8px; }
.dj-kaart figcaption span:first-child::before { content: ""; width: 8px; height: 8px; border-radius: 50%; background: var(--act); }
@media (prefers-reduced-motion: reduce) { .nl-flits, .nl-puls { animation: none; display: none; } }
.dj-plaatsen { list-style: none; padding: 0; margin: 0; display: flex; flex-wrap: wrap; gap: 10px; }
.dj-plaatsen li { background: var(--white); border: 1px solid var(--line); border-radius: 999px; padding: 9px 16px; font-weight: bold; display: inline-flex; align-items: center; gap: 8px; }
.dj-plaatsen li::before { content: ""; width: 8px; height: 8px; border-radius: 50%; background: var(--act); }
@media (prefers-reduced-motion: reduce) { .act-bg { animation: none; } }
.dj-duo { display: grid; grid-template-columns: 1.4fr 1fr; gap: 20px; align-items: stretch; }
.dj-duo figure { margin: 0; border-radius: 18px; overflow: hidden; background: #111; position: relative; }
.dj-spot, .dj-naam { position: absolute; pointer-events: none; opacity: 0; transition: opacity .5s ease, transform .5s ease; }
.dj-spot { inset: 0; }
.dj-spot.s1 { background: radial-gradient(ellipse 24% 62% at var(--p1) 52%, transparent 40%, color-mix(in srgb, var(--act) 13%, transparent) 72%, transparent 100%), linear-gradient(90deg, rgba(10,10,12,0) 46%, rgba(10,10,12,.45) 64%); }
.dj-spot.s2 { background: radial-gradient(ellipse 24% 62% at var(--p2) 52%, transparent 40%, color-mix(in srgb, var(--act) 13%, transparent) 72%, transparent 100%), linear-gradient(270deg, rgba(10,10,12,0) 46%, rgba(10,10,12,.45) 64%); }
.dj-hot { position: absolute; top: 0; bottom: 0; width: 48%; cursor: default; }
.dj-hot.h1 { left: 4%; } .dj-hot.h2 { right: 4%; }
.dj-naam { bottom: 16px; transform: translateY(8px); background: var(--act); color: var(--act-on); font: 900 15px/1 "Arial Black", Arial, sans-serif; padding: 8px 14px; border-radius: 999px; box-shadow: 0 6px 20px rgba(0,0,0,.25); }
.dj-naam.n1 { left: var(--n1); } .dj-naam.n2 { left: var(--n2); }
.dj-duo { --p1: 33%; --p2: 72%; --n1: 24%; --n2: 62%; }
.act-partyrush .dj-duo { --p2: 67%; --n2: 59%; }
.act-partyrush .act-logo img { height: 140px; }
.act-partyrush .act-bg { object-position: 80% 50%; }
@media (max-width: 700px) { .act-partyrush .act-logo img { height: 100px; } }
.dj-duo-lid { transition: transform .35s ease, box-shadow .35s ease, border-color .35s ease; cursor: default; outline: none; }
.dj-duo:has(.l1:hover, .l1:focus, .h1:hover) .s1, .dj-duo:has(.l1:hover, .l1:focus, .h1:hover) .n1,
.dj-duo:has(.l2:hover, .l2:focus, .h2:hover) .s2, .dj-duo:has(.l2:hover, .l2:focus, .h2:hover) .n2 { opacity: 1; transform: none; }
.dj-duo:has(.h1:hover) .l1, .dj-duo-lid.l1:hover, .dj-duo-lid.l1:focus,
.dj-duo:has(.h2:hover) .l2, .dj-duo-lid.l2:hover, .dj-duo-lid.l2:focus { transform: translateY(-3px); border-color: var(--act); box-shadow: 0 0 0 1px var(--act), 0 14px 34px color-mix(in srgb, var(--act) 22%, transparent); }
@media (prefers-reduced-motion: reduce) { .dj-spot, .dj-naam, .dj-duo-lid { transition: none; } }
.dj-duo img { width: 100%; height: 100%; object-fit: cover; display: block; }
.dj-duo-txt { display: grid; gap: 16px; }
.dj-duo-lid { background: var(--white); border: 1px solid var(--line); border-left: 5px solid var(--act); border-radius: 16px; padding: 22px 24px; display: flex; flex-direction: column; justify-content: center; gap: 6px; }
.dj-duo-lid strong { font: 900 22px/1.2 "Arial Black", Arial, sans-serif; }
.dj-duo-lid span { color: var(--grey); font-size: 16px; }
.dj-gespeeld { list-style: none; padding: 0; margin: 0; display: flex; flex-wrap: wrap; gap: 10px; }
.dj-gespeeld li { background: var(--white); border: 1px solid var(--line); border-radius: 999px; padding: 9px 16px; display: inline-flex; align-items: center; gap: 8px; }
.dj-gespeeld li::before { content: ""; width: 8px; height: 8px; border-radius: 50%; background: var(--act); }
.act-logo { margin-bottom: 20px; }
.wm-2s { display: inline-block; background: #E63228; color: #fff; font: 900 30px/1 "Arial Black", Arial, sans-serif; letter-spacing: .02em; padding: 10px 16px; outline: 6px solid #141515; box-shadow: 0 0 0 9px #fff; }
.wm-pr { display: inline-block; color: #FFA200; font: 900 32px/1 "Arial Black", Arial, sans-serif; letter-spacing: .06em; border: 3px solid #FFA200; border-radius: 10px; padding: 8px 14px; }
.act-flow { grid-template-columns: repeat(4, 1fr); } .act-flow.n5 { grid-template-columns: repeat(5, 1fr); }
.dj-duo-solo { grid-template-columns: 1fr 1fr; }
.act-flow li::before { background: var(--act) !important; color: var(--act-on) !important; }
@media (max-width: 900px) { .act-hero { min-height: 560px; } .act-hero-txt { padding: 28px 22px; } .act-hero::before { background: linear-gradient(0deg, rgba(10,10,12,.95) 0%, rgba(10,10,12,.7) 60%, rgba(10,10,12,.3) 100%); } .dj-collage { columns: 2 150px; column-gap: 10px; } .dj-tegel { margin-bottom: 10px; } .dj-tegel figcaption { font-size: 11px; left: 8px; bottom: 8px; } .act-flow { grid-template-columns: 1fr 1fr; } }
@media (max-width: 900px) { .dj-facts > div { padding: 16px 0; } .dj-facts > div + div { border-left: 0; border-top: 1px solid var(--line); } .dj-regio, .dj-duo, .dj-facts, .dj-links, .dj-leden { grid-template-columns: 1fr; } .dj-lid { grid-template-columns: 120px 1fr; } }
'''

CSSV = hashlib.md5(CSS.encode()).hexdigest()[:8]

if __name__ == '__main__':
    css = SITE / 'verhuur/assets/verhuur.css'
    t = css.read_text()
    i = t.find('\n/* ---------- DJ-acts')
    if i >= 0: t = t[:i]
    css.write_text(t.rstrip() + '\n' + CSS)
    CSSV = hashlib.md5(css.read_bytes()).hexdigest()[:8]  # hele bestand, zodat elke CSS-wijziging de cache breekt
    urls = [overview()] + [act_page(a) for a in ACTS if a['live']]
    sm = SITE / 'sitemap.xml'; t = sm.read_text()
    for u in urls:
        if u not in t:
            t = t.replace('</urlset>', f'  <url>\n    <loc>{u}</loc>\n    <lastmod>2026-12-15</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.8</priority>\n  </url>\n</urlset>')
    sm.write_text(t)
    print('\n'.join(urls))
