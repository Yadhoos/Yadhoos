from PIL import Image, ImageDraw, ImageFont
D = [('1-night', 'Night Studio', 'Dark and dramatic. The studio lights switch on and the car appears.', 'Best for showing off supercars and wraps.'),
     ('2-gallery', 'White Gallery', 'Bright, calm and spacious, like cars in an art gallery.', 'Best for an elegant, expensive feel.'),
     ('3-configurator', 'The Configurator', 'The car stays on screen while you build your order and see it change.', 'Best for getting price requests.'),
     ('4-poster', 'Race Poster', 'Loud orange with giant type, like a motorsport poster.', 'Best for Instagram and younger customers.'),
     ('5-marble', 'Marble Lounge', 'Deep green and gold, taken from the studio’s own marble wall.', 'Best for a luxury, personal-service feel.')]
for n in '12345':
    Image.open(f'g1440-{n}-top.png').convert('RGB').resize((1100, 688), 1).save(f'five/img/pick-{n}.webp', quality=82)
    Image.open(f'g390-{n}-top.png').convert('RGB').resize((280, 606), 1).save(f'five/img/pick-{n}m.webp', quality=82)
css = """@font-face{font-family:Archivo;src:url(img/archivo.woff2) format('woff2');font-weight:100 900;font-stretch:62% 125%}*{box-sizing:border-box;margin:0}body{font:400 18px/1.55 Archivo,sans-serif;background:#fff;color:#141414;padding:clamp(28px,5vw,80px)}h1{font-stretch:118%;font-weight:680;font-size:clamp(34px,4.6vw,72px);line-height:1.02;letter-spacing:-.03em;max-width:12em;margin-bottom:clamp(40px,5vw,80px)}a{display:grid;grid-template-columns:1fr 300px;gap:clamp(24px,4vw,64px);align-items:end;padding:0 0 clamp(50px,6vw,96px);color:inherit;text-decoration:none}.p{position:relative;padding-right:13%}.p img{display:block;width:100%;height:auto;box-shadow:0 0 0 1px #00000022}.p img+img{position:absolute;right:0;bottom:-20px;width:18%;border-radius:12px;box-shadow:0 14px 40px #00000059,0 0 0 1px #00000022}h2{font-stretch:116%;font-weight:680;font-size:clamp(25px,2.3vw,36px);letter-spacing:-.025em;line-height:1.1;margin-bottom:12px}p{color:#4b4b4b;margin-bottom:10px}b{display:inline-block;margin-top:8px;font-weight:650;border-bottom:3px solid #ff7a1a;padding-bottom:2px}a:focus-visible{outline:3px solid #ff7a1a;outline-offset:8px}@media(max-width:860px){a{grid-template-columns:1fr;gap:36px}}"""
rows = ''.join(f'<a href="{f}.html"><div class="p"><img src="img/pick-{f[0]}.webp" alt="{t} on a computer" width="1100" height="688"><img src="img/pick-{f[0]}m.webp" alt="{t} on a phone" width="280" height="606"></div><div><h2>{t}</h2><p>{p}</p><p>{q}</p><b>Open this one</b></div></a>' for f, t, p, q in D)
open('five/index.html', 'w').write(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>First Wheel: five styles</title><meta name="robots" content="noindex"><link rel="icon" href="img/mark.png"><style>{css}</style></head><body><h1>Five ways First Wheel could look</h1>{rows}</body></html>')
W = 900
o = Image.new('RGB', (2 * W + 90, 3 * 640 + 90), '#ffffff')
d = ImageDraw.Draw(o)
f = ImageFont.load_default(30)
for k, (n, t, _, _) in enumerate(D):
    x, y = 30 + k % 2 * (W + 30), 30 + k // 2 * 650
    d.text((x, y), f'{k + 1}  {t}', fill='#111', font=f)
    a = Image.open(f'g1440-{n[0]}-top.png').convert('RGB').resize((W, 562), 1)
    o.paste(a, (x, y + 46))
    d.rectangle((x, y + 46, x + W, y + 608), outline='#bbb')
o.save('five-styles.png')
o.save('v.png')
