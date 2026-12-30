import os
import cv2
import numpy as np
from PIL import Image
os.makedirs('var/img', exist_ok=True)


def line(f, out, lo, hi, w=None, tint=(1.0, .62, .32)):
    i = cv2.cvtColor(np.array(Image.open(f).convert('RGB')), cv2.COLOR_RGB2GRAY)
    if w:
        i = cv2.resize(i, (w, int(i.shape[0] * w / i.shape[1])))
    i = cv2.createCLAHE(3.0, (8, 8)).apply(i)
    i = cv2.bilateralFilter(i, 9, 45, 9)
    e = cv2.Canny(i, lo, hi)
    n, lab, st, _ = cv2.connectedComponentsWithStats(e, connectivity=8)
    keep = np.isin(lab, np.where(st[:, 4] > 70)[0][1:])
    e = (keep * 255).astype(np.float32) / 255
    core = np.clip(cv2.GaussianBlur(e, (0, 0), .8) * 1.9, 0, 1)
    glow = cv2.GaussianBlur(e, (0, 0), 5) * 1.5 + cv2.GaussianBlur(e, (0, 0), 16) * .9
    r = np.clip(core[..., None] * np.array([1, .93, .84]) + glow[..., None] * np.array(tint), 0, 1)
    Image.fromarray((r * 255).astype(np.uint8)).save(out, quality=72, method=5)


line('site/img/hero.webp', 'var/img/line-hero.webp', 70, 170)
line('site/img/hero-m.webp', 'var/img/line-hero-m.webp', 70, 170)
line('site/img/w-white-gloss.webp', 'var/img/line-rr.webp', 60, 150)
a = Image.open('var/img/line-hero.webp').resize((960, 540))
b = Image.open('var/img/line-rr.webp').resize((730, 540))
o = Image.new('RGB', (1690, 540))
o.paste(a, (0, 0))
o.paste(b, (960, 0))
o.save('v.png')
