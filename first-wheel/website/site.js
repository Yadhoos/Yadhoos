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

/* car builder: repaints the studio photo. paint.webp stacks three maps: where the paint is, its shading, its reflections */
const COLORS=[['No wrap',null,'linear-gradient(115deg,#fff,#c9c9c6)'],['Orange','#e2560c'],['Black','#121315','linear-gradient(115deg,#77797d 8%,#2a2b2d 40%,#000)'],['Racing green','#0f3b2e'],['Deep blue','#123a7a'],['Red','#7a1016'],['Cement grey','#85898c'],['Sand','#b9a67d']];
const Z={bonnet:[[385,512],[640,492],[1110,496],[1405,598],[1412,634],[880,642],[640,620],[530,612],[450,560]],bumper:[[560,686],[600,726],[868,735],[905,768],[1310,757],[1440,692],[1480,960],[820,985],[560,985],[545,850],[497,768]],wing:[[378,500],[450,556],[530,612],[562,690],[500,770],[420,770],[378,830]],l1:[[533,612],[690,625],[845,640],[866,690],[850,728],[700,726],[600,712]],l2:[[1312,645],[1405,628],[1430,690],[1370,722],[1320,712]],mir:[[233,440],[246,422],[292,414],[338,418],[355,440],[357,470],[345,479],[290,481],[234,474]]};
const COV=[null,['bonnet','bumper'],['bonnet','bumper','wing','l1','l2','mir'],'all'];
const car={c:0,gloss:true,cov:0}, cv=$('car').querySelector('canvas'), cx=cv.getContext('2d'), small=innerWidth<700, W=small?1000:1600, H=W*.8;
cv.width=W;cv.height=H;
const mk=(w=W,h=H)=>Object.assign(document.createElement('canvas'),{width:w,height:h}), load=s=>new Promise((ok,no)=>{const i=new Image;i.onload=()=>ok(i);i.onerror=no;i.src=s});
const CARS=window.CARS,NAMES={rangerover:'Range Rover',lamborghini:'Lamborghini',ferrari:'Ferrari'},ready={};let who='rangerover',base,maps,zones=Z,shown=mk(),run=0;
const zone=(keys,blur=1.5)=>{const c=mk(),x=c.getContext('2d',{willReadFrequently:true});x.filter=`blur(${blur}px)`;x.fillStyle='#fff';keys.forEach(k=>{x.beginPath();zones[k].forEach(([a,b])=>x.lineTo(a*W/1600,b*W/1600));x.fill()});return x.getImageData(0,0,W,H).data};
const render=()=>{
 const o=mk(),x=o.getContext('2d'),im=new ImageData(new Uint8ClampedArray(base),W,H),d=im.data,n=W*H,hex=COLORS[car.c][1],g=car.gloss;
 const c=hex&&[1,3,5].map(i=>parseInt(hex.slice(i,i+2),16)), k=COV[car.cov], z=k&&(k==='all'?null:zone(k)), li=k&&(k.includes('l1')||k==='all')?zone(['l1','l2','mir']):null;
 for(let i=0,p=0;i<n;i++,p+=4){const a=maps[p]/255;
  if(a>.01&&(c||!g)){const s=maps[p+n*4]/255,r=maps[p+n*8],sh=Math.pow(s,1.25),add=r*(g?.75:.16)+s*s*s*s*(g?13:9);for(let j=0;j<3;j++)d[p+j]=d[p+j]*(1-a)+((c?c[j]:226)*sh+add)*a}
  if(k){let m=z?a*z[p+3]/255:a;if(li)m=Math.max(m,li[p+3]/255);const f=.26+.74*m;for(let j=0;j<3;j++)d[p+j]=Math.max(7,d[p+j]*f)}}
 x.putImageData(im,0,0);return o};
const paint=()=>{if(!base)return;const next=render(),old=shown,id=++run,t0=performance.now(),dur=calm?0:750;shown=next;
 const step=t=>{if(id!==run)return;const q=dur?Math.min(1,Math.max(0,(t-t0)/dur)):1,e=1-Math.pow(1-q,3),s=H*.65,x=-s+(W+s)*e;
  cx.drawImage(old,0,0);cx.save();cx.beginPath();cx.moveTo(-s*2,0);cx.lineTo(x+s,0);cx.lineTo(x,H);cx.lineTo(-s*2,H);cx.clip();cx.drawImage(next,0,0);cx.restore();if(q<1)requestAnimationFrame(step);else cx.drawImage(next,0,0)};
 requestAnimationFrame(step)};
