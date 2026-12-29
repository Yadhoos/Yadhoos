"""Writes index.html. Edit the text here, then run: python3 build.py"""
WA='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.6-6.1c-.3-.1-1.500-.7-1.700-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.200-.300.200-.500.100a6.700 6.700 0 0 1-3.300-2.900c-.300-.400.200-.400.700-1.300v-.500l-.800-1.900c-.200-.500-.400-.400-.600-.400h-.500a1 1 0 0 0-.700.300c-.900.900-1.100 2.100-.400 3.500a11 11 0 0 0 5.200 4.700c1.900.800 2.700.700 3.300.600.700-.100 1.500-.600 1.700-1.200.2-.6.2-1.100.1-1.200l-.6-.3z"/></svg>'
wa=lambda t,label,c='btn':f'<a class="{c}" data-wa="{t}">{WA if "btn" in c else ""}{label}</a>'
def page(id,title,lead,img,alt,body,faqs,ask,short):
    f=''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in faqs)
    return f'''<article data-page="{id}" data-title="{short}" hidden>
<section class="top"><img src="img/{img}" alt="{alt}"><div><h1>{title}</h1><p class="lead">{lead}</p><p class="acts">{wa(ask,"Ask for a price")}</p></div></section>
{body}
<section class="band faq"><h2>Common questions</h2><div>{f}</div></section>
<section class="band next"><h2>Tell us what you drive</h2><a class="btn" href="#quote">Get a quote</a></section></article>'''
yn=lambda a,b,ya,na:f'<section class="band light"><div class="yn"><div><h2>{a}</h2><ul>'+''.join(f'<li>{x}</li>' for x in ya)+f'</ul></div><div><h2>{b}</h2><ul>'+''.join(f'<li>{x}</li>' for x in na)+'</ul></div></div></section>'
ppf=page('ppf','Paint protection film (PPF)','A clear film over the paint. Stones, sand and light scratches hit the film, not your car.','t-ppf.webp','White Range Rover front with the film-covered panels lit',
 '''<section class="band"><h2>Choose how much to cover</h2><p class="lead">The lit panels are the ones under film.</p><div class="cov">
<div><img src="img/ppf-front.webp" alt="Bonnet and bumper lit" width="1000" height="651"><h3>Front</h3><p>Bonnet and bumper, where most stone chips land.</p></div>
<div><img src="img/ppf-fullfront.webp" alt="Bonnet, bumper, wings, headlights and mirrors lit" width="1000" height="651"><h3>Full front</h3><p>Adds the front wings, headlights and mirrors. Good for daily highway driving.</p></div>
<div><img src="img/ppf-whole.webp" alt="Every painted panel lit" width="1000" height="651"><h3>Whole car</h3><p>Every painted panel, including doors, roof and rear.</p></div></div></section>'''
 +yn('What it helps with','What it won’t do',['Stone chips and sand','Light scratches and car park rubs','Bug marks and bird droppings, if you wash them off soon'],['Stop dents or hard knocks','Hide damage that’s already there','Last forever. It’s made to be replaced']),
 [('Can you see the film?','Clear film is hard to spot once it’s on. Up close you may see an edge where a panel is only partly covered.'),('Should I polish the car first?','Usually, yes. Marks in the paint will still show through clear film.'),('Can I add ceramic coating on top?','Yes. The film takes the stones and the coating makes it easier to wash.'),('Can it be removed later?','Yes. It’s designed to be peeled off by a fitter, and the paint stays underneath.')],
 'Hi First Wheel, I’d like a price for PPF. My car is a ','PPF')
