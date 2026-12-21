"""Projectfoto's: draaien volgens EXIF, bijsnijden, verkleinen, metadata eraf (opnieuw opslaan zonder EXIF)."""
import sys
from pathlib import Path
from PIL import Image, ImageOps, ImageFilter, ImageDraw
U = Path('/mnt/user-data/uploads'); OUT = Path(sys.argv[1]) / 'fotos'
# naam, bron, crop (l, t, r, b), vervaagde vlakken (l, t, r, b) als fractie van de bijgesneden foto
VAAG = {
 'oudkampen-sneeuwpop': [(.32, .52, .41, .60)],   # logo dat niet genoemd wordt
 'oudkampen-booth-avond': [(.56, .46, .66, .57)],  # bezoeker achter de booth
 'oudkampen-boom-avond': [(0, .22, .2, .42), (.45, .22, .6, .42)],  # bezoekers op de achtergrond
}
def vaag(im, vlakken):
    W, H = im.size
    wazig = im.filter(ImageFilter.GaussianBlur(W * .02))
    m = Image.new('L', im.size, 0); d = ImageDraw.Draw(m)
    for l, t, r, b in vlakken: d.ellipse((l*W, t*H, r*W, b*H), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(W * .02))
    return Image.composite(wazig, im, m)

FOTOS = [
 ('mallemok-zaal', '67561516-image.jpg', (0, 0, 1, 1)),
 ('mallemok-trap', 'c42d2759-image.jpg', (0, 0, 1, 1)),
 ('oudkampen-booth', '6ee1743d-image.jpg', (0, 0, 1, 1)),
 ('oudkampen-gevel', 'c156024e-image.jpg', (0, 0, 1, 1)),
 ('oudkampen-plein', '283b5dbe-image.jpg', (0, 0, 1, 1)),
 ('oudkampen-boom', '375de461-image.jpg', (0, 0, 1, 1)),
 ('oudkampen-tent-blauw', '818db205-image.jpg', (0, 0, 1, 1)),
 ('oudkampen-tent-dag', '20391190-image.jpg', (0, 0, 1, 1)),
 ('oudkampen-sneeuwpop', '5c4753a5-image.jpg', (0, 0, 1, 1)),
 ('oudkampen-boom-avond', '6b4af73d-image.jpg', (.2, 0, 1, 1)),
 ('oudkampen-booth-avond', 'ff7cea80-image.png', (0, 0, 1, 1)),
 ('oudkampen-tent-roze', '30cf0db3-image.jpg', (0, 0, 1, 1)),
]
for naam, bron, (l, t, r, b) in FOTOS:
    im = ImageOps.exif_transpose(Image.open(U / bron)).convert('RGB')
    W, H = im.size; im = im.crop((round(l*W), round(t*H), round(r*W), round(b*H)))
    if naam in VAAG: im = vaag(im, VAAG[naam])
    im.thumbnail((1200, 1600), Image.LANCZOS)
    im.save(OUT / f'{naam}.jpg', 'JPEG', quality=82, optimize=True, progressive=True)
    print(naam, im.size)
