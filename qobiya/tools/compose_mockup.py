"""Place a 4500x5400 back design onto the blank Printful mockups, using the print
position measured from an existing printed mockup (MACHI MOCHKIL).
usage: python3 compose_mockup.py design/<name>_retro_4500x5400.png <name> [dust]
(dust = felpa crema: usa mockup/dust_blank_back_* e salva <name>_dust_back_*)"""
import sys
from PIL import Image, ImageChops, ImageFilter
ROOT = __file__.rsplit('/tools/', 1)[0]
REF = f"{ROOT}/design/mm_retro_4500x5400.png"
def box(printed, blank):
    a = Image.open(printed).convert('RGB'); b = Image.open(blank).convert('RGB')
    d = ImageChops.difference(a, b).convert('L').point(lambda v: 255 if v > 40 else 0).filter(ImageFilter.MedianFilter(5))
    return d.getbbox()
def place(design_path, blank, printed_ref, out, ref_blank=None):
    ref = Image.open(REF); rb = ref.getchannel('A').getbbox()
    tb = box(printed_ref, ref_blank or blank)
    s = (tb[2] - tb[0]) / (rb[2] - rb[0])
    ox = tb[0] - rb[0] * s; oy = tb[1] - rb[1] * s
    des = Image.open(design_path).convert('RGBA')
    W, H = int(des.width * s), int(des.height * s)
    des = des.resize((W, H), Image.LANCZOS)
    # soften slightly and reduce brightness a touch so it looks printed on fabric
    r, g, b_, a = des.split(); a = a.point(lambda v: int(v * 0.93))
    des = Image.merge('RGBA', (r, g, b_, a)).filter(ImageFilter.GaussianBlur(0.6))
    base = Image.open(blank).convert('RGBA')
    layer = Image.new('RGBA', base.size, (0, 0, 0, 0)); layer.paste(des, (int(ox), int(oy)), des)
    # keep the print inside the garment (garment alpha)
    ga = base.getchannel('A'); la = ImageChops.multiply(layer.getchannel('A'), ga); layer.putalpha(la)
    base.alpha_composite(layer); base.save(out)
name = sys.argv[2]; col = sys.argv[3] if len(sys.argv) > 3 else ''
pre = col + '_' if col else ''
for kind in ('flat', 'model'):
    # same Printful framing for every colour, so the print box is measured on the black mockups
    place(sys.argv[1], f"{ROOT}/mockup/{pre}blank_back_{kind}.png", f"{ROOT}/mockup/mm_back_{kind}.png", f"{ROOT}/mockup/{name}_{pre}back_{kind}.png", f"{ROOT}/mockup/blank_back_{kind}.png")
print('ok', name)
