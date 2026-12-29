"""Writes index.html. English text is in the page; Arabic is in AR below. Run: python3 build.py"""
import os,json,re; os.chdir(os.path.dirname(os.path.abspath(__file__)))
AR={ # English: Arabic
'Services':'الخدمات','Studio':'الاستوديو','Visit':'زيارتنا','Car wraps, film and coatings in Sharjah':'تغليف السيارات وأفلام الحماية والطلاء في الشارقة','Choose a car and try a colour on it.':'اختر سيارة وجرّب عليها لوناً.',
'Range Rover':'رنج روفر','Lamborghini':'لامبورغيني','Ferrari':'فيراري','Colour':'اللون','Finish':'اللمسة','Gloss':'لامع','Satin':'ساتان',
'Protection film':'فيلم الحماية','None':'بدون','Front':'الأمام','Full front':'الأمام كامل','Whole car':'السيارة كاملة','Coating':'الطلاء','Ceramic':'سيراميك','Graphene':'جرافين',
'Window tint':'تظليل الزجاج','Add tinting':'أضف التظليل','Send this to First Wheel':'أرسل الاختيار إلى فيرست ويل','Colours on screen are a guide. See the film samples before you choose.':'الألوان على الشاشة تقريبية. شاهد عينات الفيلم قبل الاختيار.',
'Original':'اللون الأصلي','Orange':'برتقالي','Black':'أسود','Racing green':'أخضر غامق','Deep blue':'أزرق غامق','Red':'أحمر','Cement grey':'رمادي إسمنتي','Sand':'رملي',
'What the studio does':'خدمات الاستوديو','Paint protection film':'فيلم حماية الطلاء','Clear film over the paint. Stones and light scratches hit the film first.':'فيلم شفاف فوق الطلاء يتلقى الحصى والخدوش الخفيفة بدلاً من السيارة.',
'Ceramic and graphene coating':'طلاء السيراميك والجرافين','A thin layer that hardens on the paint. More gloss, and dust and water come off more easily.':'طبقة رقيقة تتصلب فوق الطلاء. لمعان أكثر، ويسهل إزالة الغبار والماء.',
'Window tinting':'تظليل الزجاج','Less heat and glare in the cabin. We’ll tell you which shades are allowed.':'حرارة ووهج أقل داخل السيارة. نوضح لك الدرجات المسموح بها.',
'Wrapping':'تغليف السيارات','A new colour or finish over the original paint.':'لون أو لمسة جديدة فوق الطلاء الأصلي.','Polishing':'التلميع','Takes out swirl marks and light scratches. Best done before a coating.':'يزيل آثار الدوائر والخدوش الخفيفة. والأفضل أن يتم قبل الطلاء.',
'Seat covers, accessories, electrical':'أغطية المقاعد والإكسسوارات والكهرباء','Fitted at the studio.':'تركيب داخل الاستوديو.',
'Photographed at First Wheel':'صور من داخل فيرست ويل','Street 44, Sharjah':'شارع 44، الشارقة','Open 9 AM to 2 PM and 4 PM to 10 PM':'من 9 صباحاً إلى 2 ظهراً، ومن 4 عصراً إلى 10 مساءً','Get directions':'الاتجاهات','Call':'اتصل',
'Demo website':'موقع تجريبي','Photo credits':'حقوق الصور','The Lamborghini and Ferrari in the configurator are stand-in photos, cut out and recoloured, used under Creative Commons BY 2.0:':'صورتا لامبورغيني وفيراري في أداة الاختيار صور بديلة تم قصّها وتلوينها، ومستخدمة بموجب رخصة المشاع الإبداعي BY 2.0:',
'Hi First Wheel, I’d like a price for this:':'مرحباً فيرست ويل، أرغب بمعرفة سعر التالي:','Wrap':'تغليف','Your choice':'اختيارك','Nothing added yet':'لم تتم إضافة شيء بعد','yes':'نعم'}
t=lambda s,tag='span',a='':(AR[s],f'<{tag} data-t{" "+a if a else ""}>{s}</{tag}>')[1]
sv=[('Paint protection film','Clear film over the paint. Stones and light scratches hit the film first.'),('Ceramic and graphene coating','A thin layer that hardens on the paint. More gloss, and dust and water come off more easily.'),('Window tinting','Less heat and glare in the cabin. We’ll tell you which shades are allowed.'),('Wrapping','A new colour or finish over the original paint.'),('Polishing','Takes out swirl marks and light scratches. Best done before a coating.'),('Seat covers, accessories, electrical','Fitted at the studio.')]
seg=lambda i,o:f'<div class="seg" id="{i}">'+''.join(f'<button type="button" aria-pressed="{"true" if k==0 else "false"}" data-t>{x}</button>' for k,x in enumerate(o) if AR[x])+'</div>'
FL='https://www.flickr.com/photos/'
html=f'''<!DOCTYPE html>
<html lang="en" dir="ltr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>First Wheel Car Care</title>
<meta name="claude:search" content="Car configurator and website for First Wheel Car Care, a car detailing studio in Sharjah. Visitors choose a car, a wrap colour, a finish, paint film coverage and a coating on a light showroom floor, then send the choice on WhatsApp. English and Arabic.">
<meta name="description" content="Choose a wrap colour, film coverage and coating, and send it to First Wheel Car Care on Street 44, Sharjah.">
<meta name="theme-color" content="#dfe2e4"><link rel="icon" href="img/mark-black.webp"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Sans+Arabic:wght@400;500;600&display=swap" rel="stylesheet"><link rel="stylesheet" href="site.css"></head><body>
<header><a class="n" href="#top"><img src="img/mark-black.webp" alt="First Wheel Car Care" width="300" height="128"></a><nav><a href="#services" data-t>Services</a><a href="#studio" data-t>Studio</a><a href="#visit" data-t>Visit</a></nav><button id="lang" type="button" lang="ar">العربية</button></header>
<main id="top"><section class="cfg"><div class="floor"><h1 data-t>Car wraps, film and coatings in Sharjah</h1><p class="in" data-t>Choose a car and try a colour on it.</p><canvas id="cv" width="1600" height="1000" role="img" aria-label="The car you chose, in the colour you chose"></canvas>
<div class="cars" id="cars"><button type="button" data-car="rangerover" aria-pressed="true" data-t>Range Rover</button><button type="button" data-car="lamborghini" aria-pressed="false" data-t>Lamborghini</button><button type="button" data-car="ferrari" aria-pressed="false" data-t>Ferrari</button></div></div>
<div class="panel"><div class="opts">
<div class="g"><h2><span data-t>Colour</span><output id="cname"></output></h2><ul class="sw" id="sw"></ul></div>
<div class="g"><h2 data-t>Finish</h2>{seg("fin",["Gloss","Satin"])}</div>
<div class="g"><h2 data-t>Protection film</h2>{seg("cov",["None","Front","Full front","Whole car"])}</div>
<div class="g"><h2 data-t>Coating</h2>{seg("coat",["None","Ceramic","Graphene"])}</div>
<label class="ck"><input type="checkbox" id="tint"><span data-t>Add tinting</span></label></div>
<div class="sum"><h2 data-t>Your choice</h2><p id="sum" aria-live="polite"></p><a class="b" id="send" target="_blank" rel="noopener" data-t>Send this to First Wheel</a><p class="s" data-t>Colours on screen are a guide. See the film samples before you choose.</p></div></div></section>
<section class="srv" id="services"><h2 data-t>What the studio does</h2><ul>{"".join("<li>"+t(a,"h3")+t(b,"p")+"</li>" for a,b in sv)}</ul></section>
<section class="st" id="studio"><h2 data-t>Photographed at First Wheel</h2><div><img src="img/range.webp" alt="White Range Rover in the studio" width="1600" height="1451" loading="lazy"><img src="img/huracan.webp" alt="Matte blue Lamborghini in the studio" width="1500" height="2000" loading="lazy"><img src="img/lamp.webp" alt="Headlight and front wing of a white Range Rover" width="612" height="480" loading="lazy"><img src="img/wheel.webp" alt="Black wheel with a yellow brake caliper" width="432" height="576" loading="lazy"><img src="img/headlight.webp" alt="Smoked headlight" width="522" height="480" loading="lazy"></div></section>
<section class="vis" id="visit"><h2 data-t>Street 44, Sharjah</h2><p data-t>Open 9 AM to 2 PM and 4 PM to 10 PM</p><p class="ln"><a href="https://maps.app.goo.gl/Ptutc4Br1jrmBTxX6" target="_blank" rel="noopener" data-t>Get directions</a><a href="tel:+971585734341" dir="ltr">058 573 4341</a><a href="tel:+971585814434" dir="ltr">058 581 4434</a><a href="https://www.instagram.com/firstwheelcarcare/" target="_blank" rel="noopener" dir="ltr">@firstwheelcarcare</a></p></section></main>
<footer><img src="img/mark-white.webp" alt="First Wheel Car Care" width="300" height="128"><details><summary data-t>Photo credits</summary><p data-t>The Lamborghini and Ferrari in the configurator are stand-in photos, cut out and recoloured, used under Creative Commons BY 2.0:</p><p dir="ltr"><a href="{FL}camtraveller/19869744229" target="_blank" rel="noopener">“Living My Childhood Dream” by Uddhav Gupta</a>, <a href="{FL}javoalfaro2/9535142026" target="_blank" rel="noopener">“Meet Tacometro.cl” by Javo Alfaro</a>, <a href="https://creativecommons.org/licenses/by/2.0/" target="_blank" rel="noopener">CC BY 2.0</a></p></details><span data-t>Demo website</span></footer>
<script>const AR={json.dumps(AR,ensure_ascii=False,separators=(",",":"))};</script><script src="car-rangerover.js"></script><script src="site.js"></script></body></html>'''
for x in re.findall(r'data-t>([^<]+)<',html): assert x in AR,x
open('index.html','w').write(html)
