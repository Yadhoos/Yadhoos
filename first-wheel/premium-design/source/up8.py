"""site7 -> site8: no 'Save this look', new before photo, tighter gap, new footer on every page, credits on their own page."""
import os
import re
import shutil
shutil.copytree('site7', 'site8', dirs_exist_ok=True)
shutil.copy('before-new.webp', 'site8/img/before.webp')
MAP, IG = 'https://maps.app.goo.gl/Ptutc4Br1jrmBTxX6', 'https://www.instagram.com/firstwheelcarcare/'
T1, T2 = 'tel:+971585734341', 'tel:+971585814434'
P = [('index', 'Home'), ('film', 'PPF and wrapping'), ('coating', 'Ceramic and tint'), ('work', 'Our work'), ('contact', 'Contact')]


def foot(cur):
    links = ''.join(f'<li><a href="{f}.html"{" aria-current=page" if f == cur else ""}>{t}</a></li>' for f, t in P)
    return f'<footer><div class="f1"><div><p>Call or WhatsApp</p><a class="num" href="{T1}">058 573 4341</a></div><div class="fb"><a class="b" href="contact.html">Get a price</a><a class="b l" href="{MAP}">Get directions</a></div></div>' + \
        f'<div class="f2"><a class="fl" href="index.html" aria-label="First Wheel Car Care, home"><img src="img/mark.png" alt="" width="132" height="55" loading="lazy"><span>First Wheel<br>Car Care</span></a><nav aria-label="Footer"><h2>Pages</h2><ul>{links}</ul></nav><div><h2>Visit</h2><ul><li><a href="{MAP}">Street 44, Sharjah, UAE</a></li><li>9 AM to 2 PM</li><li>4 PM to 10 PM</li></ul></div><div><h2>Contact</h2><ul><li><a href="{T2}">058 581 4434</a></li><li><a href="{IG}">@firstwheelcarcare</a></li></ul></div></div>' + \
        '<p class="f3"><a href="credits.html">Photo credits</a></p></footer>'


def cut(h, a, b):
    i = h.index(a)
    return h[:i] + h[h.index(b, i) + len(b):]


for f, _ in P:
    h = open(f'site7/{f}.html').read()
    i, j = h.index('<footer>'), h.index('</footer>') + 9
    h = h[:i] + foot(f) + h[j:]
    if 'sv2' in h:
        h = h.replace('<button class="b l sv2">Save this look</button>', '')
    h = cut(h, '<dialog', '</dialog>')
    if f == 'index':
        # photos hold their place while they load
        for n, sz in (('studio2', None), ('studio1', None), ('studio3', None)):
            pass
    assert 'sv2' not in h and '<dialog' not in h and h.count('<footer>') == 1
    open(f'site8/{f}.html', 'w').write(h)
# photo licences ask for a visible credit, so they get a small page of their own
h = open('site8/contact.html').read()
i, j = h.index('<main'), h.index('</main>') + 7
cr = '<main id="top"><section class="p cr2"><h1>Photo credits</h1><ul><li><b>Water on a glossy bonnet</b>Photo by Tim Simpson, <a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a>. Cropped and edited.</li><li><b>Blue sports car</b>Photo by Axion23, <a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a>. Cropped, and the windows edited.</li></ul></section></main>'
h = h[:i] + cr + h[j:]
h = h.replace('<title>Contact |', '<title>Photo credits |').replace(' aria-current=page', '')
open('site8/credits.html', 'w').write(h)
s = open('site7/style.css').read()
# old footer and saved-picture styles out
s = re.sub(r'\nfooter\{padding.*?(?=\n)', '', s, count=1)
s = s.replace('.dl .b{flex:1}.sv2{margin-top:10px}', '')
s += """
/* Services and studio sit closer together, and photos keep their space while loading */
.sr{padding-bottom:clamp(24px,2.6vw,40px)}.stu{padding-top:clamp(48px,5vw,76px)}.stu .hd{margin-bottom:40px}.row>img{aspect-ratio:1/1.19}.row div img{aspect-ratio:1.16}
/* Footer */
.cta{margin-bottom:clamp(56px,6vw,96px)}
footer{padding:clamp(48px,5.4vw,84px) var(--g) 30px;background:var(--f1);border-radius:clamp(20px,2.4vw,36px) clamp(20px,2.4vw,36px) 0 0}
.f1{display:flex;align-items:end;justify-content:space-between;gap:34px;padding-bottom:clamp(36px,4vw,62px)}.f1 p{color:#c4c0ba;font-size:18px}.num{display:block;font-stretch:125%;font-weight:700;letter-spacing:-.035em;line-height:1.08;white-space:nowrap;font-size:clamp(39px,6.7vw,118px);transition:color .15s}.fb{display:flex;gap:10px;flex:none;padding-bottom:clamp(4px,1vw,16px)}
.f2{display:grid;grid-template-columns:1.5fr 1fr 1fr 1fr;gap:34px;padding:clamp(34px,3.6vw,54px) 0 clamp(34px,4vw,60px);border-top:1px solid var(--ln)}.fl{display:flex;flex-direction:column;align-items:flex-start;gap:16px}.fl img{width:132px;height:auto}.fl span{font-stretch:114%;font-weight:680;font-size:19px;line-height:1.15}.f2 h2{margin-bottom:12px;font-stretch:100%;font-weight:560;font-size:15px;letter-spacing:0;line-height:1.4;color:#a9a6a1}.f2 li{font-size:17px;line-height:1.35;padding:7px 0}.f2 li a{padding:7px 0;transition:color .15s}.f2 [aria-current]{color:var(--o)}
.f3{font-size:14px;color:#a9a6a1}.f3 a{display:inline-block;padding:10px 0}
.cr2{min-height:62vh;padding-top:clamp(120px,12vw,190px)}.cr2 ul{max-width:640px;margin-top:36px}.cr2 li{padding:20px 0;border-top:1px solid var(--ln);color:#cfccc7}.cr2 b{display:block;color:var(--ink);font-weight:640}.cr2 a{text-decoration:underline;text-underline-offset:4px}
@supports(corner-shape:squircle){footer{corner-shape:squircle}}
@media(hover:hover){.num:hover,.f2 a:hover,.f3 a:hover{color:var(--o)}.fl:hover{color:inherit!important}}
@media(max-width:1000px) and (min-width:861px){.f1{display:block}.fb{margin-top:22px}}
@media(max-width:860px){.sr{padding-bottom:20px}.stu{padding-top:44px}.row>img{aspect-ratio:1.05}.row div img{aspect-ratio:1}.f1{display:block}.num{font-size:min(11vw,72px);margin-top:2px}.fb{margin-top:22px}.fb .b{flex:1}.f2{grid-template-columns:1fr 1fr;gap:30px 20px}.fl{grid-column:1/-1;flex-direction:row;align-items:center}.fl img{width:92px}.f2 li{font-size:16px}.f2 nav{grid-row:span 2}}
"""
open('site8/style.css', 'w').write(s)
j = open('site7/app.js').read()
a = j.index('  // save the look as a picture')
b = j.index('  dg.onclick = e =>', a)
b = j.index('\n', b) + 1
j = j[:a] + j[b:]
assert "'.sv2'" not in j and '.dl' not in j
open('site8/app.js', 'w').write(j)
print('built')
