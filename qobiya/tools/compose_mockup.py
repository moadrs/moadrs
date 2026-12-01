"""Place a 4500x5400 back design onto the blank Printful mockups, using the print
position measured from an existing printed mockup (MACHI MOCHKIL).
usage: python3 compose_mockup.py design/<name>_retro_4500x5400.png <name>"""
import sys
from PIL import Image, ImageChops, ImageFilter
ROOT = __file__.rsplit('/tools/', 1)[0]
REF = f"{ROOT}/design/mm_retro_4500x5400.png"
def box(printed, blank):
    a = Image.open(printed).convert('RGB'); b = Image.open(blank).convert('RGB')
    d = ImageChops.difference(a, b).convert('L').point(lambda v: 255 if v > 40 else 0).filter(ImageFilter.MedianFilter(5))
    return d.getbbox()
def place(design_path, blank, printed_ref, out):
    ref = Image.open(REF); rb = ref.getchannel('A').getbbox()
    tb = box(printed_ref, blank)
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
name = sys.argv[2]
for kind in ('flat', 'model'):
    place(sys.argv[1], f"{ROOT}/mockup/blank_back_{kind}.png", f"{ROOT}/mockup/mm_back_{kind}.png", f"{ROOT}/mockup/{name}_back_{kind}.png")
print('ok', name)
