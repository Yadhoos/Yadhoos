import os
import shutil
src = open('index-v4.html').read()


def between(t, a, b, inc=0):
    i = t.index(a)
    return t[i:t.index(b, i) + inc]


css = between(src, '<style>', '</style>')[7:]


def R(a, b, n=1):
    global css
    assert css.count(a) == n, (css.count(a), a[:60])
    css = css.replace(a, b)


# menu without photos: narrower, words only
R("width:min(640px,100vw);height:430px;", "width:min(470px,100vw);height:390px;")
R(".mp{height:404px}", ".mp{width:min(360px,94vw);height:352px}")
css += """
.ml li a[aria-current]{color:#fff}.ml li a[aria-current]:before{transform:skewX(-14deg)}@media(hover:hover){.ml li a:hover{color:#fff;transform:translateX(12px)}.ml li a:hover:before{transform:skewX(-14deg)}}
.ho{position:relative;min-height:min(74svh,760px);display:flex;align-items:flex-end;overflow:hidden}.ho img{position:absolute;inset:0;height:100%;object-fit:cover;animation:lit 1.7s .1s var(--e) both}@keyframes lit{from{filter:brightness(.04)}40%{filter:brightness(.3)}to{filter:none}}.ho:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#000 4%,rgba(0,0,0,.72) 34%,transparent 66%),linear-gradient(rgba(0,0,0,.8),transparent 26%,transparent 60%,#000)}.ho .c{position:relative;z-index:1;width:min(720px,100%);padding:150px var(--g) 60px}.ho h1{font-size:clamp(38px,4.7vw,82px)}.ho .lead{margin-top:20px;max-width:27em}
.vs{display:grid;grid-template-columns:1fr 1fr;gap:clamp(24px,4vw,64px)}.vs img{aspect-ratio:1.45;object-fit:cover;object-position:50% 60%;-webkit-mask-image:linear-gradient(transparent,#000 14%,#000 82%,transparent);mask-image:linear-gradient(transparent,#000 14%,#000 82%,transparent)}.vs .tx{margin-top:14px}.vs dl{margin:22px 0 14px}.vs dl div{display:grid;grid-template-columns:128px 1fr;gap:18px;padding:12px 0;border-top:1px solid rgba(255,255,255,.24)}.vs dt{color:#bab6b0}.vs dd{font-weight:560}
.stp{display:grid;grid-template-columns:repeat(4,1fr);gap:34px;counter-reset:s;margin-top:50px}.stp li{counter-increment:s;padding-top:26px;border-top:1px solid var(--ln);color:#cfccc7}.stp li:before{content:counter(s);display:block;margin-bottom:22px;font-stretch:125%;font-weight:700;font-size:54px;line-height:1;color:var(--o)}.stp b{display:block;margin-bottom:6px;color:var(--ink);font-stretch:115%;font-weight:680;font-size:21px}
.two2{display:grid;grid-template-columns:1fr 1.15fr;gap:clamp(30px,6vw,100px);align-items:center}.two2 img{aspect-ratio:1.25;object-fit:cover}.two2 .lead{margin:20px 0 26px}.qt1{border-top:1px solid var(--ln)}.qt1 blockquote{max-width:23em}
.cta{position:relative;isolation:isolate;margin:0;padding:clamp(60px,6.4vw,104px) var(--g);display:flex;align-items:center;justify-content:space-between;gap:30px;overflow:hidden;color:#000}.cta:before{content:"";position:absolute;z-index:-1;inset:0 -60px 0 calc(var(--g) - 26px);transform:skewX(-14deg);background:linear-gradient(#ff9440,#ff7a1a 46%,#ee6607)}.cta h2{padding-left:clamp(28px,4vw,70px);font-size:clamp(28px,3.4vw,56px)}.cta .b{color:#fff}.cta .b:before{background:linear-gradient(#2a2a2b,#0c0c0d 50%,#000);box-shadow:inset 0 1px 0 rgba(255,255,255,.3)}
.wf{display:flex;flex-wrap:wrap;gap:12px 14px;padding-left:7px;align-items:center;margin-bottom:46px}.wf button{position:relative;isolation:isolate;min-height:50px;padding:0 24px;font-stretch:106%;font-weight:600}.wf button:before{content:"";position:absolute;z-index:-1;inset:0;transform:skewX(-14deg);border-radius:3px;background:#101011;box-shadow:inset 0 0 0 1px rgba(255,255,255,.32)}.wf [aria-pressed=true]{color:#000}.wf [aria-pressed=true]:before{background:var(--ink);box-shadow:inset 5px 0 0 var(--o)}.wn{margin-left:auto;color:var(--dim)}
.jb{display:grid;grid-template-columns:1.5fr 1fr;gap:clamp(24px,4vw,64px);align-items:end;padding:0 0 70px}.jb[hidden]{display:none}.jb:nth-child(even){grid-template-columns:1fr 1.5fr}.jb:nth-child(even) .im1{order:2}.im1{position:relative;aspect-ratio:1.55;overflow:hidden;clip-path:polygon(0 0,100% 0,calc(100% - 90px) 100%,0 100%)}.jb:nth-child(even) .im1{clip-path:polygon(90px 0,100% 0,100% 100%,0 100%)}.im1 img{height:100%;object-fit:cover}.jb dl{margin-top:20px}.jb dl div{display:grid;grid-template-columns:96px 1fr;padding:12px 0;border-top:1px solid var(--ln)}.jb dt{color:var(--dim)}.em{height:100%;display:grid;place-items:center;text-align:center;color:#bcb8b2;background:repeating-linear-gradient(104deg,#111112 0 26px,#161617 26px 52px)}.em b{display:block;color:var(--ink);font-stretch:115%;font-size:22px}
.vi{display:grid;grid-template-columns:1.25fr 1fr;align-items:stretch}.vi img{height:100%;min-height:440px;object-fit:cover;clip-path:polygon(0 0,100% 0,calc(100% - 100px) 100%,0 100%)}.vi .tx{padding:20px var(--g) 20px clamp(20px,4vw,60px);align-self:center}.vi dl{margin:28px 0}.vi dl div{padding:16px 0;border-top:1px solid var(--ln)}.vi dt{color:var(--dim);font-size:15px}.vi dd{font-stretch:112%;font-weight:640;font-size:21px}.pr.top{padding-top:clamp(120px,12vw,190px)}
@media(max-width:860px){.ho{min-height:0;display:block}.ho img{position:relative;height:auto;aspect-ratio:1.05}.ho:after{background:linear-gradient(rgba(0,0,0,.72),transparent 22%,transparent 30%,#000 62%)}.ho .c{margin-top:-96px;padding:0 var(--g) 20px}.vs{display:block}.vs article{margin-bottom:46px}.vs dl div{grid-template-columns:110px 1fr}.stp{grid-template-columns:1fr;gap:0;margin-top:30px}.stp li{position:relative;padding:20px 0 22px 62px}.stp li:before{position:absolute;left:0;top:18px;font-size:42px}.two2{display:block}.two2 img{width:calc(100% + 2*var(--g));max-width:none;margin:0 calc(var(--g)*-1) 30px}.cta{display:block;padding:50px var(--g)}.cta:before{inset:0 -60px;transform:none}.cta h2{padding:0;margin-bottom:22px}.wn{width:100%;margin:6px 0 0}.wf{margin-bottom:30px}.jb{display:block;padding-bottom:48px}.im1,.jb:nth-child(even) .im1{clip-path:none;margin:0 calc(var(--g)*-1) 18px}.vi{display:block}.vi img{clip-path:none;min-height:0;aspect-ratio:1.2}.vi .tx{padding:34px var(--g)}}
@media(prefers-reduced-motion:reduce){.ho img{animation:none}}
"""
PAGES = [('index.html', 'Home'), ('film.html', 'PPF and wrapping'), ('coating.html', 'Ceramic and tint'), ('work.html', 'Our work'), ('contact.html', 'Contact')]
head = lambda t: f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t}</title><meta name="robots" content="noindex"><meta name="theme-color" content="#000000"><script>document.documentElement.className="js"</script><link rel="icon" href="img/mark.png"><link rel="preload" href="img/archivo.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="style.css"></head><body>'


