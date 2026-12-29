{
const WHATSAPP='971585734341', $=i=>document.getElementById(i), $$=(s,r=document)=>[...r.querySelectorAll(s)];
let ar=false; const T=s=>ar&&AR[s]||s;
const COLOURS=[['Original',null,'linear-gradient(135deg,#fff 50%,#c9cccd 50%)'],['Orange','#e2560c'],['Black','#121315'],['Racing green','#0f3b2e'],['Deep blue','#123a7a'],['Red','#7a1016'],['Cement grey','#85898c'],['Sand','#b9a67d']];
const FILM=['None','Front','Full front','Whole car'],COAT=['None','Ceramic','Graphene'],ZONES=[null,['bonnet','bumper'],['bonnet','bumper','wing','l1','l2','mir'],'all'];
const NAMES={rangerover:'Range Rover',lamborghini:'Lamborghini',ferrari:'Ferrari'};
const pick={car:'rangerover',c:0,gloss:true,film:0,coat:0,tint:false};

/* the picture: each car file holds the photo plus three maps (where the paint is, its shading, its reflections) */
const cv=$('cv'),small=innerWidth<700,W=cv.width=small?1000:1600,H=cv.height=W*.625,cx=cv.getContext('2d'),calm=matchMedia('(prefers-reduced-motion:reduce)').matches,ready={};
const mk=(h=H)=>Object.assign(document.createElement('canvas'),{width:W,height:h}),img=s=>new Promise((ok,no)=>{const i=new Image;i.onload=()=>ok(i);i.onerror=no;i.src=s});
const file=id=>window.CARS?.[id]?Promise.resolve():new Promise((ok,no)=>{const s=document.createElement('script');s.src='car-'+id+'.js';s.onload=ok;s.onerror=no;document.body.append(s)});
const get=id=>ready[id]||=file(id).then(()=>Promise.all([img(CARS[id].scene),img(CARS[id].paint)])).then(([a,b])=>{const x=mk().getContext('2d'),y=mk(H*3).getContext('2d');x.drawImage(a,0,0,W,H);y.drawImage(b,0,0,W,H*3);return{base:x.getImageData(0,0,W,H).data,maps:y.getImageData(0,0,W,H*3).data,zones:CARS[id].zones}}).catch(e=>{delete ready[id];throw e});
const mask=(z,keys)=>{const x=mk().getContext('2d',{willReadFrequently:true});x.filter='blur(1.300px)';keys.forEach(k=>{x.beginPath();z[k].forEach(([a,b])=>x.lineTo(a*W/1600,b*W/1600));x.fill()});return x.getImageData(0,0,W,H).data};
const make=({base,maps,zones})=>{const im=new ImageData(new Uint8ClampedArray(base),W,H),d=im.data,n=W*H,hex=COLOURS[pick.c][1],g=pick.gloss,c=hex&&[1,3,5].map(i=>parseInt(hex.slice(i,i+2),16)),k=ZONES[pick.film],z=k&&k!=='all'&&mask(zones,k),l=k&&(k==='all'||k.includes('l1'))&&mask(zones,['l1','l2','mir']);
 for(let i=0,p=0;i<n;i++,p+=4){const a=maps[p]/255;
  if(a>.01&&(c||!g)){const s=maps[p+n*4]/255,r=maps[p+n*8],q=Math.pow(s,1.25),add=r*(g?.75:.16)+s*s*s*s*(g?13:9);for(let j=0;j<3;j++)d[p+j]=d[p+j]*(1-a)+((c?c[j]:226)*q+add)*a}
  if(k){let m=z?a*z[p+3]/255:a;if(l)m=Math.max(m,l[p+3]/255);const f=.3+.7*m;d[p]=223+(d[p]-223)*f;d[p+1]=226+(d[p+1]-226)*f;d[p+2]=228+(d[p+2]-228)*f}}
 const o=mk();o.getContext('2d').putImageData(im,0,0);return o};
let shown=null,run=0;
const paint=async()=>{const id=pick.car,me=++run;cv.setAttribute('aria-busy',true);let r;try{r=await get(id)}catch{return}finally{if(me===run)cv.removeAttribute('aria-busy')}
 if(me!==run)return;const next=make(r),old=shown;shown=next;if(!old||calm){cx.drawImage(next,0,0);return}
 const t0=performance.now(),step=t=>{if(me!==run)return;const q=Math.min(1,Math.max(0,(t-t0)/320));cx.globalAlpha=1;cx.drawImage(old,0,0);cx.globalAlpha=q;cx.drawImage(next,0,0);cx.globalAlpha=1;if(q<1)requestAnimationFrame(step)};requestAnimationFrame(step)};

const lines=()=>{const l=[];if(pick.c)l.push(`${T('Wrap')}: ${T(COLOURS[pick.c][0])}${ar?'،':','} ${T(pick.gloss?'Gloss':'Satin').toLowerCase()}`);if(pick.film)l.push(`${T('Protection film')}: ${T(FILM[pick.film]).toLowerCase()}`);if(pick.coat)l.push(`${T('Coating')}: ${T(COAT[pick.coat]).toLowerCase()}`);if(pick.tint)l.push(T('Window tint'));return l};
const text=()=>{const l=lines();$('cname').textContent=T(COLOURS[pick.c][0]);$('sum').textContent=[T(NAMES[pick.car]),l.length?l.join('\n'):T('Nothing added yet')].join('\n');
 $('send').href='https://wa.me/'+WHATSAPP+'?text='+encodeURIComponent([T('Hi First Wheel, I’d like a price for this:'),T(NAMES[pick.car]),...l].join('\n'))};
const group=(els,on)=>els.forEach((b,i)=>b.onclick=()=>{els.forEach(e=>e.setAttribute('aria-pressed',e===b));on(i,b);text();paint()});
COLOURS.forEach(([n,h,s],i)=>{const li=document.createElement('li'),b=document.createElement('button');b.type='button';b.dataset.name=n;b.style.setProperty('--c',s||h);b.setAttribute('aria-pressed',!i);li.append(b);$('sw').append(li)});
group($$('#sw button'),i=>pick.c=i);group($$('#fin button'),i=>pick.gloss=!i);group($$('#cov button'),i=>pick.film=i);group($$('#coat button'),i=>pick.coat=i);group($$('#cars button'),(i,b)=>pick.car=b.dataset.car);
$('tint').onchange=e=>{pick.tint=e.target.checked;text()};

const marked=$$('[data-t]').map(e=>[e,e.textContent]);
const speak=()=>{document.documentElement.lang=ar?'ar':'en';document.documentElement.dir=ar?'rtl':'ltr';marked.forEach(([e,s])=>e.textContent=T(s));$$('#sw button').forEach(b=>{b.title=T(b.dataset.name);b.setAttribute('aria-label',b.title)});$('lang').textContent=ar?'English':'العربية';$('lang').lang=ar?'en':'ar';text()};
$('lang').onclick=()=>{ar=!ar;speak()};
speak();$$('#sw button')[1].click();
}
