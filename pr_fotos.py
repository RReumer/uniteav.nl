"""PartyRush-foto's: bijsnijden, draaien, verkleinen, metadata eraf. Plus logo en persfoto op merkachtergrond."""
import sys
from pathlib import Path
from PIL import Image, ImageOps, ImageDraw, ImageFilter
Image.MAX_IMAGE_PIXELS = None
U = Path('/mnt/user-data/uploads')
OUT = Path(sys.argv[1]) / 'fotos' / 'dj'; OUT.mkdir(parents=True, exist_ok=True)
# naam, bron, crop (l, t, r, b), draaiing (graden tegen de klok in)
FOTOS = [
 ('partyrush-hero',          '763b512f-image.jpg', (0, .2, .7, .75), 0),
 ('partyrush-kamperuit-duo', 'b1c50cd9-image.jpg', (0, 0, 1, 1), 0),
 ('partyrush-hanze-podium',  '1797435123164_image.png', (0, 0, 1, 1), 0),
 ('partyrush-hanze-duo',     'a551ad27-image.png', (0, 0, 1, 1), 0),
 ('partyrush-hanze-mic',     'cd6d9905-image.png', (0, 0, 1, 1), 90),
 ('partyrush-rits-duo',      '1797435215932_image.png', (0, 0, 1, 1), 0),
 ('partyrush-rits-decks',    '1797435242055_image.png', (0, 0, 1, 1), 90),
 ('partyrush-tent-publiek',  'be339465-image.jpg', (0, 0, 1, 1), 0),
 ('partyrush-tent-podium',   'f16667b2-image.jpg', (0, 0, 1, 1), 0),
 ('partyrush-kamperuit-arm', '219a8931-image.jpg', (0, 0, 1, 1), 0),
 ('partyrush-kamperuit-wijs','100c09a7-image.jpg', (0, 0, 1, 1), 0),
 ('partyrush-barbaars',      'c09f4d7f-image.jpg', (0, 0, 1, 1), 0),
 ('partyrush-loods',         'c4b035d0-image.jpg', (0, 0, 1, 1), 0),
 ('partyrush-loods-vlam',    '216ae601-image.jpg', (0, 0, 1, 1), 0),
]
def opslaan(im, naam):
    for w, suf in [(1800, ''), (900, '-900')]:
        x = im.copy(); x.thumbnail((w, w*2), Image.LANCZOS)
        x.save(OUT / f'{naam}{suf}.jpg', 'JPEG', quality=82, optimize=True, progressive=True)
for naam, bron, (l, t, r, b), rot in FOTOS:
    im = ImageOps.exif_transpose(Image.open(U / bron)).convert('RGB')
    if rot: im = im.rotate(rot, expand=True)
    W, H = im.size
    im = im.crop((round(l*W), round(t*H), round(r*W), round(b*H)))
    opslaan(im, naam); print(naam, im.size)
# RAW-foto (Sony ARW)
import rawpy
raw = Image.fromarray(rawpy.imread(str(U / '_DSC3823.ARW')).postprocess(use_camera_wb=True))
opslaan(raw, 'partyrush-tent-duo'); print('partyrush-tent-duo', raw.size)
# logo: transparant, bijgesneden
lg = Image.open(U / '22232880-image.png').convert('RGBA'); lg = lg.crop(lg.getbbox())
lg.thumbnail((600, 600), Image.LANCZOS); lg.save(OUT / 'partyrush-logo.png', optimize=True); print('logo', lg.size)
# persfoto: vrijstaand op donkere PartyRush-achtergrond met amber gloed
from rembg import remove, new_session
p = Image.open(U / '57b61907-image.png').convert('RGB')
p = remove(p, session=new_session('isnet-general-use'), post_process_mask=True); p = p.crop(p.getbbox())
FW, FH = 1500, 1000
s = 930 / p.height; p = p.resize((round(p.width*s), round(p.height*s)), Image.LANCZOS)
bg = Image.new('RGB', (FW, FH), (28, 20, 8))
gl = Image.new('L', (FW, FH), 0); d = ImageDraw.Draw(gl); d.ellipse((250, 120, 1250, 1300), fill=170)
gl = gl.filter(ImageFilter.GaussianBlur(160)); bg.paste((255, 162, 0), (0, 0), gl.point(lambda v: int(v*.55)))
x = round(FW*.50 - p.width*.52); bg.paste(p, (x, FH - p.height), p)
opslaan(bg, 'partyrush-duo'); print('duo', bg.size, 'x', x, p.size)
