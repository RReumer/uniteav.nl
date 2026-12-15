"""Verwerkt DJ-foto's: bijsnijden (watermerk weg), verkleinen, metadata eraf."""
import sys
from pathlib import Path
from PIL import Image, ImageOps
Image.MAX_IMAGE_PIXELS = None
U = Path('/mnt/user-data/uploads')
OUT = Path(sys.argv[1]) / 'fotos' / 'dj'; OUT.mkdir(parents=True, exist_ok=True)
# naam, bron, crop als fracties (l, t, r, b)
FOTOS = [
 ('2sides-hero',      '2457d082-image.jpg', (0, 0, 1, .78)),
 ('2sides-duo',       'd208dd87-image.jpg', (0, 0, 1, 1)),
 ('2sides-remco',     'd208dd87-image.jpg', (.14, .02, .50, .66)),
 ('2sides-jarnick',   'd208dd87-image.jpg', (.55, .06, .91, .70)),
 ('2sides-havenplein','b75964af-image.jpg', (0, 0, 1, .74)),
 ('2sides-podium',    'fe48e123-image.jpg', (0, 0, 1, 1)),
 ('2sides-paars',     '48b2b974-image.jpg', (.15, 0, 1, 1)),
 ('2sides-booth',     'Cultus_IIN_-_15-04-2023__17_.jpg', (0, 0, 1, 1)),
 ('2sides-tent',      '3df1a894-image.jpg', (0, .25, 1, 1)),
 ('2sides-wit',       '80d895cc-image.jpg', (0, 0, 1, .78)),
 ('2sides-co2',       '14cb3c18-image.jpg', (.30, .10, 1, .80)),
 ('2sides-oranje',    '9328362a-image.jpg', (.15, .15, .90, .78)),
    ('2sides-signs',     '24e3cf37-image.jpg', (.12, 0, .90, .78)),
 ('2sides-confetti',  'dc8f87e2-image.jpg', (0, 0, 1, .78)),
 ('2sides-bruiloft',  'ecddde52-image.jpg', (0, .22, 1, .80)),
 ('2sides-sail-duo',  'c9781cad-image.jpg', (0, 0, 1, 1)),
 ('2sides-sail',      '24f352e7-image.jpg', (0, 0, 1, 1)),
 ('2sides-sail-oranje','8ed0cf31-image.jpg', (0, 0, 1, 1)),
 ('2sides-kamperuit-duo','0dfc9704-image.jpg', (0, .15, 1, .85)),
 ('2sides-kamperuit-mic','3b0d87ca-image.jpg', (0, 0, 1, 1)),
 ('2sides-hanzestad', '2ed8c8b8-image.jpg', (.25, .15, .90, .80)),
    ('2sides-majesteit-co2', 'c7c8e39c-image.jpg', (0, 0, 1, 1)),
 ('2sides-majesteit-duo', '6ebf2c0e-image.jpg', (.15, 0, .85, .85)),
 ('2sides-majesteit-zomer', '5f2d1a53-image.jpg', (.15, .1, .90, .95)),
 ('2sides-majesteit-decks', '74e32196-image.jpg', (0, .2, 1, 1)),
    ('2sides-ijsselmuiden', 'ae3b70bf-image.jpg', (0, .04, 1, 1)),
 ('2sides-boot-zon',  '603dde94-image.jpg', (0, .30, 1, .97)),
 ('2sides-boot',      'eea9f190-image.jpg', (.14, .08, .92, .82)),
 ('2sides-confetti-duo', 'a4037af1-image.jpg', (.12, .12, .86, 1)),
 ('2sides-confetti-mix', '44bcb0b8-image.jpg', (0, 0, 1, 1)),
 ('2sides-podium-kampen', 'e80e6fc3-image.jpg', (0, 0, 1, 1)),
 ('2sides-kamperveen', '6658eac9-image.jpg', (0, 0, 1, 1)),
]
for naam, bron, (l, t, r, b) in FOTOS:
    im = ImageOps.exif_transpose(Image.open(U / bron)).convert('RGB')
    W, H = im.size
    im = im.crop((round(l*W), round(t*H), round(r*W), round(b*H)))
    for w, suf in [(1800, ''), (900, '-900')]:
        x = im.copy(); x.thumbnail((w, w*2), Image.LANCZOS)
        x.save(OUT / f'{naam}{suf}.jpg', 'JPEG', quality=82, optimize=True, progressive=True)  # opnieuw opslaan = geen metadata
    print(naam, im.size)
# logo: alleen het rode vlak
lg = Image.open(U / '63302096-image.png').convert('RGB')
import numpy as np
a = np.asarray(lg).astype(int); m = (a.sum(2) > 60)
ys, xs = np.where(m); lg = lg.crop((xs.min(), ys.min(), xs.max()+1, ys.max()+1))
lg.save(OUT / '2sides-logo.png', optimize=True); print('logo', lg.size)
