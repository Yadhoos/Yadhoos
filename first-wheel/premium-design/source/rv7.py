"""site6 -> site7: Google reviews panel and reels row on the home page. Everything else is untouched."""
import shutil
shutil.copytree('site6', 'site7', dirs_exist_ok=True)
MAP, IG = 'https://maps.app.goo.gl/Ptutc4Br1jrmBTxX6', 'https://www.instagram.com/firstwheelcarcare/'
h = open('site6/index.html').read()
S = 'M12 1.8l3.1 6.5 7.1.9-5.2 4.9 1.3 7.1L12 17.7l-6.3 3.5 1.3-7.1L1.8 9.2l7.1-.9z'
stars = lambda w: f'<svg class="st5" width="{w}" height="{w * 24 / 137:.0f}" viewBox="0 0 137 24" fill="currentColor" role="img" aria-label="5 out of 5 stars">' + ''.join(f'<path transform="translate({i * 28} 0)" d="{S}"/>' for i in range(5)) + '</svg>'
G = '<svg class="gg" viewBox="0 0 48 48" role="img" aria-label="Google"><path fill="#EA4335" d="M24 9.5c3.54 0 6.71 1.22 9.21 3.6l6.85-6.85C35.9 2.38 30.47 0 24 0 14.62 0 6.51 5.38 2.56 13.22l7.98 6.19C12.43 13.72 17.74 9.5 24 9.5z"/><path fill="#4285F4" d="M46.98 24.55c0-1.57-.15-3.09-.38-4.55H24v9.02h12.94c-.58 2.96-2.26 5.48-4.78 7.18l7.73 6c4.51-4.18 7.09-10.36 7.09-17.65z"/><path fill="#FBBC05" d="M10.53 28.59c-.48-1.45-.76-2.99-.76-4.59s.27-3.14.76-4.59l-7.98-6.19C.92 16.46 0 20.12 0 24c0 3.88.92 7.54 2.56 10.78l7.97-6.19z"/><path fill="#34A853" d="M24 48c6.48 0 11.93-2.13 15.89-5.81l-7.73-6c-2.15 1.45-4.92 2.3-8.16 2.3-6.26 0-11.57-4.22-13.47-9.91l-7.98 6.19C6.51 42.62 14.62 48 24 48z"/></svg>'
IGI = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5.2"/><circle cx="12" cy="12" r="4.1"/><circle cx="17.3" cy="6.7" r="1.1" fill="currentColor" stroke="none"/></svg>'
# the client's real Google reviews we show, word for word; months worked out from the dates Google showed
RV = [('Sreenandana S.', 'Paint protection film, December 2026', 'Excellent ppf work. Neat and clean fitting, professional team, good price. Highly recommended.', 'big'),
      ('Abdulhakeem A.', 'November 2026', 'Excellent service and very professional team! The quality of work was outstanding, and they paid great attention to every detail. Friendly staff, fair pricing, and excellent customer care. Highly recommended for anyone looking for quality car care!', ''),
      ('Shehzad H.', 'December 2026', 'Thank you for the great services', 'brief')]
card = lambda n, d, t, c: f'<li class="{c}"><div class="who"><i aria-hidden="true">{n[0]}</i><p><b>{n}</b><span>{d}</span></p>{G}</div>{stars(98)}<blockquote>{t}</blockquote></li>'
rev = f'<section class="p gr" id="reviews"><div class="pl"><img src="img/studio1.webp" alt="Lamborghini in the First Wheel studio" loading="lazy"><div class="in"><div class="nm">{G}<p><b>First Wheel Car Care</b><span>Street 44, Sharjah</span></p></div><p class="sc"><strong>5.0</strong>{stars(132)}</p><a class="b" href="{MAP}">Read all reviews</a><a class="b l" href="{MAP}">Write a review</a></div></div><div class="ls"><h2>Rated 5.0 on Google</h2><ul>' + ''.join(card(*x) for x in RV) + '</ul></div></section>'
RL = [('lights', 'Lights on in the studio'), ('ppf', 'Fitting clear film by hand'), ('wrap', 'One car, four colours'), ('review', 'What Abdulhakeem said'), ('polish', 'Polishing, before and after'), ('tint', 'Clear glass to dark tint')]
ic = lambda d, x='': f'<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"{x}>{d}</svg>'
reels = f'<section class="rl" id="reels" aria-label="Instagram reels"><div class="hd"><h2>Watch us work</h2><a class="ig" href="{IG}"><img src="img/mark.png" alt=""><span><b>@firstwheelcarcare</b>Follow on Instagram</span>{IGI}</a></div><ul class="rail" tabindex="0" aria-label="Reels. Use the arrow buttons to move.">' + \
    ''.join(f'<li><button aria-label="{t}"><video src="reels/{k}.mp4" poster="reels/{k}.webp" muted playsinline preload="none" tabindex="-1"></video><span class="pg"><i></i></span><span class="sm2">Sample clip</span></button></li>' for k, t in RL) + \
    '</ul><div class="ctl"><p role="status"></p><div><button class="pv" aria-label="Previous reel">' + ic('<path d="M15 5l-7 7 7 7"/>') + '</button><button class="pp" aria-label="Pause">' + ic('<path d="M8.5 5v14M15.5 5v14"/>', ' class="i1"') + ic('<path d="M8 5l11 7-11 7z" fill="currentColor"/>', ' class="i2"') + '</button><button class="nx" aria-label="Next reel">' + ic('<path d="M9 5l7 7-7 7"/>') + '</button></div></div><p class="sm nt2">Sample clips made for this demo. First Wheel’s own reels go here.</p></section>'
