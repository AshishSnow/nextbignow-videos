"""rembg (isnet-general-use, already on disk) -> comicify -> white sticker border. usage: cutout.py SRC_DIR key1 key2 ...  (panel:key keeps full photo)"""
import sys, os, json
from PIL import Image
from rembg import remove, new_session
from comicfx import comicify, sticker
SRC = sys.argv[1]; OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sc', 'img'); os.makedirs(OUT, exist_ok=True)
got = json.load(open(os.path.join(SRC, 'got.json')))
cr = {}
S = new_session('isnet-general-use')
for spec in sys.argv[2:]:
    panel = spec.startswith('panel:'); k = spec.split(':')[-1]
    f = [x for x in os.listdir(SRC) if x.split('.')[0] == k][0]
    im = Image.open(os.path.join(SRC, f)).convert('RGB'); im.thumbnail((1400, 1400))
    if panel:
        comicify(im).save(os.path.join(OUT, k + '_comic.png'))
    else:
        cut = remove(im, session=S); cut = cut.crop(cut.getbbox())
        rgb = comicify(cut.convert('RGB')).convert('RGBA'); rgb.putalpha(cut.split()[3]); sticker(rgb).save(os.path.join(OUT, k + '_cut.png'))
    import re
    if k in got: g = got[k]; cr[k] = dict(author=g["author"], license=g["license"], title=g["title"], page=g["page"])
    print('done', k)
json.dump(cr, open(os.path.join(OUT, 'credits.json'), 'w'), indent=1)
