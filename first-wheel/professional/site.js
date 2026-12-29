{
const WHATSAPP='971585734341', $=i=>document.getElementById(i), wa=t=>'https://wa.me/'+WHATSAPP+'?text='+encodeURIComponent(t);
document.querySelectorAll('[data-wa]').forEach(a=>{a.href=wa(a.dataset.wa);a.target='_blank';a.rel='noopener'});
const pages=[...document.querySelectorAll('[data-page]')],nav=$('nav'),menu=$('menu');
// #film, #coating, #tint and #wrap are pages. Everything else is a place on the home page.
const show=first=>{const id=location.hash.slice(1)||'top',p=pages.find(p=>p.dataset.page===id)||pages[0];pages.forEach(x=>x.hidden=x!==p);
 document.title=(p.dataset.title?p.dataset.title+', ':'')+'First Wheel Car Care';nav.querySelectorAll('a').forEach(a=>a.hash==='#'+id?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));
 nav.classList.remove('open');menu.setAttribute('aria-expanded',false);menu.textContent='Menu';const el=p===pages[0]&&id!=='top'&&$(id);if(el)el.scrollIntoView();else if(!first)scrollTo(0,0)};
document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(!a)return;e.preventDefault();if(a.dataset.need){const b=[...document.querySelectorAll('fieldset input')].find(i=>i.value===a.dataset.need);if(b)b.checked=true;draw()}if(location.hash!==a.hash)history.pushState(null,'',a.hash);show()});
addEventListener('popstate',()=>show());addEventListener('hashchange',()=>show());
menu.onclick=()=>{const o=nav.classList.toggle('open');menu.setAttribute('aria-expanded',o);menu.textContent=o?'Close':'Menu'};
function draw(){const n=[...document.querySelectorAll('fieldset input:checked')].map(i=>i.value.toLowerCase().replace('ppf','PPF')),car=[$('yr').value.trim(),$('model').value.trim()].filter(Boolean).join(' ');
 const t=`Hi First Wheel, I have a ${car||'car'} and I’d like a price${n.length?' for '+(n.length>1?n.slice(0,-1).join(', ')+' and '+n.at(-1):n[0]):''}.`;$('msg').textContent=t;$('send').href=wa(t)}
$('f').addEventListener('input',draw);$('f').addEventListener('submit',e=>e.preventDefault());draw();show(true);
}
