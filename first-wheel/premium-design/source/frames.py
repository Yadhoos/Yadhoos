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
# dust: a thin sandy film with fine grain, heavier low down and behind the wheels, light on glass and tyres
rng = np.random.default_rng(8)


def noise(n0, o, f=.6):
    t = np.zeros((H, W), np.float32)
    for i in range(o):
        n = n0 * 2 ** i
        t += cv2.resize(rng.random((max(2, n * H // W), n)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC) * f ** i
    return (t - t.min()) / (t.max() - t.min())


cloud, grain = noise(9, 5), noise(220, 3, .8)
spl = np.clip(noise(300, 2, .8) - .60, 0, 1) * 4                                    # dried splashes
u, v = xx - 60, yy - 930
low = np.clip((v - 420) / 520, 0, 1) ** 1.5
top = np.exp(-(((u - 960) / 470) ** 2 + ((v - 340) / 90) ** 2)) + .6 * np.exp(-(((u - 640) / 420) ** 2 + ((v - 40) / 26) ** 2))
flank = np.clip((400 - u) / 300, 0, 1) * np.clip((v - 330) / 260, 0, 1)
paintd = B                                                                         # painted panels only
rubber = np.clip(np.exp(-(((xx - 545) / 215) ** 2 + ((yy - 1750) / 265) ** 2) ** 4) + np.exp(-(((xx - 150) / 100) ** 2 + ((yy - 1560) / 185) ** 2) ** 4) + np.exp(-(((xx - 1575) / 170) ** 2 + ((yy - 1830) / 130) ** 2) ** 4), 0, 1) * (1 - paintd)
amt = (.13 + .20 * low + .20 * top + .15 * flank) * (.55 + .75 * cloud) * (.70 + .60 * grain) + spl * (.05 + .30 * low + .16 * flank)
amt = amt * (.16 + .84 * np.clip(G(lum, 3) / .26, 0, 1) ** .8) * 1.12        # dust only shows where the real car catches light
glassy = np.zeros((H, W), np.uint8)
cv2.fillPoly(glassy, [np.array([(450, 978), (1040, 990), (1225, 1210), (470, 1218)], np.int32), np.array([(190, 1190), (250, 1020), (430, 985), (435, 1200)], np.int32)], 255)
amt = amt * (1 - .45 * G(glassy, 3) / 255)
lamp = np.zeros((H, W), np.uint8)
cv2.fillPoly(lamp, [np.array([(590, 1330), (960, 1370), (985, 1450), (650, 1445)], np.int32), np.array([(1470, 1355), (1610, 1350), (1625, 1440), (1480, 1450)], np.int32), np.array([(1125, 1515), (1440, 1505), (1440, 1605), (1125, 1615)], np.int32)], 255)
amt = np.clip(amt * (1 - .75 * G(lamp, 5) / 255), 0, .62)[..., None] * C[..., None]
soft = np.dstack([G(lit[..., i], 5) for i in range(3)])
worn = lit * (1 - .55 * C[..., None]) + soft * .55 * C[..., None]                   # reflections lose their edge
sand = np.array([.125, .160, .200], np.float32) * (.75 + .5 * cloud[..., None])     # grey beige (BGR, linear)
dirty = worn * (1 - amt) + sand * amt
# headlights on
hl = np.zeros((H, W), np.float32)
for cx, cy, r in ((790, 1408, 34), (880, 1412, 24), (1588, 1404, 26)):
    hl += np.exp(-(((xx - cx) / r) ** 2 + ((yy - cy) / r) ** 2))
glow = (np.clip(hl, 0, 1) * 1.6 + G(hl, 34) * 2.0 + G(hl, 110) * 3.2)[..., None] * np.array([.80, .93, 1.0], np.float32)
dirt2 = dirty.mean(2, keepdims=True) * np.array([1.06, 1.0, .95], np.float32) * .6 + dirty * .4
dark = dirt2 * .040 + dirty * np.clip(G(hl, 120) * 5, 0, .5)[..., None] + glow * .9


def S(o, n):
    p = -X0
    e = cv2.copyMakeBorder(o[Y0:Y0 + CH].astype(np.float32), 0, 0, p, CW - W - p, cv2.BORDER_REPLICATE)
    q = np.arange(CW, dtype=np.float32)
    side = np.clip((np.minimum(q, CW - q) - p * .45) / (p * 1.75), 0, 1)          # the room falls into shadow at both sides
    side = (.015 + .985 * side * side * (3 - 2 * side))[None, :, None]
    e = e * side
    e = np.where((np.minimum(q, CW - q) < p)[None, :, None], cv2.GaussianBlur(e, (0, 0), 14), e)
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