coat=page('coating','Ceramic and graphene coating','A thin, hard layer that bonds to the paint. More gloss, and dust and water come off with less effort.','t-ceramic.webp','Range Rover shown in glossy green, with studio lights reflected in the bonnet',
 '''<section class="band light"><h2>Which one do you need?</h2><div class="tbl"><table><thead><tr><td></td><th>Coating</th><th>PPF</th><th>Polishing</th></tr></thead><tbody>
<tr><th>Easier washing</th><td>Yes</td><td>Some</td><td>No</td></tr><tr><th>More gloss</th><td>Yes</td><td>Depends on the film</td><td>Yes</td></tr><tr><th>Stops stone chips</th><td>No</td><td>Yes</td><td>No</td></tr><tr><th>Removes swirl marks</th><td>No, it goes on after polishing</td><td>No</td><td>Yes</td></tr></tbody></table></div></section>
<section class="band need" style="align-items:center"><img src="img/t-polish.webp" alt="Range Rover shown in red, close up on the headlight and wing" width="1000" height="625"><div><h2>Polish first, then coat</h2><p class="lead">A coating locks in whatever is under it. Polishing takes out swirl marks and light scratches first, so what you seal in is clean, clear paint.</p></div></section>''',
 [('What’s the difference between ceramic and graphene?','Graphene coatings are ceramic-type coatings with graphene added. Both add gloss and make washing easier. Tell us how you use the car and we’ll suggest one.'),('Do I still need to wash the car?','Yes, but it’s quicker. Use a gentle car shampoo and a soft mitt.'),('Will it stop scratches?','It helps with very light marks from washing. For stones and scratches, choose PPF.')],
 'Hi First Wheel, I’d like a price for ceramic or graphene coating. My car is a ','Coating')
win='<svg viewBox="0 0 1600 900" preserveAspectRatio="none" aria-hidden="true"><path fill="#070707" fill-rule="evenodd" d="M0 0H1600V900H0zM150 770 330 190Q352 118 430 112L1370 70Q1452 68 1462 150L1512 730Q1516 800 1440 802L196 826Q134 826 150 770z"/><path fill="none" stroke="#2c2b29" stroke-width="10" d="M150 770 330 190Q352 118 430 112L1370 70Q1452 68 1462 150L1512 730Q1516 800 1440 802L196 826Q134 826 150 770z"/></svg>'
tint=page('tint','Window tinting','Film on the glass that cuts heat and glare and gives you more privacy.','t-tint.webp','Range Rover shown in black, close up on the windows',
 f'''<section class="band light"><h2>See the shade from inside</h2><div class="glass"><div class="win" id="win"><img src="img/lamborghini.webp" alt="The studio seen through a car window" width="1800" height="2400"><i></i>{win}</div><div><h3 id="tname">Light</h3><p id="tdesc" style="margin-top:10px"></p><div class="seg" id="tseg"><button type="button">None</button><button type="button">Light</button><button type="button">Medium</button><button type="button">Dark</button></div></div></div></section>
'''+yn('What it helps with','Before you choose',['Heat coming through the glass','Glare from low sun','Privacy for people and bags inside','Sun fading on seats and trim'],['The UAE limits how dark tint can be','The rules differ for the windscreen','Ask us which shades are allowed for your car']),
 [('How dark can I go?','There’s a legal limit, and rules can change. Ask us before you choose a shade.'),('Does darker mean cooler?','Not always. Heat rejection depends on the type of film, not only the shade.'),('Can you remove old tint?','Send us a photo of the glass and we’ll tell you what’s possible.')],
 'Hi First Wheel, I’d like a price for window tinting. My car is a ','Tinting')
wrap=page('wrap','Car wrapping','Change the colour or the finish without repainting. The original paint stays underneath.','lamborghini.webp','Matte dark Lamborghini in the First Wheel studio',
 '''<section class="band need" style="align-items:center"><div><h2>Gloss, satin or matte</h2><p class="lead">Gloss looks closest to paint. Satin has a soft sheen. Matte has almost no reflection. Try gloss and satin on our Range Rover.</p><p class="acts"><a class="btn" href="#top">Open the car builder</a></p></div><img src="img/share.webp" alt="Range Rover shown wrapped in orange" width="1200" height="750"></section>'''
 +yn('What it’s good for','Good to know',['A new colour you can go back on','Covering just the roof, mirrors or bonnet','Company colours and branding'],['Damaged or peeling paint needs fixing first','A wrap is thinner than PPF, so it protects less','A colour change may need updating on your registration']),
 [('Will the colour match the screen?','Not exactly. The builder gives you an idea. We’ll go through real film samples before you decide.'),('Can I wrap only part of the car?','Yes. A black roof or mirrors is a common choice.'),('How do I wash a wrapped car?','By hand, with a gentle shampoo. Avoid stiff brushes and automatic washes.')],
 'Hi First Wheel, I’d like a price for a wrap. My car is a ','Wrapping')