def top(me):
    nav = ''.join(f'<li><a href="{h}"{" aria-current=page" if h == me else ""}>{t}</a></li>' for h, t in PAGES)
    return f'<header><div class="hl"><button class="mn" aria-label="Menu" aria-expanded="false" aria-controls="menu"><i></i><b><span>Menu</span><span>Close</span></b></button></div><a class="lg" href="index.html" aria-label="First Wheel Car Care, home"><img src="img/mark.png" alt="" width="86" height="36"><span>First Wheel<br>Car Care</span></a><div class="hr"><a class="b" href="contact.html">Get a price</a></div></header><div class="sh"></div><div class="mp" id="menu"><nav class="ml" aria-label="Main"><ul>{nav}</ul></nav></div><main id="top">'


foot = between(src, '<footer>', '</footer>', 9)
dialog = between(src, '<dialog', '</dialog>', 9)
end = lambda: '</main>' + foot + dialog + '<div class="bar off"><a href="contact.html">WhatsApp</a><a href="tel:+971585734341">Call</a></div><script src="app.js"></script></body></html>'
sec = lambda a: between(src, a, '</section>', 10)
hero, look, tint, ba, stu, rev, price = (sec(x) for x in ('<section class="hero">', '<section class="look"', '<section class="tn"', '<section class="p ba"', '<section class="p stu"', '<section class="p rv"', '<section class="p pr"'))
look = look.replace('<div class="stage" ', '<div class="stage" data-start="orange,gloss" ').replace('aria-live="polite"', '')
to = lambda t: t.replace('href="#price"', 'href="contact.html"')
panels = '<section class="p sr" id="services"><h2>Film, coating and cabin</h2><div class="pn">' + ''.join(f'<article class="{"" if i else "a"}"><img src="img/{k}.webp" alt="" loading="lazy" style="object-position:{o}% 50%"><div class="tx"><h3>{t}</h3><div class="mr"><p>{p}</p><a class="go" href="{h}"{x}>{l}</a></div></div></article>' for i, (k, t, p, o, h, x, l) in enumerate([
    ('ppf', 'Paint protection film', 'A clear layer over the paint, so stones hit the film and not your car. Cover just the front, or all of it.', 74, 'film.html', '', 'See film and wraps'),
    ('ceramic', 'Ceramic and graphene', 'Deeper gloss, and dust rinses off with less scrubbing.', 34, 'coating.html', '', 'See coatings'),
    ('inside', 'Inside the car', 'Seat covers, accessories and electrical work.', 62, 'contact.html', ' data-s="Inside the car"', 'Get a price')])) + '</div></section>'
