import shutil
import cv2
import numpy as np
from PIL import Image
D = 'drv/img/'
im = np.array(Image.open('five/img/rr-white.webp').convert('RGBA')).astype(np.float32)
H, W = im.shape[:2]
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
# take the last bits of orange wall off the car's left edge
r, g, b = im[..., 0], im[..., 1], im[..., 2]
o = ((r - b) > 38) & (xx < 130)
im[..., 3][cv2.dilate(o.astype(np.uint8), np.ones((5, 5))) > 0] = 0
im[..., 3] = cv2.GaussianBlur(im[..., 3], (0, 0), .8)
A = im[..., 3] / 255
Image.fromarray(im.astype(np.uint8)).save(D + 'car.webp', quality=86, method=5)
# spinning wheels: average round the hub, inside each rim's ellipse
sp = np.zeros((H, W, 4), np.float32)
for cx, cy, rx, ry, th in ((406, 684, 86, 147, -13), (73, 530, 29, 103, -4)):
    c, s = np.cos(np.radians(th)), np.sin(np.radians(th))
    N, Rn = 720, 160
    an = np.linspace(0, 2 * np.pi, N, endpoint=False, dtype=np.float32)
    ra = np.linspace(0, 1, Rn, dtype=np.float32)
    aa, rr = np.meshgrid(an, ra)
    u, v = rr * np.cos(aa) * rx, rr * np.sin(aa) * ry
    pol = cv2.remap(im[..., :3], (cx + u * c - v * s).astype(np.float32), (cy + u * s + v * c).astype(np.float32), cv2.INTER_LINEAR)
    k = 170
    pad = np.concatenate([pol[:, -k:], pol, pol[:, :k]], 1)
    bl = cv2.blur(cv2.blur(pad, (k, 1)), (k // 2 * 2 + 1, 1))[:, k:-k]
    dx, dy = xx - cx, yy - cy
    U, V = (dx * c + dy * s) / rx, (-dx * s + dy * c) / ry
    q = np.sqrt(U * U + V * V)
    ang = np.mod(np.arctan2(V, U), 2 * np.pi)
    out = cv2.remap(bl, (ang / (2 * np.pi) * N).astype(np.float32), (np.clip(q, 0, 1) * (Rn - 1)).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    m = np.clip((1 - q) / .05, 0, 1)
    sp[..., :3] = np.where(m[..., None] > 0, out * 1.12, sp[..., :3])
    sp[..., 3] = np.maximum(sp[..., 3], m * 255)
Image.fromarray(np.clip(sp, 0, 255).astype(np.uint8)).save(D + 'spin.webp', quality=80, method=5)
rng = np.random.default_rng(4)


def fbm(h, w, o=6, base=3, ax=1.0):
    t = np.zeros((h, w), np.float32)
    for i in range(o):
        n = base * 2 ** i
        a = rng.random((max(2, int(n * h / w * ax)), n)).astype(np.float32)
        a = np.concatenate([a, a[:, :1]], 1)
        t += cv2.resize(a, (w + w // n, h), interpolation=cv2.INTER_CUBIC)[:, :w] * .55 ** i
    return (t - t.min()) / (t.max() - t.min())


# settled dust: thick low down and on flat tops, thin on glass
n = fbm(H, W, 8, 5)
low = np.clip((yy - 300) / 480, 0, 1) ** 1.2
hood = np.exp(-(((xx - 820) / 420) ** 2 + ((yy - 290) / 75) ** 2))
side = np.clip((330 - xx) / 260, 0, 1) * np.clip((yy - 230) / 200, 0, 1)
gl = cv2.GaussianBlur(cv2.fillPoly(np.zeros((H, W), np.uint8), [np.array([(335, 40), (850, 55), (1000, 240), (760, 228), (350, 245)])], 255), (0, 0), 5) / 255
al = np.clip(.30 + .46 * low + .55 * hood + .38 * side, 0, .93) * (.45 + .85 * n) * (1 - .55 * gl)
sp1 = cv2.GaussianBlur((rng.random((H, W)) > .9965).astype(np.float32), (0, 0), 1.1) * 5
whl = np.exp(-(((xx - 415) / 150) ** 2 + ((yy - 700) / 205) ** 2) ** 3) + np.exp(-(((xx - 80) / 70) ** 2 + ((yy - 540) / 135) ** 2) ** 3)
al = np.minimum(al * (1 - .55 * np.clip(whl, 0, 1)), .62)
al = np.clip(al + sp1 * .22 * low, 0, .95) * A
col = np.stack([176 + 26 * n, 134 + 22 * n, 92 + 18 * n], -1)
Image.fromarray(np.dstack([col, al * 255]).astype(np.uint8)).save(D + 'dust.webp', quality=74, method=5)
# blowing sand, tiles sideways
h, w = 700, 1600
c = fbm(h, w, 7, 3, .8)
v = np.sin(np.linspace(0, np.pi, h))[:, None] ** .8
al = np.clip((c - .26) / .5, 0, 1) ** 1.3 * v
sh = fbm(h, w, 6, 6)
Image.fromarray(np.dstack([190 + 34 * sh, 140 + 30 * sh, 92 + 26 * sh, al * 235]).astype(np.uint8)).save(D + 'cloud.webp', quality=62, method=5)
for s, d in ((19, 'day'), (178, 'dusk')):
    Image.open(f'drv/s{s}.jpg').convert('RGB').save(D + d + '.webp', quality=84, method=5)
for f in ('w-white-gloss.webp', 'w-orange-gloss.webp', 'archivo.woff2', 'mark.png'):
    shutil.copy('site/img/' + f, D + f)
B = Image.new('RGB', (1400, 904), '#8a6a4a')
for f in ('car', 'spin', 'dust'):
    i = Image.open(D + f + '.webp').convert('RGBA')
    B.paste(i, (0, 0), i)
B2 = Image.new('RGB', (1400, 904), '#8a6a4a')
for f in ('car', 'spin'):
    i = Image.open(D + f + '.webp').convert('RGBA')
    B2.paste(i, (0, 0), i)
O = Image.new('RGB', (1900, 1000))
O.paste(B2.resize((945, 610)), (0, 0))
O.paste(B.resize((945, 610)), (950, 0))
i = Image.open(D + 'cloud.webp').resize((850, 372))
O.paste('#444', (0, 620, 1900, 1000))
O.paste(i, (0, 622), i)
O.paste(i, (850, 622), i)
O.save('v.png')
