"""Builds the Basic and Professional demos from the Premium site in website/. Run: python3 build_tiers.py"""
import os,re,shutil
root=os.path.dirname(os.path.abspath(__file__)); os.chdir(root+'/website')
g={}; exec(open('build.py').read(),g); css=open('site.css').read(); js=open('site.js').read(); wa,WA,links,FL,PH=(g[k] for k in('wa','WA','links','FL','PH'))
os.chdir(root)
def cut(s,a,b,new=''):
    i=s.index(a); j=s.index(b,i); return s[:i]+new+s[j:]
def sub(s,a,b):
    assert a in s,a[:70]; return s.replace(a,b)
def write(d,html,style,script,imgs):
    os.makedirs(d+'/img',exist_ok=True)
    for f in os.listdir(d+'/img'): os.remove(f'{d}/img/{f}')
    for f in imgs: shutil.copy('website/img/'+f,d+'/img/'+f)
    for n,t in(('index.html',html),('site.css',style),('site.js',script)): open(f'{d}/{n}','w').write(t)
head=lambda s,d:f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>First Wheel Car Care</title>
<meta name="claude:search" content="{s}">
<meta name="description" content="{d}">
<meta name="theme-color" content="#070707"><link rel="icon" href="img/mark.webp"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anybody:wdth,wght@50..150,400..900&family=Instrument+Sans:wght@400..700&display=swap" rel="stylesheet"><link rel="stylesheet" href="site.css"></head><body>
'''
D='PPF, ceramic coating, window tinting and wrapping on Street 44, Sharjah. WhatsApp or call 058 573 4341.'
dock=f'''<div class="dock">{wa('Hi First Wheel, I’d like a price for my car. It’s a ','WhatsApp us')}<a class="btn line" href="tel:+971585734341">Call</a></div>\n'''
MAP='https://maps.app.goo.gl/Ptutc4Br1jrmBTxX6'

# ---------- Professional: home, four service pages, problem picker, quote form ----------
P=[('ppf','p-laferrari.webp','Red LaFerrari seen from the front','PPF','Stops stone chips','50% 60%'),('coating','p-aston.webp','Water beading on a dark blue Aston Martin','Coating','Gloss that’s easy to wash','42% 50%'),('tint','t-tint.webp','Range Rover windows, close up','Tinting','Less heat and glare','36% 50%'),('wrap','lamborghini.webp','Matte dark Lamborghini in the First Wheel studio','Wrapping','A new colour or finish','52% 66%')]
hero='<section class="four" id="top"><div class="say"><h1>PPF, coating, tinting and wrapping in Sharjah</h1><p class="acts">'+'<a class="btn" href="#quote">Get a quote</a><a class="btn line" href="tel:+971585734341">Call 058 573 4341</a></p></div><nav class="strips" aria-label="Services">'+''.join(f'<a href="#{h}"><img src="img/{i}" alt="{a}" style="object-position:{o}"><span><b>{t}</b><em>{p}</em></span></a>' for h,i,a,t,p,o in P)+'</nav></section>'
home=cut(g['home'],'<section class="stage"','<section class="band" id="services">',hero)
home=cut(home,'<section class="band" id="services">','<section class="band light"><div class="need">')
visit=home[home.index('<section class="studio"'):home.index('<section class="band light" id="quote">')]
extra=f'''<section class="band need extra"><img src="img/p-wheel.webp" alt="Dark alloy wheel with a yellow brake caliper" width="1024" height="681" loading="lazy"><div><h2>Seat covers, accessories and electrical</h2><p class="lead">We do these too. Tell us the car and what you’re after.</p><p class="acts">{wa('Hi First Wheel, I’m asking about seat covers, accessories or electrical work. My car is a ','Ask on WhatsApp')}</p></div></section>'''
home=sub(home,visit,extra+visit)
wrap=sub(sub(g['wrap'],'Try gloss and satin in the car builder.','Ask to see real film samples before you decide.'),'<a class="btn" href="#top">Open the car builder</a>',wa('Hi First Wheel, I’d like to see wrap film samples. My car is a ','Ask to see samples'))
wrap=sub(wrap,'The builder gives you an idea. We’ll go through','We’ll go through')
tint=cut(g['tint'],'<section class="band light"><h2>See the shade','<section class="band light"><div class="yn">')
credits=sub(g['credits'],'The builder’s Lamborghini and Ferrari were cut out, relit and recoloured. The rest were resized and cropped.','They were resized and cropped.')
for n in('Lamborghini Aventador','Ferrari 550'): credits=cut(credits,f'<li><b>{n}</b>','<li><b>'+('Ferrari 550' if 'A' in n else 'LaFerrari'))
foot=lambda demo,l:f'<footer><img src="img/mark.webp" alt="First Wheel Car Care" width="300" height="128"><div>{l}</div><div>{links([("visit","Visit the studio"),("quote","Get a quote")]) if l else ""}</div><div><a href="tel:+971585734341">058 573 4341</a><a href="tel:+971585814434">058 581 4434</a><a href="https://www.instagram.com/firstwheelcarcare/" target="_blank" rel="noopener">Instagram</a></div>{demo}</footer>'
demo='<p class="demo">Demo website. Details to be confirmed by the studio. Some photos show stand-in cars, not our work. <a href="#credits">Photo credits</a></p>'
pro=head('Demo website for First Wheel Car Care, a car studio on Street 44 in Sharjah. It has a home page with four large slanted service photos, a page each for PPF, coating, tinting and wrapping, a picker that matches a car problem to a service, and a quote form that writes a WhatsApp message.',D)+f'''<header><a class="brand" href="#top" aria-label="First Wheel Car Care, home"><img src="img/mark.webp" alt="" width="300" height="128"></a><nav id="nav" aria-label="Main">{links(g["nav"])}</nav><a class="btn" href="#quote">Get a quote</a><button id="menu" type="button" aria-label="Menu" aria-expanded="false" aria-controls="nav"><i></i><i></i></button></header>
<main>{home}{g["ppf"]}{g["coat"]}{tint}{wrap}{credits}</main>
{foot(demo,links(g["nav"][:4]))}
{dock}<script src="site.js"></script><script type="module">{open("website/restore.js").read().strip()}</script></body></html>'''
pjs=cut(js,'/* car builder','/* what','const picks=()=>[];\n'); pjs=cut(pjs,'/* tint preview */','/* quote */'); pjs=pjs[:pjs.index('/* the other cars')] if '/* the other cars' in pjs else pjs
pjs=re.sub(r"\nnew ResizeObserver[\s\S]*$",'',pjs).rstrip()+'\ndraw();route(true);\n}\n'
pcss=css+'''
/* opening screen: four service photos cut at the logo's angle */
.four{display:grid;grid-template-rows:auto minmax(0,1fr);min-height:max(620px,calc(100svh - var(--bar)));gap:34px;padding-top:34px;overflow:clip}
.four .say{display:flex;align-items:end;justify-content:space-between;gap:28px 60px;padding-inline:var(--edge)}.four h1{max-width:17em}.four .acts{margin:0;flex:none}
.strips{--s:clamp(60px,8vw,130px);display:flex;margin-inline:calc(var(--s)*-.5)}
.strips a{position:relative;flex:1 1 0;margin-inline:calc(var(--s)*-.5 + 4px);clip-path:polygon(var(--s) 0,100% 0,calc(100% - var(--s)) 100%,0 100%);overflow:hidden;color:var(--white);text-decoration:none;transition:flex-grow .5s cubic-bezier(.2,.7,.1,1)}
.strips a:hover,.strips a:focus-visible{flex-grow:1.45}.strips img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.strips a::after{content:"";position:absolute;inset:45% 0 0;background:linear-gradient(transparent,rgba(0,0,0,.9))}
.strips span{position:absolute;z-index:1;left:calc(var(--s)*.62);right:var(--s);bottom:30px;min-width:200px}.strips b{display:block;font:750 clamp(22px,2vw,32px)/1.1 var(--head);font-stretch:125%}.strips em{font-style:normal;color:#e4e2dc}
.strips a:focus-visible{outline:none}.strips a:focus-visible b,.strips a:hover b{text-decoration:underline;text-decoration-color:var(--orange);text-decoration-thickness:4px;text-underline-offset:8px}
.strips a:last-child img{height:100%}.extra{align-items:center}
.strips a:first-child span{left:calc(var(--s) - 4px + var(--edge));right:0}
@media(max-width:1100px){.four .say{display:block}.four .acts{margin-top:22px}}
@media(max-width:900px){.four{display:block;min-height:0;padding-top:24px}.strips{--s:0px;flex-direction:column;gap:6px;margin:26px 0 0}.strips a{flex:none;height:29vw;min-height:128px;margin:0;clip-path:polygon(0 0,100% 0,100% calc(100% - 22px),0 100%);margin-bottom:-16px}.strips span{left:var(--edge);bottom:34px}.strips a::after{inset:0;background:linear-gradient(90deg,rgba(0,0,0,.8),transparent 75%)}.four .acts .btn{display:none}.four .acts{display:none}}
'''
im=lambda s:sorted(set(re.findall(r'img/([\w-]+\.webp)',s))|set(re.findall(r"'([\w-]+\.webp)'",s)))
write('website-professional',pro,pcss,pjs,[f for f in im(pro+pjs) if f!='scene.webp'])

# ---------- Basic: one page ----------
B=[('p-laferrari.webp','Red LaFerrari seen from the front','Paint protection film','Clear film that takes the stone chips for your paint.','PPF'),('p-aston.webp','Water beading on a dark blue Aston Martin','Ceramic and graphene coating','More gloss, and dust and water wash off more easily.','ceramic or graphene coating'),('p-m3.webp','Light blue BMW M3','Wrapping','A new colour or finish. Your paint stays underneath.','a wrap'),('t-tint.webp','Range Rover windows, close up','Window tinting','Less heat and glare, and more privacy.','window tinting'),('p-lexus.webp','Sky reflected in a black Lexus bonnet','Polishing','Takes out swirl marks and light scratches.','polishing'),('p-wheel.webp','Dark alloy wheel with a yellow brake caliper','Seat covers, accessories, electrical','Tell us the car and what you’re after.','seat covers, accessories or electrical work')]
rows=''.join(f'<li><img src="img/{i}" alt="{a}" loading="lazy" width="1024" height="683"><h3>{t}</h3><p>{p}</p>{wa(f"Hi First Wheel, I’d like a price for {k}. My car is a ","Ask for a price","go")}</li>' for i,a,t,p,k in B)
cr='<details class="cr"><summary>Photo credits</summary><p>Stand-in cars until the studio’s own photos are ready. Resized and cropped, used under <a href="https://creativecommons.org/licenses/by/2.0/" target="_blank" rel="noopener">Creative Commons BY 2.0</a>.</p><ul>'+''.join(f'<li><a href="{FL}{u}" target="_blank" rel="noopener">{c}: “{t}” by {b}</a></li>' for c,t,b,u in PH if c in('LaFerrari','BMW M3','Aston Martin DB9','Lexus IS350','Ferrari wheel'))+'</ul></details>'
basic=head('Demo one-page website for First Wheel Car Care, a car studio on Street 44 in Sharjah. The first screen shows the studio, its hours and phone numbers, followed by six services with photos and WhatsApp links.',D)+f'''<main>
<section class="card" id="top"><div class="pic"><img src="img/lamborghini.webp" alt="Matte dark Lamborghini in front of the studio’s painted First Wheel wall" width="1800" height="2400" fetchpriority="high"></div>
<div class="inf"><img class="logo" src="img/mark.webp" alt="First Wheel Car Care" width="300" height="128"><h1>Car detailing, film and wraps in Sharjah</h1>
<dl><div><dt>Address</dt><dd><a href="{MAP}" target="_blank" rel="noopener">Street 44, Sharjah</a></dd></div><div><dt>Open</dt><dd>9 AM to 2 PM, 4 PM to 10 PM</dd></div><div><dt>Phone</dt><dd><a href="tel:+971585734341">058 573 4341</a><a href="tel:+971585814434">058 581 4434</a></dd></div></dl>
<p class="acts">{wa('Hi First Wheel, I’d like a price for my car. It’s a ','WhatsApp us')}<a class="btn line" href="{MAP}" target="_blank" rel="noopener">Get directions</a></p></div></section>
<section class="band light"><h2>What we do</h2><ul class="list">{rows}</ul></section>
<section class="band next"><h2>Send us a photo of your car</h2>{wa('Hi First Wheel, here’s a photo of my car. It’s a ','Open WhatsApp')}</section></main>
<footer><img src="img/mark.webp" alt="" width="300" height="128"><div class="demo"><p>Demo website. Details to be confirmed by the studio. Some photos show stand-in cars, not our work.</p>{cr}</div><div><a href="https://www.instagram.com/firstwheelcarcare/" target="_blank" rel="noopener">@firstwheelcarcare</a></div></footer>
{dock}<script src="site.js"></script></body></html>'''
bcss=css+'''
/* one page: everything a customer needs is on the first screen */
.card{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);min-height:max(660px,100svh)}
.card .pic{position:relative;overflow:hidden}.card .pic img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 66%;clip-path:polygon(0 0,100% 0,82% 100%,0 100%)}
.card .inf{align-self:center;padding:48px var(--edge) 48px 12px}.card .logo{width:clamp(120px,12vw,190px);margin-bottom:clamp(28px,4vw,60px)}
.list{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:52px 22px;margin-top:clamp(32px,4vw,56px)}.list img{width:100%;aspect-ratio:3/2;object-fit:cover}.list h3{margin-top:20px}.list p{margin-top:8px;max-width:34ch}.list .go{margin-top:6px}
footer{grid-template-columns:200px minmax(0,1fr) auto}.cr summary{min-height:44px;font-size:16px;justify-content:flex-start;padding:0}.cr{border:0!important}.cr p{padding:0 0 8px}.demo p{max-width:64ch}footer .demo{grid-column:auto}.cr li a,.cr p a{text-decoration:underline;text-underline-offset:3px}.cr p a{display:inline}
@media(max-width:900px){.card{display:block;min-height:0}.card .pic{height:52svh;min-height:330px}.card .pic img{clip-path:polygon(0 0,100% 0,100% 86%,0 100%);object-position:50% 70%}.card .inf{padding:20px var(--edge) 48px}.card .logo{width:110px;position:absolute;top:16px;left:var(--edge);background:var(--black);padding:10px;margin:0}.card .acts{display:none}.card{position:relative}.list{grid-template-columns:1fr 1fr;gap:36px 16px}footer{grid-template-columns:minmax(0,1fr)}}
@media(max-width:560px){.list{grid-template-columns:minmax(0,1fr)}}
'''
bjs="""// WhatsApp number: country code, digits only
const PHONE='971585734341';
document.querySelectorAll('[data-wa]').forEach(a=>{a.href='https://wa.me/'+PHONE+'?text='+encodeURIComponent(a.dataset.wa);a.target='_blank';a.rel='noopener'});
"""
write('website-basic',basic,bcss,bjs,im(basic))