cta = lambda t, l, s='': f'<section class="cta"><h2>{t}</h2><a class="b" href="contact.html"{s}>{l}</a></section>'
ho = lambda im, alt, pos, h, p: f'<section class="ho"><img src="img/{im}.webp" alt="{alt}" style="object-position:{pos}"><div class="c"><h1>{h}</h1><p class="lead">{p}</p></div></section>'
# home keeps its own price builder
home = hero + look + tint + ba + panels + stu + rev + price
row = lambda a: ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in a)
film = ho('ppf', 'Clear film being fitted beside a headlight', '70% 40%', 'Film for your paint, clear or in colour', 'Clear film keeps the paint you have. A wrap gives you a new one.') + \
    '<section class="p" style="padding-bottom:clamp(50px,5vw,90px)"><h2 style="margin-bottom:44px">Which one do you need?</h2><div class="vs"><article><img src="img/w-white-gloss.webp" alt="White Range Rover" loading="lazy"><div class="tx"><h3>Paint protection film</h3><dl>' + row([('What it does', 'Takes the stone chips'), ('Can you see it', 'No, it’s clear'), ('Cover', 'Just the front, or the whole car'), ('Choose it if', 'You love your colour')]) + '</dl><a class="go" href="contact.html" data-s="Paint protection film">Price film</a></div></article><article><img src="img/w-green-matte.webp" alt="Range Rover in matte green" loading="lazy"><div class="tx"><h3>Car wrapping</h3><dl>' + row([('What it does', 'Changes the colour'), ('Can you see it', 'That’s the point'), ('Later', 'Take it off and go back to the original paint'), ('Choose it if', 'You’re tired of your colour')]) + '</dl><a class="go" href="contact.html" data-s="Car wrapping">Price a wrap</a></div></article></div></section>' + \
    to(look).replace('data-start="orange,gloss"', 'data-start="black,matte"').replace('Try it on before we fit it', 'Find your colour').replace('Pick a colour and a finish. This car was photographed in our studio.', 'Six colours, gloss or matte, on a car in our studio.') + \
    '<section class="p qt1"><blockquote>“Excellent ppf work. Neat and clean fitting, professional team, good price. Highly recommended.”</blockquote><cite>Sreenandana S.</cite></section>' + cta('Tell us what you drive', 'Get a price')
