"""Six sample reels, 540x960, made from photos we already use. Run: python3 clips.py [name]"""
import subprocess
import sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
W, H, FPS, N = 540, 960, 24, 144
rd = lambda f: np.array(Image.open(f).convert('RGB')).astype(np.float32)
ez = lambda t: t * t * (3 - 2 * t)
st = lambda t, a, b: ez(float(np.clip((t - a) / (b - a), 0, 1)))


def cam(im, cx, cy, h):
    """window of height h centred on cx, cy (all in fractions of the picture height or width)"""
    ih, iw = im.shape[:2]
    s = H / (h * ih)
    w = W / s
    x = np.clip(cx * iw - w / 2, 0, iw - w)
    y = np.clip(cy * ih - h * ih / 2, 0, ih - h * ih)
    return cv2.warpAffine(im, np.float32([[s, 0, -x * s], [0, s, -y * s]]), (W, H), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


def drift(t, k=1.0):
    return (np.sin(t * 5.1) * .004 + np.sin(t * 9.7) * .0018) * k, (np.cos(t * 4.3) * .003 + np.sin(t * 8.1) * .0015) * k


def wipe(a, b, p):
    x = int(p * (W + 40)) - 20
    o = a.copy()
    if x > 0:
        o[:, :x] = b[:, :x]
    if 0 < p < 1:
        c0, c1 = max(0, x - 1), min(W, x + 2)
        o[:, c0:c1] = 255
    return o


def font(sz, w=700, wd=125):
    f = ImageFont.truetype('archivo.ttf', sz)
    f.set_variation_by_axes([w, wd] if f.get_variation_axes()[0]['name'] in (b'Weight', 'Weight') else [wd, w])
    return f


def lights(t):
    im = L['owner']
    d = drift(t)
    f = cam(im, .52 + d[0], .60 - .04 * ez(t) + d[1], .86 - .2 * ez(t))
    b = .06 + .94 * st(t, .1, .34)
    if .08 < t < .24:
        b *= 1 if int(t * 90) % 5 else .35
    return f * b


def wrap(t):
    d = drift(t)
    c = lambda n: cam(L[n], .30 + .46 * ez(t) + d[0], .53 + d[1], .80)
    f = c('white')
    for n, a in (('orange', .12), ('blue', .40), ('green', .66)):
        p = st(t, a, a + .16)
        if p > 0:
            f = wipe(f, c(n), p) if p < 1 else c(n)
    return f


def ppf(t):
    d = drift(t, 1.6)
    return cam(L['ppf'], .56 + .10 * ez(t) + d[0], .46 + d[1], .96 - .30 * ez(t))


def polish(t):
    d = drift(t)
    c = lambda n: cam(L[n], .40 + .08 * ez(t) + d[0], .50 + d[1], .98 - .16 * ez(t))
    return wipe(c('before'), c('after'), st(t, .22, .68))


def tint(t):
    d = drift(t)
    c = lambda n: cam(L[n], .34 + .26 * ez(t) + d[0], .47 + d[1], .92 - .1 * ez(t))
    k = st(t, .25, .7)
    return c('clear') * (1 - k) + c('dark') * k


LINES = ['“The quality', 'of work was', 'outstanding,', 'and they paid', 'great attention', 'to every', 'detail.”']


def review(t):
    d = drift(t)
    f = cam(L['sign'], .5 + d[0], .5 + d[1], .92 - .12 * t)
    f = cv2.GaussianBlur(f, (0, 0), 3 + 9 * st(t, .02, .14)) * (1 - .74 * st(t, .02, .16))
    im = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8)).convert('RGBA')
    o = Image.new('RGBA', im.size, (0, 0, 0, 0))
    g = ImageDraw.Draw(o)
    for i in range(5):
        a = st(t, .05 + i * .025, .10 + i * .025)
        if a:
            cx, cy, r = 62 + i * 45, 262, 19 * (.6 + .4 * a)
            p = [(cx + (r if k % 2 == 0 else r * .45) * np.sin(k * np.pi / 5), cy - (r if k % 2 == 0 else r * .45) * np.cos(k * np.pi / 5)) for k in range(10)]
            g.polygon(p, fill=(255, 122, 26, int(255 * a)))
    for i, s in enumerate(LINES):
        a = st(t, .17 + i * .075, .25 + i * .075)
        if a:
            g.text((42, 316 + i * 57 + 16 * (1 - a)), s, font=F1, fill=(246, 243, 238, int(255 * a)))
    a = st(t, .76, .84)
    g.text((42, 744), 'Abdulhakeem A., on Google', font=F2, fill=(255, 163, 92, int(255 * a)))
    return np.array(Image.alpha_composite(im, o).convert('RGB')).astype(np.float32)


I = 'site6/img/'
S = {'lights': {'owner': '../gm/owner.jpg'}, 'wrap': {k: f'{I}w-{k}-gloss.webp' for k in ('white', 'orange', 'blue', 'green')}, 'ppf': {'ppf': 'rvimg/5.png'}, 'polish': {'before': I + 'before.webp', 'after': I + 'after.webp'}, 'tint': {'clear': I + 'tint-clear.webp', 'dark': I + 'tint-dark.webp'}, 'review': {'sign': I + 'studio3.webp'}}
n = sys.argv[1]
L = {k: rd(f) for k, f in S[n].items()}
if n == 'review':
    F1, F2 = font(47), font(23, 600, 105)
q = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'slow', '-crf', '27', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-an', f'site7/reels/{n}.mp4'], stdin=subprocess.PIPE)
for i in range(N):
    f = np.clip(globals()[n](i / (N - 1)), 0, 255).astype(np.uint8)
    q.stdin.write(f.tobytes())
    if i == {'lights': 110, 'wrap': 50, 'review': 134, 'ppf': 60, 'polish': 72, 'tint': 118}[n]:
        Image.fromarray(f).save(f'site7/reels/{n}.webp', quality=78, method=5)
q.stdin.close()
q.wait()
