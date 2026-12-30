import cv2
import numpy as np
from PIL import Image
import os
os.makedirs('five/img', exist_ok=True)
src = open('wrap.py').read()
exec(src[:src.index("if __name__=='__main__':")])
# brighter, neutral paint for light backgrounds; the car's own matte as transparency
y0, y1, x0, x1 = 930, 1990, 60, 1700
lit = np.clip(lin * np.array([1.0, 1.0, 1.0], np.float32) * 1.12, 0, 1)
A = (np.clip(C, 0, 1) ** 1.15)
for n, c, m in (('white', None, 0), ('black', '#0B0C0E', 0), ('grey', '#6A6E73', 0), ('orange', '#F05A05', 0), ('blue', '#1C4C96', 0), ('green', '#0B4A34', 0), ('matte', '#17181A', 1)):
    o = lit if c is None else lit * (1 - M[..., None]) + recolor(c, m) * 1.12 * M[..., None]
    r = (np.clip(o, 0, 1) ** (1 / 2.2) * 255).astype(np.uint8)[y0:y1, x0:x1, ::-1]
    a = (A[y0:y1, x0:x1] * 255).astype(np.uint8)
    im = Image.fromarray(np.dstack([r, a])).resize((1400, int(1060 * 1400 / 1640)), 1)
    im.save(f'five/img/rr-{n}.webp', quality=82, method=5)
# the Lamborghini
h = cv2.imread('../gm/owner.jpg')
HH, WW = h.shape[:2]
k = 1800 / 525
pts = [(38, 372), (45, 350), (80, 335), (118, 330), (165, 318), (210, 334), (290, 338), (375, 345), (420, 382), (455, 410), (482, 440), (500, 470), (505, 530), (470, 548), (330, 555), (240, 558), (195, 540), (180, 545), (155, 548), (140, 520), (75, 470), (60, 478), (42, 465), (33, 430)]
m = np.zeros((HH, WW), np.uint8)
cv2.fillPoly(m, [(np.array(pts) * k).astype(np.int32)], 255)
el = lambda q: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (q * 2 + 1,) * 2)
g = np.full((HH, WW), cv2.GC_BGD, np.uint8)
g[cv2.dilate(m, el(26)) > 0] = cv2.GC_PR_BGD
g[m > 0] = cv2.GC_PR_FGD
g[cv2.erode(m, el(34)) > 0] = cv2.GC_FGD
a0, a1 = 1000, 1980
s = h[a0:a1]
gg = g[a0:a1].copy()
cv2.grabCut(s, gg, None, np.zeros((1, 65)), np.zeros((1, 65)), 5, cv2.GC_INIT_WITH_MASK)
a = np.where((gg == 1) | (gg == 3), 255, 0).astype(np.uint8)
a = cv2.morphologyEx(a, cv2.MORPH_OPEN, el(4))
n, lab, st, _ = cv2.connectedComponentsWithStats(a)
a = np.where(lab == 1 + st[1:, 4].argmax(), 255, 0).astype(np.uint8)
a = cv2.GaussianBlur(a, (0, 0), 1.4)
Image.fromarray(np.dstack([s[..., ::-1], a])).resize((1400, int(980 * 1400 / 1800)), 1).save('five/img/lambo.webp', quality=84, method=5)
o = Image.new('RGB', (1500, 900), '#e4e3e0')
o.paste('#ff7a1a', (750, 0, 1500, 450))
for i, f in enumerate(('rr-white', 'rr-black', 'rr-orange', 'lambo')):
    x = Image.open(f'five/img/{f}.webp').resize((730, 440))
    o.paste(x, (i % 2 * 750 + 10, i // 2 * 450 + 5), x)
o.save('v.png')
