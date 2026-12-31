"""Start and end pictures for the AI clips, 1920x1080, made from the studio photo."""
import os
import cv2
import numpy as np
from PIL import Image
src = open('wrap.py').read()
exec(src[:src.index("if __name__=='__main__':")])
os.makedirs('aiv', exist_ok=True)
G = lambda x, s: cv2.GaussianBlur(x.astype(np.float32), (0, 0), s)
Y0, X0, CH, CW = 838, -211, 1250, 2222                       # 16:9 window on the 1800 px wide photo
black = rest * (1 - M[..., None]) + recolor('#0B0C0E', 0) * M[..., None]
room = lin * np.array([.95, .93, .92], np.float32)
fall = np.clip(1.08 - .55 * np.abs(x - .5) ** 1.6 * 2.4 - .35 * np.clip((.42 - y) / .12, 0, 1), .25, 1.1)[..., None]
lit = room * fall * .62 * (1 - C[..., None]) + black * 1.10 * C[..., None]
# dust that belongs to this exact photo
d = np.array(Image.open('drv/img/dust.webp').convert('RGBA').resize((1640, 1060), 1)).astype(np.float32) / 255
D = np.zeros((H, W, 4), np.float32)
D[930:1990, 60:1700] = d
da = np.clip(D[..., 3] * .50, 0, .33)[..., None] * C[..., None]
wheel = np.exp(-(((xx - 545) / 170) ** 2 + ((yy - 1745) / 235) ** 2) ** 3) + np.exp(-(((xx - 150) / 85) ** 2 + ((yy - 1560) / 150) ** 2) ** 3)
da = da * (1 - .45 * np.clip(wheel, 0, 1))[..., None]
dc = (D[..., :3][..., ::-1] ** 2.2) * np.array([.62, .50, .43], np.float32)       # sand grey, not orange (BGR)
dirty = lit * (1 - da) + dc * da
# headlights on
hl = np.zeros((H, W), np.float32)
for cx, cy, r in ((790, 1408, 34), (880, 1412, 24), (1588, 1404, 26)):
    hl += np.exp(-(((xx - cx) / r) ** 2 + ((yy - cy) / r) ** 2))
glow = (np.clip(hl, 0, 1) * 1.6 + G(hl, 34) * 2.0 + G(hl, 110) * 3.2)[..., None] * np.array([.80, .93, 1.0], np.float32)
dirt2 = dirty.mean(2, keepdims=True) * np.array([1.06, 1.0, .95], np.float32) * .6 + dirty * .4
dark = dirt2 * .040 + dirty * np.clip(G(hl, 120) * 5, 0, .5)[..., None] + glow * .9


def S(o, n):
    p = -X0
    e = cv2.copyMakeBorder(o[Y0:Y0 + CH].astype(np.float32), 0, 0, p, CW - W - p, cv2.BORDER_REFLECT)
    q = np.arange(CW, dtype=np.float32)
    side = np.clip(np.minimum(q / (p * 1.7), (CW - q) / (p * 1.7)), 0, 1)          # the room falls into shadow at both sides
    side = (.03 + .97 * side * side * (3 - 2 * side))[None, :, None]
    e = e * side
    e = np.where((np.minimum(q, CW - q) < p)[None, :, None], cv2.GaussianBlur(e, (0, 0), 9), e)
    Image.fromarray((np.clip(e, 0, 1) ** (1 / 2.2) * 255).astype(np.uint8)[..., ::-1]).resize((1920, 1080), 1).save(f'aiv/{n}.png')



S(dark, '1-dark-studio')
S(dirty + glow * .35, '2-lights-on-dusty')
S(lit + glow * .35, '3-washed-clean')
for f, n in (('dull', '4-bonnet-dull'), ('gloss', '5-bonnet-glossy')):
    i = Image.open(f'pol/img/{f}.webp').convert('RGB')
    h = round(i.width * 9 / 16)
    i.crop((0, (i.height - h) // 2, i.width, (i.height - h) // 2 + h)).resize((1920, 1080), 1).save(f'aiv/{n}.png')
o = Image.new('RGB', (1900, 1080), '#808')
for k, n in enumerate(sorted(f for f in os.listdir('aiv') if f.endswith('.png'))):
    o.paste(Image.open('aiv/' + n).resize((630, 354), 1), (k % 3 * 635, k // 3 * 360))
o.crop((0, 0, 1900, 720)).save('v.png')