tile=lambda w,h,img,alt,t,p:f'<a class="tile {w}" href="#{h}"><img src="img/{img}" alt="{alt}" loading="lazy"><span><h3>{t}</h3><p>{p}</p></span></a>'
svcs=['PPF','Ceramic coating','Graphene coating','Window tinting','Wrapping','Polishing','Seat covers','Accessories','Electrical work']
chips=''.join(f'<label><input type="checkbox" id="s{i}" value="{s}">{s}</label>' for i,s in enumerate(svcs))
home=f'''<article data-page="home">
<section class="stage" id="top"><div class="say"><h1>Car wrapping, PPF and tinting in Sharjah</h1><p>Try a colour on this Range Rover from our studio.</p></div>
<div class="car" id="car" role="img" aria-label="Range Rover in the First Wheel studio, shown in the colour you choose"><img src="img/scene.webp" alt="" width="1600" height="1280" fetchpriority="high"><canvas width="1600" height="1280"></canvas></div>
<div class="dash"><p class="note">Colour preview. Real film shades vary.</p>
<div><span class="lab">Colour<output id="cname">White, no wrap</output></span><ul class="sw" id="sw"></ul></div>
<div><span class="lab">Finish</span><div class="seg" id="fin"><button type="button" aria-pressed="true">Gloss</button><button type="button" aria-pressed="false">Satin</button></div></div>
<div><span class="lab">Protection film</span><div class="seg" id="cov"><button type="button" aria-pressed="true">None</button><button type="button" aria-pressed="false">Front</button><button type="button" aria-pressed="false">Full front</button><button type="button" aria-pressed="false">Whole car</button></div></div>
<a class="btn" id="sendcar" target="_blank" rel="noopener">{WA}Ask for a price</a></div></section>
<section class="band" id="services"><h2>What we do</h2><div class="tiles">
{tile('w7','ppf','t-ppf.webp','Front of a white Range Rover with film-covered panels lit','Paint protection film','Clear film that takes the stone chips for your paint.')}
{tile('w5','wrap','lamborghini-s.webp','Matte dark Lamborghini in the studio','Wrapping','A new colour or finish, without repainting.')}
{tile('w4','tint','t-tint.webp','Range Rover windows, close up','Window tinting','Less heat, less glare, more privacy.')}
{tile('w4','coating','t-ceramic.webp','Glossy green bonnet reflecting studio lights','Ceramic and graphene','Gloss that’s easier to keep clean.')}
{tile('w4','coating','t-polish.webp','Red Range Rover wing and headlight, close up','Polishing','Swirl marks and light scratches out.')}
</div><p class="more"><span>We also fit seat covers and accessories, and do electrical work.</span>{wa('Hi First Wheel, I’m asking about seat covers, accessories or electrical work. My car is a ','Ask about these','go')}</p></section>
<section class="band light"><div class="need"><div><h2>What’s bothering you about your car?</h2><ul id="need"></ul></div><div class="ans" aria-live="polite"><img id="aimg" alt=""><div><h3 id="at"></h3><p id="ap"></p><a class="btn" id="al"></a></div></div></div></section>
<section class="studio" id="visit"><div class="pic"><img src="img/lamborghini.webp" alt="Matte dark Lamborghini in front of the studio’s painted First Wheel wall" width="1800" height="2400" loading="lazy"></div><div class="inf"><h2>Visit the studio</h2>
<dl><div><dt>Address</dt><dd>Street 44, Sharjah</dd></div><div><dt>Open</dt><dd>9 AM to 2 PM<br>4 PM to 10 PM</dd></div><div><dt>Phone</dt><dd><a href="tel:+971585734341">058 573 4341</a><a href="tel:+971585814434">058 581 4434</a></dd></div><div><dt>Instagram</dt><dd><a href="https://www.instagram.com/firstwheelcarcare/" target="_blank" rel="noopener">@firstwheelcarcare</a></dd></div></dl>
<p class="acts"><a class="btn" href="https://maps.app.goo.gl/Ptutc4Br1jrmBTxX6" target="_blank" rel="noopener">Get directions</a><a class="btn line" href="tel:+971585734341">Call us</a></p></div></section>
<section class="band light" id="quote"><div class="quote"><div><h2>Get a quote</h2><p class="lead">Fill in what you know. We’ll reply on WhatsApp.</p><form id="f"><div><label for="car-model">Car make and model</label><input type="text" id="car-model" placeholder="For example, Nissan Patrol" autocomplete="off"></div><div><label for="year">Year</label><input type="text" id="year" inputmode="numeric" maxlength="4" autocomplete="off"></div><fieldset><legend>What do you need?</legend><div class="chips">{chips}</div></fieldset></form></div>
<div class="slip"><h3>Your message</h3><pre id="msg" aria-live="polite"></pre><a class="btn" id="send" target="_blank" rel="noopener">{WA}Send on WhatsApp</a></div></div></section></article>'''
nav=[('ppf','PPF'),('coating','Coating'),('tint','Tinting'),('wrap','Wrapping'),('visit','Visit')]
links=lambda n:''.join(f'<a href="#{h}">{t}</a>' for h,t in n)
open('index.html','w').write(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>First Wheel Car Care</title>
<meta name="claude:search" content="Demo website for First Wheel Car Care, a car studio on Street 44 in Sharjah. Visitors can change the wrap colour and paint film coverage on a real Range Rover photographed in the studio, read about PPF, coatings, tinting and wrapping, and send a quote request on WhatsApp.">
<meta name="description" content="Car wrapping, PPF, ceramic coating and window tinting on Street 44, Sharjah. Try a colour on our Range Rover and get a price on WhatsApp.">
<meta name="theme-color" content="#070707"><link rel="icon" href="img/mark.webp"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anybody:wdth,wght@50..150,400..900&family=Instrument+Sans:wght@400..700&display=swap" rel="stylesheet"><link rel="stylesheet" href="site.css"></head><body>
<header><a class="brand" href="#top" aria-label="First Wheel Car Care, home"><img src="img/mark.webp" alt="" width="300" height="128"></a><nav id="nav" aria-label="Main">{links(nav)}</nav><a class="btn" href="#quote">Get a quote</a><button id="menu" type="button" aria-label="Menu" aria-expanded="false" aria-controls="nav"><i></i><i></i></button></header>
<main>{home}{ppf}{coat}{tint}{wrap}</main>
<footer><img src="img/mark.webp" alt="First Wheel Car Care" width="300" height="128"><div>{links(nav[:4])}</div><div>{links([('visit','Visit the studio'),('quote','Get a quote'),('top','Car builder')])}</div><div><a href="tel:+971585734341">058 573 4341</a><a href="tel:+971585814434">058 581 4434</a><a href="https://www.instagram.com/firstwheelcarcare/" target="_blank" rel="noopener">Instagram</a></div><p class="demo">Demo website. Details to be confirmed by the studio.</p></footer>
<div class="dock">{wa('Hi First Wheel, I’d like a price for my car. It’s a ','WhatsApp us').replace('<a ','<a id="dockwa" ',1)}<a class="btn line" href="tel:+971585734341">Call</a></div>
<script src="car-data.js"></script><script src="site.js"></script><script type="module">{open('restore.js').read().strip()}</script></body></html>''')
# The car builder reads these two pictures pixel by pixel, so they are built into a script (works from any host or frame)
import base64
uri=lambda f:'data:image/webp;base64,'+base64.b64encode(open(f'img/{f}.webp','rb').read()).decode()
open('car-data.js','w').write(f'// Made by build.py from img/scene.webp and img/paint.webp\nconst CAR_DATA={{scene:"{uri("scene")}",\npaint:"{uri("paint")}"}};\n')
