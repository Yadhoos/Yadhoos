"""Art for 'Polish it yourself': glossy bonnet, the same bonnet neglected, and the pad (still and spinning)."""
import cv2
import numpy as np
from PIL import Image, ImageFilter
rng = np.random.default_rng(12)
G = lambda x, s: cv2.GaussianBlur(x, (0, 0), s)
im = cv2.cvtColor(cv2.imread('rvimg/3.png'), cv2.COLOR_BGR2RGB)[985:1600, 500:1500]
W, H = 1800, 1107
a = cv2.resize(im, (W, H), interpolation=cv2.INTER_LANCZOS4)
a = cv2.bilateralFilter(a, 7, 18, 5).astype(np.float32) / 255
a = np.clip(a + (a - G(a, 1.6)) * .55, 0, 1)
a = np.clip((a - .012) * 1.05, 0, 1)


def fbm(h, w, b, o=6, f=.55):
    t = np.zeros((h, w), np.float32)
    for i in range(o):
        n = b * 2 ** i
        t += cv2.resize(rng.random((max(2, n * h // w), n)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC) * f ** i
    return (t - t.min()) / (t.max() - t.min())


# the panel leans away from us, so marks get flatter towards the top
FW, FH = 2600, 1900
Q = cv2.getPerspectiveTransform(np.float32([(0, 0), (FW, 0), (FW, FH), (0, FH)]), np.float32([(-120, -90), (W + 60, -160), (W + 380, H + 160), (-420, H + 220)]))
lay = lambda t: cv2.warpPerspective(t, Q, (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REFLECT)
film = lay(fbm(FH, FW, 5) * .6 + fbm(FH, FW, 44, 4) * .4)
sw = np.zeros((FH, FW), np.float32)
for _ in range(26000):
    c = (int(rng.uniform(0, FW)), int(rng.uniform(0, FH)))
    r = int(rng.uniform(240, 900))
    s = rng.uniform(0, 360)
    cv2.ellipse(sw, c, (r, r), 0, s, s + rng.uniform(4, 14), float(rng.uniform(.10, .55)), 1, cv2.LINE_AA)
sw = G(lay(sw), 1.15)
sw = np.clip(sw - G(sw, 14) * .8, 0, 1)
sp = np.zeros((FH, FW), np.float32)
for _ in range(620):
    x, y, r = int(rng.uniform(0, FW)), int(rng.uniform(0, FH)), min(13, rng.gamma(2., 2.4) + 3)
    v, s = float(rng.uniform(.2, .9)), int(rng.uniform(0, 360))
    cv2.ellipse(sp, (x, y), (int(r), int(r)), 0, 0, 360, v * .4, -1, cv2.LINE_AA)
    cv2.ellipse(sp, (x, y), (int(r), int(r)), 0, s, s + int(rng.uniform(140, 320)), v * .7, 1, cv2.LINE_AA)
sp = G(lay(sp), .9)
du = G(lay((rng.random((FH, FW)) > .9982).astype(np.float32)), .8) * 5
L = a.mean(2)
hi = np.clip(L - .16, 0, 1)
near = np.clip(G(hi, 12) * 2.1 + G(hi, 40) * 2.3 + G(hi, 90) * 1.2, 0, 1)
tone = np.array([1., .975, .94], np.float32)
dull = G(a, 10) * .55 + G(a, 32) * .30 + a * .13
g = dull.mean(2, keepdims=True)
dull = g + (dull - g) * .6
b = dull * .80 + ((.060 + .16 * G(L, 70)) * (.45 + 1.15 * film))[..., None] * tone * 1.15
b += (sw * .17 * near ** 1.6 + sp * (.045 + .12 * near) + du * (.025 + .07 * near))[..., None] * tone
b += rng.normal(0, .004, b.shape).astype(np.float32)
sv = lambda x, n, q: Image.fromarray((np.clip(x, 0, 1) * 255).astype(np.uint8)).save(n, quality=q, method=5)
sv(a, 'pol/img/gloss.webp', 84)
sv(b, 'pol/img/dull.webp', 80)
# the pad, seen from above
N = 640
yy, xx = np.mgrid[0:N, 0:N].astype(np.float32)
u, v = (xx - N / 2 + .5) / (N / 2), (yy - N / 2 + .5) / (N / 2)
r, th = np.sqrt(u * u + v * v), np.arctan2(v, u)
cell = np.zeros((N, N), np.float32)
for j in range(-14, 15):                       # soft hexagon dimples, like a real foam pad
    for i in range(-14, 15):
        cx, cy = (i + (j % 2) * .5) * 52, j * 45
        cell = np.maximum(cell, np.exp(-(((xx - N / 2 - cx) / 15) ** 2 + ((yy - N / 2 - cy) / 15) ** 2)))
foam = fbm(N, N, 60, 3) * .5 + rng.random((N, N)).astype(np.float32) * .5
foam = G(foam, .8)


def pad(tex_a, tex_b):
    base = np.array([1.0, .47, .09], np.float32)
    lit = .80 + .20 * np.clip(-(u * .55 + v * .8), -1, 1)
    rim = np.clip((r - .86) / .12, 0, 1)
    s = lit * (1 - .42 * rim ** 1.5) * (.92 + .28 * tex_b) * (1 - .30 * tex_a)
    c = base * s[..., None]
    ring = np.exp(-((r - .905) / .012) ** 2)[..., None]
    c = c * (1 - .25 * ring)
    hub = np.clip((.40 - r) / .012, 0, 1)[..., None]
    k = (.075 + .05 * np.clip(-(u + v), -1, 1) + .10 * np.exp(-((r - .375) / .012) ** 2) + .05 * np.exp(-((r - .30) / .006) ** 2))[..., None] * np.ones(3, np.float32)
    c = c * (1 - hub * 1.0) + k * hub
    sh = np.clip((.47 - r) / .07, 0, 1)[..., None] * (1 - hub)
    c = c * (1 - .45 * sh)
    al = np.clip((.985 - r) / .010, 0, 1)
    return Image.fromarray(np.dstack([np.clip(c, 0, 1) * 255, al * 255]).astype(np.uint8))


pol = lambda t: cv2.remap(t, (N / 2 + np.cos(P[1]) * P[0] * N / 2).astype(np.float32), (N / 2 + np.sin(P[1]) * P[0] * N / 2).astype(np.float32), cv2.INTER_LINEAR)
P = np.meshgrid(np.linspace(-np.pi, np.pi, 1024, endpoint=False), np.linspace(0, 1, 320))[::-1]
back = lambda q: cv2.remap(q, ((th + np.pi) / (2 * np.pi) * 1023).astype(np.float32), (np.clip(r, 0, 1) * 319).astype(np.float32), cv2.INTER_LINEAR)
spin = lambda t: back(np.repeat(pol(t).mean(1, keepdims=True), 1024, 1).astype(np.float32) * .93 + cv2.blur(np.tile(pol(t), (1, 3)), (181, 1))[:, 1024:2048] * .07)
pad(cell, foam).resize((420, 420), 1).save('pol/img/pad.webp', quality=88, method=5)
pad(spin(cell), spin(foam) * .8 + foam * .06).resize((420, 420), 1).save('pol/img/pad-spin.webp', quality=88, method=5)
o = Image.new('RGB', (1900, 1180), '#808')
A, B = Image.open('pol/img/gloss.webp'), Image.open('pol/img/dull.webp')
o.paste(B.resize((945, 581), 1), (0, 0))
o.paste(A.resize((945, 581), 1), (950, 0))
c = (520, 180, 1320, 672)
o.paste(B.crop(c).resize((945, 581), 1), (0, 590))
o.paste(A.crop(c).resize((945, 581), 1), (950, 590))
for i, f in enumerate(('pad', 'pad-spin')):
    p = Image.open(f'pol/img/{f}.webp').resize((230, 230), 1)
    o.paste(p, (1200 + i * 260, 330), p)
o.save('v.png')