a = h.index('<section class="p rv" id="reviews">')
b = h.index('</section>', a) + 10
h = h[:a] + rev + reels + h[b:]
open('site7/index.html', 'w').write(h)
css = """
/* Google reviews */
.gg{width:22px;height:22px;flex:none}.st5{display:block;color:var(--o)}
.gr{display:grid;grid-template-columns:minmax(290px,25vw) 1fr;gap:clamp(28px,4vw,68px);align-items:start;border-top:1px solid var(--ln)}
.pl{position:sticky;top:96px;overflow:hidden;border-radius:var(--r2);background:var(--f1)}.pl>img{aspect-ratio:1.42;object-fit:cover;object-position:50% 62%}.pl .in{padding:22px}.pl .nm{display:flex;gap:13px;align-items:center}.pl .nm b{display:block;font-weight:660;font-size:18px;line-height:1.25}.pl .nm span{color:#b9b5af;font-size:15px}.pl .gg{width:26px;height:26px}.sc{display:flex;align-items:center;gap:16px;margin:20px 0 22px}.sc strong{font-stretch:125%;font-weight:700;font-size:52px;letter-spacing:-.03em;line-height:1}.pl .b{width:100%}.pl .b+.b{margin-top:10px}
.gr h2{margin-bottom:clamp(26px,2.9vw,46px)}.ls ul{display:grid;grid-template-columns:1.55fr 1fr;gap:12px}.ls li{padding:24px;border-radius:var(--r2);background:var(--f1)}.ls .big{grid-column:1/-1;padding:clamp(24px,2.5vw,38px)}.ls .tall{grid-row:span 2}.who{display:flex;align-items:center;gap:13px;margin-bottom:18px}.who i{display:grid;place-items:center;flex:none;width:44px;height:44px;border-radius:50%;background:#2c2c2f;font-style:normal;font-weight:660;font-size:18px}.who p{flex:1;line-height:1.3}.who b{display:block;font-weight:640}.who span{color:#b0aca6;font-size:14px}.ls blockquote{margin-top:14px;font-stretch:100%;font-weight:420;font-size:17px;line-height:1.55;letter-spacing:0;color:#e2dfda}.ls .big blockquote{margin-top:18px;font-stretch:112%;font-weight:600;font-size:clamp(23px,2.35vw,38px);line-height:1.22;letter-spacing:-.015em;color:var(--ink)}
.ls .brief blockquote{font-stretch:108%;font-weight:560;font-size:23px;line-height:1.28;letter-spacing:-.01em;color:var(--ink)}
/* Reels */
.rl{padding:clamp(70px,8vw,130px) 0;overflow:hidden;--h:min(70vh,660px);--w:calc(var(--h)*.5625)}.rl .hd{display:flex;align-items:center;justify-content:space-between;gap:24px;padding:0 var(--g);margin-bottom:clamp(26px,3vw,46px)}.ig{display:flex;align-items:center;gap:13px;padding:10px 18px 10px 10px;border-radius:var(--r1);background:var(--f1);transition:background-color .15s}.ig img{width:44px;height:44px;padding:7px;object-fit:contain;border-radius:50%;background:#000}.ig span{font-size:14px;line-height:1.35;color:#b9b5af}.ig b{display:block;font-weight:640;font-size:16px;color:var(--ink)}.ig svg{margin-left:8px}
.rail{position:relative;display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;padding:0 calc(50% - var(--w)/2)}.rail::-webkit-scrollbar{display:none}.rail:focus-visible{outline-offset:-3px}.rail li{flex:0 0 var(--w);height:var(--h);scroll-snap-align:center}.rail button{position:relative;display:block;width:100%;height:100%;overflow:hidden;border-radius:var(--r2);background:#111;transform:scale(.9);transition:transform .5s var(--e)}.rail video{display:block;width:100%;height:100%;object-fit:cover;filter:brightness(.42);transition:filter .4s;pointer-events:none}.rail .on button{transform:none}.rail .on video{filter:none}.pg{position:absolute;left:14px;right:14px;top:14px;height:3px;border-radius:2px;overflow:hidden;background:rgba(255,255,255,.35);opacity:0;transition:opacity .3s}.on .pg{opacity:1}.pg i{display:block;height:100%;background:#fff;transform:scaleX(0);transform-origin:left}.sm2{position:absolute;left:14px;bottom:14px;padding:4px 10px;border-radius:6px;background:rgba(0,0,0,.72);font-size:13px;font-weight:540;opacity:0;transition:opacity .3s}.on .sm2{opacity:1}
.ctl{display:flex;align-items:center;justify-content:space-between;gap:20px;width:min(100% - 2*var(--g),max(var(--w),330px));margin:20px auto 0}.ctl p{font-weight:620;font-size:17px;line-height:1.3}.ctl div{display:flex;gap:8px;flex:none}.ctl button{display:grid;place-items:center;width:46px;height:46px;border-radius:var(--r1);background:var(--f2);transition:background-color .15s}.ctl button:active{background:#3a3a3d}.ctl .i2,.ctl .z .i1{display:none}.ctl .z .i2{display:block}.nt2{text-align:center;margin-top:20px;padding:0 var(--g)}
@supports(corner-shape:squircle){.pl,.ls li,.rail button,.ig,.ctl button{corner-shape:squircle}}
@media(hover:hover){.ig:hover,.ctl button:hover{background:#2c2c2f}.rail li:not(.on) button:hover video{filter:brightness(.62)}}
@media(max-width:1080px) and (min-width:861px){.ls ul{grid-template-columns:1fr}}
@media(max-width:860px){.gr{display:flex;flex-direction:column;align-items:stretch;gap:0}.ls{display:contents}.gr h2{order:-1}.gr .pl{position:relative;top:0;margin-bottom:12px}.pl>img{aspect-ratio:1.7}.ls ul{display:flex;gap:10px;margin:0 calc(var(--g)*-1);padding:0 var(--g);overflow-x:auto;scroll-snap-type:x mandatory;scroll-padding:0 var(--g);scrollbar-width:none}.ls ul::-webkit-scrollbar{display:none}.ls li,.ls .big{flex:0 0 min(84%,380px);padding:22px;scroll-snap-align:start}.ls .big blockquote{font-size:23px}.ls blockquote{font-size:16px}.rl{--h:min(54svh,500px)}.rl .hd{display:block}.ig{margin-top:20px}.ig svg{margin-left:auto}.ctl p{font-size:16px}}
"""
s = open('site6/style.css').read()
open('site7/style.css', 'w').write(s + css)
js = """
// reels: the one in the middle plays, then hands over to the next
{
  const d = document, sec = d.querySelector('.rl');
  if (sec) {
    const rail = sec.querySelector('.rail'), li = [...rail.children], vid = li.map(x => x.querySelector('video')), bar = li.map(x => x.querySelector('.pg i')), pp = sec.querySelector('.pp'), calm = matchMedia('(prefers-reduced-motion:reduce)').matches;
    let cur = -1, seen = false, stop = calm, raf = 0;
    const go = (i, soft = true) => { i = (i + li.length) % li.length; rail.scrollTo({ left: li[i].offsetLeft - (rail.clientWidth - li[i].offsetWidth) / 2, behavior: soft && !calm ? 'smooth' : 'instant' }); };
    const tick = () => { const v = vid[cur]; bar[cur].style.transform = `scaleX(${v.duration ? v.currentTime / v.duration : 0})`; raf = v.paused ? 0 : requestAnimationFrame(tick); };
    const run = () => { const v = vid[cur]; pp.classList.toggle('z', stop); pp.setAttribute('aria-label', stop ? 'Play' : 'Pause'); if (seen && !stop) { v.play().then(() => { if (!raf) raf = requestAnimationFrame(tick); }).catch(() => {}); } else v.pause(); };
    const set = i => { if (i == cur) return; if (cur >= 0) { vid[cur].pause(); li[cur].classList.remove('on'); } cancelAnimationFrame(raf); raf = 0; cur = i; const v = vid[i]; li[i].classList.add('on'); try { v.currentTime = 0; } catch (e) {} bar[i].style.transform = 'scaleX(0)'; if (seen) [i, i + 1].forEach(k => { if (vid[k] && vid[k].preload == 'none') vid[k].preload = 'auto'; }); sec.querySelector('.ctl p').textContent = li[i].firstChild.getAttribute('aria-label'); run(); };
    const near = () => { const m = rail.scrollLeft + rail.clientWidth / 2; let b = 0, q = 1e9; li.forEach((x, i) => { const k = Math.abs(x.offsetLeft + x.offsetWidth / 2 - m); if (k < q) { q = k; b = i; } }); return b; };
    let t = 0; rail.addEventListener('scroll', () => { clearTimeout(t); t = setTimeout(() => set(near()), 90); }, { passive: true });
    vid.forEach((v, i) => { v.onended = () => { if (i == cur && !stop) go(i + 1); }; li[i].firstChild.onclick = () => { if (i == cur) { stop = !stop; run(); } else go(i); }; });
    sec.querySelector('.pv').onclick = () => go(cur - 1); sec.querySelector('.nx').onclick = () => go(cur + 1); pp.onclick = () => { stop = !stop; run(); };
    rail.addEventListener('keydown', e => { const k = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (k) { e.preventDefault(); go(cur + k); } });
    addEventListener('resize', () => go(cur, false)); go(2, false); set(2);
    new IntersectionObserver(x => { seen = x[0].isIntersecting; run(); }, { threshold: .45 }).observe(rail);
  }
}
"""
open('site7/app.js', 'w').write(open('site6/app.js').read() + js)
print('built')