const label=()=>COLORS[car.c][0], covs=['None','Front','Full front','Whole car'];
const picks=()=>{const l=[];if(car.c)l.push('Wrap: '+label()+', '+(car.gloss?'gloss':'satin'));if(car.cov)l.push('PPF: '+covs[car.cov].toLowerCase());return l};
let touched=false;
const sync=()=>{$('cname').textContent=label();$('sendcar').href=wa(['Hi First Wheel, I’d like a price for:',...(picks().length?picks():['']),'','My car is a '].join('\n'));if(picks().length)$('dockwa').href=$('sendcar').href;draw()};
COLORS.forEach(([n,h,s],i)=>{const li=document.createElement('li'),b=document.createElement('button');b.type='button';b.title=n;b.setAttribute('aria-label',n);b.style.setProperty('--c',s||h);b.setAttribute('aria-pressed',!i);b.onclick=()=>{touched=true;set(i)};li.append(b);$('sw').append(li)});
const set=i=>{car.c=i;press($$('#sw button'),$$('#sw button')[i]);sync();paint()};
$$('#fin button').forEach((b,i)=>b.onclick=()=>{touched=true;car.gloss=!i;press($$('#fin button'),b);sync();paint()});
$$('#cov button').forEach((b,i)=>b.onclick=()=>{touched=true;car.cov=i;press($$('#cov button'),b);sync();paint()});

/* what's bothering you */
const NEED=[['Stone chips','ppf','p-laferrari.webp','Paint protection film','Clear film takes the hit instead of the paint. Most people start with the bonnet and bumper.','See PPF options'],['Swirl marks in the sun','coating','p-lexus.webp','Polishing, then a coating','Polishing takes the marks out. A coating after it keeps the finish easier to look after.','See polishing and coating'],['Always dusty, hard to wash','coating','p-aston.webp','Ceramic or graphene coating','Dust and water let go of the paint more easily, so washing takes less work.','See coatings'],['Too hot inside','tint','t-tint.webp','Window tinting','The right film cuts heat through the glass. It doesn’t have to be the darkest one.','See tinting'],['Tired of the colour','wrap','p-z4.webp','Wrapping','Change the colour and keep the original paint underneath.','See wrapping']];
const ask=i=>{const [,h,img,t,p,l]=NEED[i];press($$('#need button'),$$('#need button')[i]);$('aimg').src='img/'+img;$('at').textContent=t;$('ap').textContent=p;$('al').textContent=l;$('al').href='#'+h};
NEED.forEach(([n],i)=>{const li=document.createElement('li'),b=document.createElement('button');b.type='button';b.textContent=n;b.onclick=()=>ask(i);li.append(b);$('need').append(li)});ask(0);

/* tint preview */
const T=[['No tint','Everything comes through: light, glare and heat.',0],['Light','Takes the edge off the glare. Easy to see out at night.',.3],['Medium','Clearly darker from outside, with a comfortable view out.',.52],['Dark','The most privacy. Check that it’s allowed before you choose it.',.74]];
const shade=i=>{press($$('#tseg button'),$$('#tseg button')[i]);$('tname').textContent=T[i][0];$('tdesc').textContent=T[i][1];$('win').style.setProperty('--o',T[i][2])};
$$('#tseg button').forEach((b,i)=>b.onclick=()=>shade(i));shade(1);

/* quote */
function draw(){const s=$$('.chips input:checked').map(i=>i.value),m=[$('year').value.trim(),$('car-model').value.trim()].filter(Boolean).join(' '),p=picks();
 const t=['Hi First Wheel, I’d like a quote.','','Car: '+(m||'(tell us the make and model)'),'Services: '+(s.join(', ')||'Not sure yet, please advise'),...(p.length?['','From the car builder:',...p]:[])].join('\n');
 $('msg').textContent=t;$('send').href=wa(t.replace('(tell us the make and model)',''))}
$('f').addEventListener('input',draw);$('f').addEventListener('change',draw);$('f').addEventListener('submit',e=>e.preventDefault());

/* the other cars load only when they are picked */
const script=id=>CARS[id]?Promise.resolve():new Promise((ok,no)=>{const s=document.createElement('script');s.src='car-'+id+'.js';s.onload=ok;s.onerror=no;document.body.append(s)});
const prep=id=>ready[id]||=script(id).then(()=>Promise.all([load(CARS[id].scene),load(CARS[id].paint)])).then(([a,b])=>{
 const x=mk().getContext('2d');x.drawImage(a,0,0,W,H);const y=mk(W,H*3).getContext('2d');y.drawImage(b,0,0,W,H*3);
 return{base:x.getImageData(0,0,W,H).data,maps:y.getImageData(0,0,W,H*3).data,zones:CARS[id].zones||Z,img:a}}).catch(e=>{delete ready[id];throw e});
$$('#which button').forEach(b=>b.onclick=()=>{touched=true;const id=b.dataset.car;who=id;press($$('#which button'),b);$('car').setAttribute('aria-busy',true);
 prep(id).then(r=>{if(who!==id)return;({base,maps,zones}=r);paint()}).catch(()=>{}).finally(()=>$('car').removeAttribute('aria-busy'))});
new ResizeObserver(()=>$('top').style.setProperty('--dashh',$$('.dash')[0].offsetHeight+'px')).observe($$('.dash')[0]);
sync();route(true);
prep('rangerover').then(r=>{
 if(who!=='rangerover')return;({base,maps,zones}=r);shown.getContext('2d').drawImage(r.img,0,0,W,H);
 if(car.c||car.cov||!car.gloss)paint();else setTimeout(()=>{if(!touched)set(1)},calm?0:900);
}).catch(()=>{$$('.dash>div').forEach(d=>d.hidden=true)});
}
