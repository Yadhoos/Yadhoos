from PIL import Image, ImageDraw, ImageFont
D = [('1-slant', 'Slant', 'Your current one. The studio lights switch on, and you click paint samples to change the colour.', 'Slanted buttons and lit edges, taken from the logo.'),
     ('2-dial', 'Dial', 'Scroll to pull back from the car. Turn a metal dial to change its colour.', 'Round gauges and knobs, like a dashboard.'),
     ('3-glass', 'Glass', 'Tap a colour and it spreads across the car. Service cards stack as you scroll.', 'Clear floating panels with soft corners.'),
     ('4-garage', 'Garage Door', 'The shutter rolls up. Pull the roll and wrap the car yourself.', 'Metal shutters, bolts and number plate buttons.'),
     ('5-lightline', 'Light Line', 'The car is drawn in light, then appears. Pick a glowing tube to change its colour.', 'Thin lines of light, like the strips in the studio.')]
A = {'1': ('x1-1440-1', 'x1-1440-2'), '2': ('x2-1440-1', 'x2-1440-2'), '3': ('x3-1440-1', 'x3-1440-2'), '4': ('x4-1440-1', 'x4-1440-m'), '5': ('x5-1440-0', 'x5-1440-m')}
for k, (a, b) in A.items():
    for n, f in (('a', a), ('b', b)):
        Image.open(f + '.png').convert('RGB').resize((960, 600), 1).save(f'var/img/pick-{k}{n}.webp', quality=82)
css = """@font-face{font-family:Archivo;src:url(img/archivo.woff2) format('woff2');font-weight:100 900;font-stretch:62% 125%}*{box-sizing:border-box;margin:0}body{font:400 18px/1.5 Archivo,sans-serif;background:#000;color:#f3f1ee;padding:clamp(28px,5vw,80px) clamp(20px,5vw,80px)}h1{font-stretch:125%;font-weight:700;font-size:clamp(32px,4.4vw,70px);line-height:1.02;letter-spacing:-.03em;max-width:12em;margin-bottom:clamp(36px,5vw,76px);text-wrap:balance}a{display:block;color:inherit;text-decoration:none;padding-bottom:clamp(54px,6vw,100px)}.p{display:grid;grid-template-columns:1fr 1fr;gap:12px}img{display:block;width:100%;height:auto}.t{display:grid;grid-template-columns:1fr 2fr auto;gap:12px 40px;align-items:baseline;margin-top:20px}h2{font-stretch:125%;font-weight:700;font-size:clamp(25px,2.4vw,38px);letter-spacing:-.025em}p{color:#c9c6c1;max-width:38em}b{font-weight:650;border-bottom:2px solid #ff7a1a;padding-bottom:3px}a:focus-visible{outline:2px solid #ff7a1a;outline-offset:8px}@media(max-width:760px){.p{grid-template-columns:1fr}.t{grid-template-columns:1fr}b{justify-self:start}}"""
rows = ''.join(f'<a href="{f}.html"><div class="p"><img src="img/pick-{f[0]}a.webp" alt="{t}, first screen" width="960" height="600"><img src="img/pick-{f[0]}b.webp" alt="{t}, changing the colour" width="960" height="600"></div><div class="t"><h2>{t}</h2><p>{p} {q}</p><b>Open this one</b></div></a>' for f, t, p, q in D)
open('var/index.html', 'w').write(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>First Wheel: five night versions</title><meta name="robots" content="noindex"><link rel="icon" href="img/mark.png"><style>{css}</style></head><body><h1>One dark studio, five ways to use it</h1>{rows}</body></html>')
o = Image.new('RGB', (1690, 5 * 575 + 20), '#000')
d = ImageDraw.Draw(o)
f = ImageFont.load_default(28)
for i, (n, t, _, _) in enumerate(D):
    y = 20 + i * 575
    d.text((20, y), f'{i + 1}  {t}', fill='#fff', font=f)
    for j in (0, 1):
        o.paste(Image.open(A[n[0]][j] + '.png').convert('RGB').resize((815, 509), 1), (20 + j * 835, y + 42))
o.save('night-versions.png')
