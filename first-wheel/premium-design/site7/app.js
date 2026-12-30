{
const d = document, $ = q => d.querySelector(q), $$ = q => [...d.querySelectorAll(q)], calm = matchMedia('(prefers-reduced-motion:reduce)').matches;
const COL = [['white', 'White'], ['black', 'Black'], ['grey', 'Grey'], ['orange', 'Orange'], ['blue', 'Blue'], ['green', 'Green']];
const SV = ['Paint protection film', 'Car wrapping', 'Ceramic or graphene', 'Window tint', 'Polishing', 'Inside the car'];
// what the visitor picked, carried from page to page
let pick = { c: 'white', f: 'gloss', shade: '', s: [] };
try { pick = { ...pick, ...JSON.parse(sessionStorage.getItem('fw') || '{}') }; } catch (e) {}
const keep = () => { try { sessionStorage.setItem('fw', JSON.stringify(pick)); } catch (e) {} };
const load = s => new Promise(r => { const i = new Image; i.onload = i.onerror = () => r(i); i.src = s; });

// opening scene
const H = $('.hero');
if (H) { const f = $('.full'), go = () => H.classList.add('on'); if (calm || f.complete) go(); else { f.onload = go; setTimeout(go, 2500); } }

// bar and menu
const hd = $('header'), mb = $('.mn'), mp = $('.mp'); let py = scrollY, opn = false;
const menu = o => { if (o == opn) return; opn = o; [hd, mp, $('.sh')].forEach(x => x.classList.toggle('op', o)); mb.setAttribute('aria-expanded', o); mb.setAttribute('aria-label', o ? 'Close menu' : 'Menu'); ['main', 'footer'].forEach(q => $(q).inert = o); };
addEventListener('scroll', () => { const y = scrollY; if (opn && Math.abs(y - py) > 40) menu(false); hd.classList.toggle('s', y > 40); if (Math.abs(y - py) > 6) { hd.classList.toggle('up', y > py && y > innerHeight * .7 && !opn); py = y; } }, { passive: true });
hd.addEventListener('focusin', () => hd.classList.remove('up'));
mb.onclick = () => menu(!opn); $('.sh').onclick = () => menu(false);
[mp, hd].forEach(x => x.addEventListener('click', e => { if (e.target.closest('a')) menu(false); }));
addEventListener('keydown', e => { if (e.key == 'Escape' && opn) { menu(false); mb.focus(); } });
const bar = $('.bar'), bs = $('.hero .bs');
if (bs) new IntersectionObserver(x => bar.classList.toggle('off', x[0].isIntersecting || x[0].boundingClientRect.top > 0)).observe(bs); else bar.classList.remove('off');

// price message
let sync = () => {};
if ($('#sv')) {
  const chip = (t, n, v, l) => `<label><input type="${t}" name="${n}" value="${v}">${l || v}</label>`;
  $('#sv').innerHTML = SV.map(s => chip('checkbox', 's', s)).join('');
  $('#cl').innerHTML = COL.map(x => chip('radio', 'c', x[0], x[1])).join('');
  $('#fn').innerHTML = ['Gloss', 'Matte'].map(x => chip('radio', 'f', x.toLowerCase(), x)).join('');
  sync = () => {
    $$('#sv input').forEach(x => x.checked = pick.s.includes(x.value)); $(`#cl [value=${pick.c}]`).checked = $(`#fn [value=${pick.f}]`).checked = true;
    const car = $('#car').value.trim(), w = pick.s.includes(SV[1]); $('#lk').hidden = !w;
    let t = 'Hi First Wheel, can I get a price?\n\nCar: ' + (car || '…') + '\nWork: ' + (pick.s.join(', ') || '…');
    if (w) t += '\nLook: ' + COL.find(x => x[0] == pick.c)[1] + ', ' + pick.f;
    if (pick.s.includes(SV[3]) && pick.shade) t += '\nTint: ' + pick.shade;
    $('#msg').textContent = t; $('.nt').textContent = '';
  };
  $('form').addEventListener('input', () => { pick.s = $$('#sv :checked').map(x => x.value); pick.c = $('#cl :checked').value; pick.f = $('#fn :checked').value; keep(); sync(); });
  $('form').onsubmit = e => e.preventDefault();
  $('#snd').onclick = () => { const n = $('.nt'); if (!$('#car').value.trim()) { n.textContent = 'Add your car first, so we can price it.'; $('#car').focus(); return; } n.textContent = 'Demo: on the live site this opens WhatsApp with your message ready to send.'; };
}
d.addEventListener('click', e => { const a = e.target.closest('[data-s]'); if (a) { pick.s = [a.dataset.s]; keep(); sync(); } });

// colour studio
const st = $('.stage');
if (st) {
  const edge = $('.stage>i'), start = st.dataset.start.split(','); let run = 0, touched = false; if (st.dataset.first) { [pick.c, pick.f] = st.dataset.first.split(','); }
  $('.sw').innerHTML = COL.map(([k, n], i) => `<button data-c="${k}" style="--k:${i}"><span><i></i></span>${n}</button>`).join('');
  const mark = () => { $$('[data-c]').forEach(b => b.setAttribute('aria-pressed', b.dataset.c == pick.c)); $$('[data-f]').forEach(b => b.setAttribute('aria-pressed', b.dataset.f == pick.f)); $('.sw').classList.toggle('mt', pick.f == 'matte'); keep(); sync(); };
  const wrap = async () => {
    mark(); const id = ++run, name = COL.find(x => x[0] == pick.c)[1].toLowerCase(), i = await load(`img/w-${pick.c}-${pick.f}.webp`); if (id != run) return;
    i.alt = `Range Rover in ${name} ${pick.f}`; i.className = 'in'; st.insertBefore(i, edge); const old = $$('.stage img').filter(x => x != i);
    if (calm) { old.forEach(x => x.remove()); return; }
    const o = { duration: 950, easing: 'cubic-bezier(.45,.05,.2,1)', fill: 'both' };
    edge.animate([{ left: '0%', opacity: 0 }, { opacity: 1, offset: .1 }, { opacity: 1, offset: .88 }, { left: '100%', opacity: 0 }], o);
    const a = i.animate([{ clipPath: 'inset(0 100% 0 0)' }, { clipPath: 'inset(0 0 0 0)' }], o); a.onfinish = () => { old.forEach(x => x.remove()); a.cancel(); };
  };
  $('.sw').onclick = e => { const b = e.target.closest('button'); if (b) { touched = true; pick.c = b.dataset.c; wrap(); } };
  $('.fi').onclick = e => { const b = e.target.closest('button'); if (b) { touched = true; pick.f = b.dataset.f; wrap(); } };
  new IntersectionObserver((x, o) => { if (!x[0].isIntersecting) return; o.disconnect(); COL.forEach(([k]) => load(`img/w-${k}-gloss.webp`)); setTimeout(() => { if (!touched) { [pick.c, pick.f] = start; wrap(); } }, 500); }, { threshold: .55 }).observe(st);
  mark();
  // save the look as a picture
  const dg = $('.dl');
  $('.sv2').onclick = async () => {
    const { c, f } = pick, w = 1080, h = 1350, o = d.createElement('canvas'); o.width = w; o.height = h; const g = o.getContext('2d'), [car, mk] = await Promise.all([load(`img/w-${c}-${f}.webp`), load('img/mark.png')]); await d.fonts.load('700 80px Archivo');
    g.fillStyle = '#000'; g.fillRect(0, 0, w, h); const cw = 1190, ch = cw * 1330 / 1800; g.drawImage(car, (w - cw) / 2, 150, cw, ch);
    const n = COL.find(x => x[0] == c)[1]; g.fillStyle = '#f3f1ee'; g.fontStretch = 'expanded'; g.font = '700 92px Archivo'; g.fillText(n, 70, 1130); g.fillStyle = '#ff7a1a'; g.font = '600 46px Archivo'; g.fillText(f == 'matte' ? 'Matte wrap' : 'Gloss wrap', 74, 1196); g.drawImage(mk, 70, 1246, 118, 118 * mk.height / mk.width); g.fillStyle = '#cfccc7'; g.font = '500 32px Archivo'; g.textAlign = 'right'; g.fillText('@firstwheelcarcare', w - 70, 1284);
    const bl = await new Promise(r => o.toBlob(r, 'image/jpeg', .92)), u = URL.createObjectURL(bl), nm = `first-wheel-${c}-${f}.jpg`, fl = new File([bl], nm, { type: 'image/jpeg' });
    dg.innerHTML = `<img src="${u}" alt="Range Rover in ${n.toLowerCase()} ${f}"><p>On a phone, press and hold the picture to save it.</p><div class="bs"><a class="b" download="${nm}" href="${u}">Download</a><button class="b l">Close</button></div>`;
    dg.querySelector('button').onclick = () => dg.close(); let can = false; try { can = navigator.canShare && navigator.canShare({ files: [fl] }); } catch (e) {}
    if (can) { const a = dg.querySelector('a'); a.textContent = 'Share or save'; a.onclick = e => { e.preventDefault(); navigator.share({ files: [fl] }).catch(() => {}); }; } dg.showModal();
  };
  dg.onclick = e => { if (e.target == dg) dg.close(); };
}

// before and after
const cm = $('.cmp');
if (cm) {
  const rg = $('.cmp input'), set = v => { v = Math.max(2, Math.min(98, v)); cm.style.setProperty('--v', v); rg.value = v; $('.tg.f').style.opacity = v < 16 ? 0 : 1; $('.tg.r').style.opacity = v > 84 ? 0 : 1; }; let dr = false;
  const mv = e => { const r = cm.getBoundingClientRect(); set((e.clientX - r.left) / r.width * 100); }; rg.oninput = () => set(+rg.value);
  cm.onpointerdown = e => { dr = true; cm.setPointerCapture(e.pointerId); mv(e); }; cm.onpointermove = e => dr && mv(e); cm.onpointerup = cm.onpointercancel = () => dr = false;
}

// opening panels
const pa = $$('.pn article'), open = a => pa.forEach(x => x.classList.toggle('a', x == a));
pa.forEach(a => { a.onpointerenter = () => open(a); a.onclick = () => open(a); a.addEventListener('focusin', () => open(a)); });

// tint
const tr = $('#tr');
if (tr) {
  const TN = [[8, 'Clear', 'No tint. Full sun and glare, and everyone can see in.'], [34, 'Light', 'Takes the edge off the glare. Still easy to see in.'], [60, 'Medium', 'Easier on the eyes in full sun, with more privacy.'], [84, 'Dark', 'Hard to see in. Much less glare inside.'], [101, 'Very dark', 'Close to black from outside.']];
  const tint = () => { const v = +tr.value, x = TN.find(q => v < q[0]); pick.shade = v < 8 ? '' : x[1]; $('.gl').style.setProperty('--t', Math.pow(v / 100, .8)); $('.sd output').innerHTML = `<b>${x[1]}</b>${x[2]}`; tr.setAttribute('aria-valuetext', x[1]); keep(); sync(); };
  tr.oninput = () => { tr.dataset.t = 1; tint(); }; tint();
  new IntersectionObserver((x, o) => { if (!x[0].isIntersecting) return; o.disconnect(); if (tr.dataset.t) return; if (calm) { tr.value = 56; return tint(); } const t0 = performance.now() + 500; (function f(n) { if (tr.dataset.t) return; const k = Math.min(1, Math.max(0, (n - t0) / 1700)); tr.value = 56 * (1 - (1 - k) ** 3); tint(); k < 1 && requestAnimationFrame(f); })(t0 - 500); }, { threshold: .6 }).observe($('.gl'));
}

// work filter
const wf = $('.wf');
if (wf) wf.onclick = e => { const b = e.target.closest('button'); if (!b) return; wf.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x == b)); const k = b.dataset.k; let n = 0; $$('.jb').forEach(j => { const s = !k || j.dataset.k.split(' ').includes(k); j.hidden = !s; n += s; }); $('.wn').textContent = n + (n == 1 ? ' car' : ' cars'); };
sync();
}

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
