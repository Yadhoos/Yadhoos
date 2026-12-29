{
const PHONE='971585734341'; // WhatsApp number: country code, digits only
const $=i=>document.getElementById(i), $$=(s,r=document)=>[...r.querySelectorAll(s)], wa=t=>'https://wa.me/'+PHONE+'?text='+encodeURIComponent(t);
$$('[data-wa]').forEach(a=>{a.href=wa(a.dataset.wa);a.target='_blank';a.rel='noopener'});
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches, press=(els,on)=>els.forEach(e=>e.setAttribute('aria-pressed',e===on));

/* pages: #ppf, #coating, #tint and #wrap open a page; other links go to a part of the home page */
const pages=$$('[data-page]'), nav=$('nav'), menu=$('menu');
const route=first=>{const id=location.hash.slice(1)||'top', page=pages.find(p=>p.dataset.page===id)||pages[0];
 pages.forEach(p=>p.hidden=p!==page); document.title=(page.dataset.title?page.dataset.title+', ':'')+'First Wheel Car Care';
 $$('a',nav).forEach(a=>a.getAttribute('href')==='#'+id?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));
 nav.classList.remove('open');menu.setAttribute('aria-expanded',false);
 const el=page===pages[0]&&id!=='top'&&$(id); if(el)el.scrollIntoView();else if(!first||id!=='top')scrollTo(0,0)};
document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(!a)return;e.preventDefault();const h=a.getAttribute('href');if(location.hash!==h)history.pushState(null,'',h);route()});
addEventListener('popstate',()=>route());addEventListener('hashchange',()=>route());
menu.onclick=()=>menu.setAttribute('aria-expanded',nav.classList.toggle('open'));

const picks=()=>[];
/* what's bothering you */
const NEED=[['Stone chips','ppf','p-laferrari.webp','Paint protection film','Clear film takes the hit instead of the paint. Most people start with the bonnet and bumper.','See PPF options'],['Swirl marks in the sun','coating','p-lexus.webp','Polishing, then a coating','Polishing takes the marks out. A coating after it keeps the finish easier to look after.','See polishing and coating'],['Always dusty, hard to wash','coating','p-aston.webp','Ceramic or graphene coating','Dust and water let go of the paint more easily, so washing takes less work.','See coatings'],['Too hot inside','tint','t-tint.webp','Window tinting','The right film cuts heat through the glass. It doesn’t have to be the darkest one.','See tinting'],['Tired of the colour','wrap','p-z4.webp','Wrapping','Change the colour and keep the original paint underneath.','See wrapping']];
const ask=i=>{const [,h,img,t,p,l]=NEED[i];press($$('#need button'),$$('#need button')[i]);$('aimg').src='img/'+img;$('at').textContent=t;$('ap').textContent=p;$('al').textContent=l;$('al').href='#'+h};
NEED.forEach(([n],i)=>{const li=document.createElement('li'),b=document.createElement('button');b.type='button';b.textContent=n;b.onclick=()=>ask(i);li.append(b);$('need').append(li)});ask(0);

/* quote */
function draw(){const s=$$('.chips input:checked').map(i=>i.value),m=[$('year').value.trim(),$('car-model').value.trim()].filter(Boolean).join(' '),p=picks();
 const t=['Hi First Wheel, I’d like a quote.','','Car: '+(m||'(tell us the make and model)'),'Services: '+(s.join(', ')||'Not sure yet, please advise'),...(p.length?['','From the car builder:',...p]:[])].join('\n');
 $('msg').textContent=t;$('send').href=wa(t.replace('(tell us the make and model)',''))}
$('f').addEventListener('input',draw);$('f').addEventListener('change',draw);$('f').addEventListener('submit',e=>e.preventDefault());
draw();route(true);
}
