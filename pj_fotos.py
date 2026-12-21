"""Projectfoto's: draaien volgens EXIF, bijsnijden, verkleinen, metadata eraf (opnieuw opslaan zonder EXIF)."""
import sys
from pathlib import Path
from PIL import Image, ImageOps
U = Path('/mnt/user-data/uploads'); OUT = Path(sys.argv[1]) / 'fotos'
# naam, bron, crop (l, t, r, b)
FOTOS = [
 ('mallemok-zaal', '67561516-image.jpg', (0, 0, 1, 1)),
 ('mallemok-trap', 'c42d2759-image.jpg', (0, 0, 1, 1)),
 ('mallemok-trap-kleur', '2fbaa604-image.jpg', (0, 0, 1, 1)),
 ('oudkampen-booth', '6ee1743d-image.jpg', (0, 0, 1, 1)),
 ('oudkampen-gevel', 'c156024e-image.jpg', (0, 0, 1, 1)),
 ('oudkampen-plein', '283b5dbe-image.jpg', (0, 0, 1, 1)),
 ('oudkampen-boom', '375de461-image.jpg', (0, 0, 1, 1)),
 ('oudkampen-tent-blauw', '818db205-image.jpg', (0, 0, 1, 1)),
 ('oudkampen-tent-dag', '20391190-image.jpg', (0, 0, 1, 1)),
 ('oudkampen-tent-roze', '30cf0db3-image.jpg', (0, 0, 1, 1)),
]
for naam, bron, (l, t, r, b) in FOTOS:
    im = ImageOps.exif_transpose(Image.open(U / bron)).convert('RGB')
    W, H = im.size; im = im.crop((round(l*W), round(t*H), round(r*W), round(b*H)))
    im.thumbnail((1200, 1600), Image.LANCZOS)
    im.save(OUT / f'{naam}.jpg', 'JPEG', quality=82, optimize=True, progressive=True)
    print(naam, im.size)
