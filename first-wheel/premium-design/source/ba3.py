"""A believable 'before': dull film, washed-out reflections, dried water spots, faint swirls only where light hits."""
import cv2
import numpy as np
from PIL import Image
a = np.array(Image.open('site7/img/after.webp').convert('RGB')).astype(np.float32) / 255
h, w = a.shape[:2]
k = 1.6
rng = np.random.default_rng(21)
P = lambda p: (np.array(p) * k).astype(np.int32)
hood = [(180, 178), (420, 190), (640, 205), (800, 212), (1000, 270), (1000, 478), (830, 482), (780, 492), (640, 470), (560, 450), (470, 425), (395, 410), (396, 360), (368, 322), (364, 262), (300, 232), (235, 238)]
bump = [(205, 520), (250, 556), (620, 606), (700, 575), (780, 568), (780, 664), (130, 664)]
m = np.zeros((h, w), np.uint8)
cv2.fillPoly(m, [P(hood), P(bump)], 255)
m = cv2.GaussianBlur(m, (0, 0), 4).astype(np.float32) / 255
G = lambda x, s: cv2.GaussianBlur(x, (0, 0), s)


def fbm(hh, ww, base, o=6, f=.55):
    t = np.zeros((hh, ww), np.float32)
    for i in range(o):
        n = base * 2 ** i
        t += cv2.resize(rng.random((max(2, n * hh // ww), n)).astype(np.float32), (ww, hh), interpolation=cv2.INTER_CUBIC) * f ** i
    return (t - t.min()) / (t.max() - t.min())


# the panel seen from above, then laid onto the bonnet so everything shrinks with distance
FW, FH = 3000, 2000
film = fbm(FH, FW, 5) * .65 + fbm(FH, FW, 40, 4) * .35
# wipe marks: the film is thinner in broad, soft, curved passes
wipe = np.zeros((FH, FW), np.float32)
for _ in range(26):
    c = (int(rng.uniform(-300, FW + 300)), int(rng.uniform(-400, FH + 500)))
    r = int(rng.uniform(300, 1100))
    s = int(rng.uniform(0, 360))
    cv2.ellipse(wipe, c, (r, r), 0, s, s + int(rng.uniform(30, 75)), float(rng.uniform(.3, 1)), int(rng.uniform(40, 120)), cv2.LINE_AA)
wipe = G(wipe, 26)
spots = np.zeros((FH, FW), np.float32)
for _ in range(1500):
    x, y, r = int(rng.uniform(0, FW)), int(rng.uniform(0, FH)), min(17, rng.gamma(2.0, 2.7) + 3)
    v = float(rng.uniform(.25, 1))
    ov = (int(r), int(r * rng.uniform(.8, 1.15)))
    cv2.ellipse(spots, (x, y), ov, float(rng.uniform(0, 180)), 0, 360, v * .38, -1, cv2.LINE_AA)
    cv2.ellipse(spots, (x, y), ov, float(rng.uniform(0, 180)), 20, 20 + int(rng.uniform(150, 340)), v * .72, max(1, int(r * .16)), cv2.LINE_AA)
spots = G(spots, 1.6)
dust = G((rng.random((FH, FW)) > .9975).astype(np.float32), 1.0) * 5
swirl = np.zeros((FH, FW), np.float32)
for _ in range(15000):
    c = (int(rng.uniform(0, FW)), int(rng.uniform(0, FH)))
    r = int(rng.uniform(70, 420))
    s = rng.uniform(0, 360)
    cv2.ellipse(swirl, c, (r, r), 0, s, s + rng.uniform(5, 20), float(rng.uniform(.1, .6)), 1, cv2.LINE_AA)
H = cv2.getPerspectiveTransform(np.float32([(0, 0), (FW, 0), (FW, FH), (0, FH)]), np.float32([(150, 168), (1015, 208), (1130, 500), (300, 470)]) * k)
lay = lambda t: cv2.warpPerspective(t, H, (w, h), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REFLECT)
film, wipe, spots, dust, swirl = map(lay, (film, wipe, spots, dust, swirl))
# the camera focuses on the headlight, so the far end of the bonnet is softer
far = np.clip((330 - np.mgrid[0:h, 0:w][0] / k) / 130, 0, 1)[..., None].astype(np.float32)[..., 0]
soft = lambda t, n, f: G(t, n) * (1 - far) + G(t, f) * far
spots, dust, swirl = soft(spots, .7, 2.0), soft(dust, .7, 1.7), soft(swirl, .6, 1.25)
L = a.mean(2)
near = np.clip(G(np.clip(L - .30, 0, 1), 20) * 3.4 + G(np.clip(L - .30, 0, 1), 55) * 2.2, 0, 1)
amb = .05 + .16 * G(L, 60)
# reflections lose their edge: crisp streaks melt into a broad glow
dull = G(a, 9) * .56 + G(a, 30) * .18 + a * .26
g = dull.mean(2, keepdims=True)
dull = g + (dull - g) * .62
tone = np.array([1.0, .965, .915], np.float32)
haze = (amb * (.55 + .95 * film) * (1 - .42 * np.clip(wipe, 0, 1)))[..., None] * tone * 1.25
marks = (spots * (.05 + .15 * near) + dust * (.018 + .05 * near) + swirl * (.006 + .21 * near))[..., None] * tone
b = np.clip(a * (1 - m[..., None]) + (dull * .86 + haze + marks) * m[..., None], 0, 1)
b += rng.normal(0, .004, b.shape).astype(np.float32) * m[..., None]
B = Image.fromarray((np.clip(b, 0, 1) * 255).astype(np.uint8))
B.save('before-new.webp', quality=84, method=5)
A = Image.fromarray((a * 255).astype(np.uint8))
o = Image.new('RGB', (1900, 1290), '#808')
o.paste(B.resize((948, 632), 1), (0, 0))
o.paste(A.resize((948, 632), 1), (952, 0))
c = (620, 230, 1420, 762)
o.paste(B.crop(c).resize((948, 630), 1), (0, 650))
o.paste(A.crop(c).resize((948, 630), 1), (952, 650))
o.save('v.png')