coating = ho('ceramic', 'Water on a glossy bonnet', '50% 40%', 'Deeper gloss outside, cooler inside', 'Coatings for the paint and tint for the windows. Polishing first, if the paint needs it.') + \
    '<section class="p two2"><img src="img/after.webp" alt="Dark bonnet with sharp reflections" loading="lazy" style="object-position:70% 40%"><div><h2>Ceramic and graphene</h2><p class="lead">A coating on top of your paint. You get deeper gloss, and dust rinses off with less scrubbing.</p><a class="go" href="contact.html" data-s="Ceramic or graphene">Price a coating</a></div></section>' + to(tint) + to(ba) + cta('Not sure what your car needs?', 'Send us a message')


def job(k, tags, title, rows, img=None, alt=''):
    im = f'<img src="img/{img}.webp" alt="{alt}" loading="lazy">' if img else '<div class="em"><p><b>Your photo here</b>A finished car from the studio</p></div>'
    return f'<article class="jb" data-k="{tags}"><div class="im1">{im}</div><div><h3>{title}</h3><dl>{row(rows)}</dl></div></article>'


T = 'To be added'
work = '<section class="p" style="padding-top:clamp(120px,12vw,190px);padding-bottom:20px"><h1 style="margin-bottom:22px">Cars we’ve worked on</h1><p class="lead" style="margin-bottom:44px">Each car, what we did to it, and how long it took.</p><div class="wf" role="group" aria-label="Show">' + ''.join(f'<button data-k="{k}" aria-pressed="{"false" if k else "true"}">{t}</button>' for k, t in (('', 'All'), ('wrap', 'Wraps'), ('ppf', 'Film'), ('coat', 'Coatings'), ('tint', 'Tint'))) + '<span class="wn" role="status">5 cars</span></div>' + \
    job(1, 'x', 'Lamborghini Huracán', [('Work', T), ('Colour', T), ('Time', T)], 'studio1', 'Lamborghini in the First Wheel studio') + job(2, 'x', 'Range Rover Sport', [('Work', T), ('Colour', T), ('Time', T)], 'studio2', 'White Range Rover in the First Wheel studio') + \
    job(3, 'ppf', 'Car name', [('Work', 'Paint protection film'), ('Cover', T), ('Time', T)]) + job(4, 'coat', 'Car name', [('Work', 'Ceramic or graphene'), ('Before', T), ('Time', T)]) + job(5, 'wrap tint', 'Car name', [('Work', 'Wrap and window tint'), ('Colour', T), ('Time', T)]) + '</section>' + cta('Yours could be next', 'Get a price')
contact = price.replace('class="p pr"', 'class="p pr top"').replace('<h2>Build your message, get a price</h2>', '<h1 style="font-size:clamp(38px,4.7vw,82px)">Build your message, get a price</h1>') + \
    '<section class="p" style="padding-left:0;padding-right:0"><div class="vi"><img src="img/studio3.webp" alt="First Wheel sign on the studio wall" loading="lazy"><div class="tx"><h2>Come and see us</h2><dl>' + row([('Address', 'Street 44, Sharjah, UAE'), ('Hours', '9 AM to 2 PM and 4 PM to 10 PM'), ('Instagram', '<a href="https://www.instagram.com/firstwheelcarcare/">@firstwheelcarcare</a>')]) + '</dl><a class="b" href="https://maps.app.goo.gl/Ptutc4Br1jrmBTxX6">Get directions</a></div></div></section>'
os.makedirs('site5', exist_ok=True)
shutil.copytree('site/img', 'site5/img', dirs_exist_ok=True)
for f in ('before.webp',):
    pass
open('site5/style.css', 'w').write(css)
shutil.copy('app.js', 'site5/app.js')
for (f, _), t, b in zip(PAGES, ('First Wheel Car Care', 'PPF and wrapping | First Wheel Car Care', 'Ceramic and tint | First Wheel Car Care', 'Our work | First Wheel Car Care', 'Contact | First Wheel Car Care'), (home, film, coating, work, contact)):
    open('site5/' + f, 'w').write(head(t) + top(f) + b + end())
print('built')
