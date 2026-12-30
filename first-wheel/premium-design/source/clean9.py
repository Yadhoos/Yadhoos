"""Take the chequered ceiling reflection off the Range Rover. Writes shop-clean.png (same size as the source photo)."""
import cv2
import numpy as np
full = cv2.imread('../gm/shop.jpg')
Y0, Y1 = 900, 1760
im = full[Y0:Y1].copy()
H, W = im.shape[:2]
f = im.astype(np.float32) / 255


def G(x, s):
    """gaussian; big ones run at reduced size"""
    if s < 14:
        return cv2.GaussianBlur(x, (0, 0), s)
    q = int(s // 6)
    y = cv2.resize(x, (W // q, H // q), interpolation=cv2.INTER_AREA)
    return cv2.resize(cv2.GaussianBlur(y, (0, 0), s / q), (W, H), interpolation=cv2.INTER_CUBIC)


O = lambda p: (np.array(p) * [1740 / 1800, 1] + [60, 0]).astype(np.int32)   # points read off the 1:1 crop that starts at (60, 900)


def poly(*ps):
    m = np.zeros((H, W), np.uint8)
    for p in ps:
        cv2.fillPoly(m, [O(p)], 255)
    return m > 0


def fill(x, m, ok):
    """fill m smoothly, using only pixels marked ok"""
    k = (ok & ~m).astype(np.float32)
    out, done = np.zeros_like(x), np.zeros((H, W), np.float32)
    for s in (5, 10, 20, 40, 80, 160):
        w = G(k, s)
        v = G(x * k[..., None], s) / (np.maximum(w, 1e-4)[..., None])
        t = np.clip((w - .06) / .30, 0, 1) * (1 - done)
        out += v * t[..., None]
        done += t
    mean = x[k > 0].mean(0)
    out = out + mean * np.clip(1 - done, 0, 1)[..., None]
    e = np.clip(G(cv2.dilate(m.astype(np.uint8), EL(5)).astype(np.float32), 1.5), 0, 1)[..., None] * ok[..., None]
    return x * (1 - e) + out * e


rng = np.random.default_rng(3)
EL = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
gray = lambda x: x @ np.array([.114, .587, .299], np.float32)
EL = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
# 1. paint: anything clearly brighter than the panel around it
paint = poly([(60, 470), (85, 300), (110, 280), (400, 325), (520, 312), (640, 296), (800, 300), (1150, 300), (1240, 318), (1330, 334), (1500, 372), (1560, 410), (1572, 446), (1500, 456), (1000, 462), (900, 462), (700, 440), (556, 432), (600, 490), (640, 545), (700, 556), (960, 566), (1010, 590), (1480, 580), (1510, 552), (1608, 530), (1636, 600), (1636, 640), (1100, 612), (1100, 700), (900, 690), (670, 680), (560, 700), (500, 590), (420, 560), (380, 610), (360, 700), (130, 610), (100, 480)], [(172, 130), (200, 100), (300, 64), (430, 50), (700, 52), (960, 72), (1022, 96), (640, 72), (420, 74), (250, 100)])
g = gray(f)
dark = cv2.dilate((g < .50).astype(np.uint8), EL(5)) > 0
ok = paint & ~dark
k = ok.copy()


def around(k):
    w = k.astype(np.float32)
    b, d = np.zeros_like(g), np.zeros_like(g)
    for s in (26, 60, 140):
        q = G(w, s)
        t = np.clip((q - .05) / .2, 0, 1) * (1 - d)
        b += t * G(g * w, s) / np.maximum(q, 1e-3)
        d += t
    return (b + .74 * np.clip(1 - d, 0, 1))


base = around(ok & (g < .84))
base = around(ok & (g < base + .035))
patch = ok & (g > base + .042)
patch = cv2.morphologyEx(patch.astype(np.uint8), cv2.MORPH_OPEN, EL(3))
patch = (cv2.dilate(patch, EL(9)) > 0) & ok
x = fill(f, patch, ok)
# 2. windscreen: keep the dark cabin, lose the tiles and the thin ceiling grid
glass = poly([(408, 78), (520, 72), (760, 72), (1010, 92), (1066, 140), (1130, 215), (1212, 316), (1110, 304), (900, 296), (640, 294), (470, 306), (424, 318), (404, 200)])
gx = gray(x)
tile = glass & (gx > .30)
thin = glass & (cv2.morphologyEx(gx, cv2.MORPH_TOPHAT, EL(15)) > .022)
bad = (cv2.dilate((tile | thin).astype(np.uint8), EL(13)) > 0) & glass
low = cv2.morphologyEx(x, cv2.MORPH_ERODE, EL(9))
seed = np.where((glass & ~bad)[..., None], x, 0)
k = (glass & ~bad).astype(np.float32)
cab = G(seed, 30) / (G(k, 30)[..., None] + 1e-4)
cab2 = G(seed, 80) / (G(k, 80)[..., None] + 1e-4)
c = np.clip(G(k, 30) / .06, 0, 1)[..., None]
cab = np.minimum(cab * c + cab2 * (1 - c), .20)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
top = np.clip((315 - yy) / 260, 0, 1)[..., None]
cab = cab * (.62 + .5 * top)
e = (G(bad.astype(np.float32), 2.2) * G(glass.astype(np.float32), 1.3))[..., None]
x = x * (1 - e) + cab * e
# 3. headlights, mirrors and the black strip by the grille
strip = poly([(556, 434), (640, 446), (700, 450), (866, 464), (866, 492), (800, 500), (740, 512), (690, 500), (640, 474), (590, 466)], [(690, 520), (740, 524), (790, 530), (846, 520), (880, 536), (884, 558), (760, 556), (690, 548)], [(1455, 458), (1486, 456), (1488, 512), (1455, 512)], [(208, 210), (352, 204), (352, 258), (208, 258)], [(1166, 224), (1250, 230), (1250, 300), (1196, 292)])
gx = gray(x)
t = strip & (gx > .50)
t = cv2.morphologyEx(t.astype(np.uint8), cv2.MORPH_OPEN, EL(3))
far = poly([(1166, 224), (1250, 230), (1250, 300), (1196, 292)])
wall = cv2.morphologyEx((far & (gx > .42)).astype(np.uint8), cv2.MORPH_OPEN, EL(15))      # the beige wall behind the mirror
t[cv2.dilate(wall, EL(13)) > 0] = 0
t = (cv2.dilate(t, EL(7)) > 0) & strip
floor = G(cv2.erode(x, EL(41)), 7) + .02
e = np.clip(G(t.astype(np.float32), 1.6) * 1.15, 0, 1)[..., None]
x = x * (1 - e) + np.minimum(x, floor) * e
x += rng.normal(0, .0045, x.shape).astype(np.float32) * (patch | bad | t)[..., None]
o = (np.clip(x, 0, 1) * 255).astype(np.uint8)
full[Y0:Y1] = o
cv2.imwrite('shop-clean.png', full)
o = full
v = np.vstack([cv2.resize(o[930:1680, 60:1760], (1700, 750)), cv2.resize(o[1230:1560, 500:1700], (1700, 468))])
cv2.imwrite('v.png', v)
