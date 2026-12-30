"""Same five pages, new elements. HTML is copied untouched; only style.css and the colour wipe change."""
import re
import shutil
shutil.copytree('site5', 'site6', dirs_exist_ok=True)
s = open('site5/style.css').read()
a = s.index('/* First Wheel elements')
b = s.index('.ml li a[aria-current]', a)
s = s[:a] + s[b:]


def cut(old, new=''):
    global s
    assert s.count(old) >= 1, old[:80]
    s = s.replace(old, new)


# slants and stripes that live outside the old element layer
cut('.ml li a[aria-current]{color:#fff}.ml li a[aria-current]:before{transform:skewX(-14deg)}@media(hover:hover){.ml li a:hover{color:#fff;transform:translateX(12px)}.ml li a:hover:before{transform:skewX(-14deg)}}')
cut('.ml li a:before{content:"";position:absolute;left:-20px;width:4px;height:22px;background:var(--o);transform:skewX(-14deg) scaleY(0);transition:transform .3s var(--e)}.ml li a.a{color:#fff;transform:translateX(12px)}.ml li a.a:before{transform:skewX(-14deg)}')
cut('.ml li a:before{left:-14px}')
i = s.index('.mi{position:absolute'); j = s.index('.sh{position:fixed', i)
s = s[:i] + s[j:]
cut('.mi{left:44%}')
cut('.mp.op{visibility:visible;clip-path:polygon(0 0,100% 0,calc(100% - 107px) 100%,0 100%);transition-delay:0s}', '.mp.op{visibility:visible;clip-path:inset(0 round var(--r2));transition-delay:0s}')
cut('clip-path:polygon(0 0,100% 0,100% 0,0 0);transition:clip-path', 'clip-path:inset(0 0 100% 0 round var(--r2));transition:clip-path')
cut('opacity:0;transform:skewX(-14deg)}\n.sw{', 'opacity:0}\n.sw{')
i = s.index('.cta{position:relative'); j = s.index('.wf{display:flex', i)
s = s[:i] + s[j:]
i = s.index('.wf button{position:relative'); j = s.index('.wn{margin-left', i)
s = s[:i] + s[j:]
cut(';clip-path:polygon(0 0,100% 0,calc(100% - 90px) 100%,0 100%)}.jb:nth-child(even) .im1{clip-path:polygon(90px 0,100% 0,100% 100%,0 100%)}', '}')
cut('background:repeating-linear-gradient(104deg,#111112 0 26px,#161617 26px 52px)', 'background:#141415')
cut(';clip-path:polygon(0 0,100% 0,calc(100% - 100px) 100%,0 100%)}', '}')
cut('.cta{display:block;padding:50px var(--g)}.cta:before{inset:0 -60px;transform:none}.cta h2{padding:0;margin-bottom:22px}')
cut('.im1,.jb:nth-child(even) .im1{clip-path:none;margin:0 calc(var(--g)*-1) 18px}', '.im1{margin-bottom:18px}')
cut('.vi img{clip-path:none;min-height:0;', '.vi img{min-height:0;')

s += """
/* Elements. Two corner sizes: --r1 for anything you press or type in, --r2 for photos and panels. One flat colour per state. */
:root{--r1:8px;--r2:16px;--o2:#ff9042;--o3:#e8640a;--f1:#161617;--f2:#1f1f21;--b1:rgba(255,255,255,.22);--b2:rgba(255,255,255,.55)}
@supports(corner-shape:squircle){:root{--r1:12px;--r2:24px}.b,.sw span,.fi,.fi button,.fi:after,.cp label,.wf button,.kn,.tg,.mp,.ml a,.pn article,.row img,.im1,.vi img,.vs img,.two2 img,.cmp,.ph,.ph .t img,.dl,.dl img,.cta,.bar a,.pr input[type=text]{corner-shape:squircle}}
:focus-visible{outline:2px solid #fff;outline-offset:3px}
.b{min-height:54px;padding:0 26px;border-radius:var(--r1);background:var(--o);color:#000;font-stretch:104%;font-weight:640;transition:background-color .15s,box-shadow .15s,color .15s}.b.l{background:transparent;color:var(--ink);box-shadow:inset 0 0 0 1px var(--b2)}.b:active{transform:none;background:var(--o3)}.b.l:active{background:rgba(255,255,255,.16)}header .b{min-height:44px;padding:0 20px}
.sw{gap:10px;margin-top:32px}.sw button{gap:10px;padding:0;font-size:14px;transition:color .15s}.sw span,.mt span{width:100%;max-width:60px;height:auto;aspect-ratio:1;border-radius:var(--r1);overflow:hidden;background:none;box-shadow:none;outline:2px solid transparent;outline-offset:3px;transition:outline-color .15s}.sw i{display:block;width:100%;height:100%;background:url(img/paint.webp) calc(var(--k)*20%) 0/600% 200%}.sw.mt i{background-position:calc(var(--k)*20%) 100%}.sw [aria-pressed=true] span{box-shadow:none;outline-color:#fff}
.fi{position:relative;isolation:isolate;margin:24px 0 24px;padding:4px;border-radius:var(--r1);background:var(--f1);box-shadow:none}.fi:after{content:"";position:absolute;z-index:-1;inset:4px 50% 4px 4px;border-radius:calc(var(--r1) - 3px);background:var(--ink);transition:left .3s var(--e),right .3s var(--e)}.fi:has([data-f=matte][aria-pressed=true]):after{left:50%;right:4px}.fi button{min-height:46px;border-radius:calc(var(--r1) - 3px);color:#c4c0ba}.fi [aria-pressed=true]{background:none;color:#000}
.stage i{width:2px;background:#fff}
.cmp{border-radius:var(--r2)}.cmp:before{width:2px;margin-left:-1px;background:#fff}.kn{width:44px;height:56px;margin:-28px -22px;border-radius:var(--r1);background:#fff}.kn i{display:none}.kn svg{width:24px;height:24px}.cmp:has(input:focus-visible) .kn{outline-color:var(--o)}.tg{bottom:16px;padding:6px 12px;border-radius:calc(var(--r1) - 2px);background:rgba(0,0,0,.78);font-weight:560}.tg.f{left:16px}.tg.r{right:16px}
.sd input{height:48px}.sd input::-webkit-slider-runnable-track{height:10px;border-radius:5px;background:linear-gradient(90deg,#dfe6e8,#59605f 52%,#0c0d0d);box-shadow:0 0 0 1px var(--b1)}.sd input::-moz-range-track{height:10px;border-radius:5px;background:linear-gradient(90deg,#dfe6e8,#59605f 52%,#0c0d0d);box-shadow:0 0 0 1px var(--b1)}.sd input::-webkit-slider-thumb{width:28px;height:28px;margin-top:-9px;border-radius:50%;background:#fff;box-shadow:0 0 0 4px #000}.sd input::-moz-range-thumb{width:28px;height:28px;border-radius:50%;background:#fff;box-shadow:0 0 0 4px #000}.sd input:focus-visible::-webkit-slider-thumb{box-shadow:0 0 0 4px #000,0 0 0 6px var(--o)}.sd input:focus-visible::-moz-range-thumb{box-shadow:0 0 0 4px #000,0 0 0 6px var(--o)}
.go{min-height:44px;border:0;font-weight:620;text-decoration:underline;text-decoration-color:var(--o);text-decoration-thickness:2px;text-underline-offset:7px;transition:text-decoration-color .15s}
.pr input[type=text]{height:60px;padding:0 18px;border:1px solid #77736e;border-radius:var(--r1);background:#000;font-size:18px;transition:border-color .15s}.pr input[type=text]:focus{outline:2px solid #fff;outline-offset:-1px;border-color:#fff}
.cp,.wf{gap:10px}.wf{display:flex;flex-wrap:wrap;align-items:center;margin-bottom:46px;padding:0}.cp label,.wf button{min-height:48px;padding:0 18px;border-radius:var(--r1);background:var(--f2);box-shadow:none;font-weight:560;transition:background-color .15s,color .15s}.cp label:has(:checked),.wf [aria-pressed=true]{background:var(--ink);color:#000}.cp label:has([type=checkbox]){gap:11px;padding-left:15px}.cp label:has([type=checkbox]):before{content:"";flex:none;width:18px;height:18px;border-radius:4px;box-shadow:inset 0 0 0 1.5px #a5a19b}.cp label:has([type=checkbox]:checked):before{box-shadow:none;background:#000 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 18 18' fill='none' stroke='%23fff' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M4.5 9.4l3 3 6-6.6'/%3E%3C/svg%3E") center/18px}
.ph{border-radius:var(--r2)}.ph .t img{border-radius:var(--r1)}.ph .m p{border-radius:12px 4px 12px 12px}.dl{border-radius:var(--r2)}.dl img{border-radius:var(--r1)}
.mp{top:10px;left:max(10px,calc(var(--g) - 22px));width:min(360px,calc(100vw - 20px));height:auto;background:#161617;border-radius:var(--r2)}.ml{width:100%;padding:76px 12px 12px}.ml li a{min-height:50px;padding:0 14px;border-radius:var(--r1);font-stretch:112%;font-weight:600;font-size:20px;color:#c4c0ba;transition:background-color .15s,color .15s}.ml li a[aria-current]{background:rgba(255,255,255,.09);color:#fff}
.pn{gap:12px}.pn article{border-radius:var(--r2)}.row,.row div{gap:12px}.row img,.im1,.vs img,.two2 img{border-radius:var(--r2)}.vs img{-webkit-mask-image:none;mask-image:none}.vi img{border-radius:0 var(--r2) var(--r2) 0}
.cta{display:flex;align-items:center;justify-content:space-between;gap:30px;margin:0 var(--g);padding:clamp(34px,4.6vw,72px) clamp(24px,4.6vw,72px);border-radius:var(--r2);background:var(--o);color:#000}.cta h2{font-size:clamp(28px,3.4vw,56px)}.cta .b{flex:none;background:#000;color:#fff}.cta .b:active{background:#2c2c2e}
@media(hover:hover){.b:hover{background:var(--o2)}.b.l:hover{background:rgba(255,255,255,.1);color:var(--ink);box-shadow:inset 0 0 0 1px #fff}.cta .b:hover{background:#232325}.sw button:hover span{outline-color:rgba(255,255,255,.45)}.sw [aria-pressed=true]:hover span{outline-color:#fff}.fi button:hover{color:#fff}.fi [aria-pressed=true]:hover{color:#000}.cp label:hover,.wf button:hover{background:#2c2c2f;box-shadow:none}.cp label:has(:checked):hover,.wf [aria-pressed=true]:hover{background:#fff}.go:hover{color:var(--ink);text-decoration-color:var(--ink)}.ml li a:hover{background:rgba(255,255,255,.09);color:#fff}.pr input[type=text]:hover{border-color:#b5b0a9}}
@media(max-width:860px){header .b{min-height:40px;padding:0 15px}.bs .b{flex-basis:100%}.sw{gap:9px;margin-top:16px}.sw span,.mt span{max-width:none}.cmp{border-radius:0}.kn{width:40px;height:52px;margin:-26px -20px}.mp{left:10px;width:calc(100vw - 20px);height:auto}.ml{padding:68px 10px 10px}.ml li a{font-size:19px}.pn{margin:0}.pn article{margin-bottom:10px}.pn .tx{padding:0 20px 18px}.row{margin:0}.row div{gap:10px;margin-top:10px}.two2 img{width:100%;margin:0 0 28px}.vi img{border-radius:0}.cta{display:block;padding:32px 24px 26px}.cta h2{margin-bottom:22px}.cta .b{width:100%}body{padding-bottom:70px}.bar{height:70px;gap:8px;padding:8px 10px;background:#000;border-top:1px solid #2a2a2c}.bar a{border-radius:var(--r1)}.bar a:first-child{order:0}.bar a+a{background:#fff}}
"""
for bad in ('skew', 'polygon(', '104deg', '#ff9440'):
    assert bad not in s, (bad, s[max(0, s.index(bad) - 120):s.index(bad) + 40])
open('site6/style.css', 'w').write(s)
j = open('site5/app.js').read()
o1 = "[{ clipPath: 'polygon(0 0,-10% 0,-34% 100%,0 100%)' }, { clipPath: 'polygon(0 0,134% 0,110% 100%,0 100%)' }]"
o2 = "[{ left: '-12%', opacity: 0 }, { opacity: 1, offset: .12 }, { opacity: 1, offset: .88 }, { left: '112%', opacity: 0 }]"
assert j.count(o1) == 1 and j.count(o2) == 1
j = j.replace(o1, "[{ clipPath: 'inset(0 100% 0 0)' }, { clipPath: 'inset(0 0 0 0)' }]").replace(o2, "[{ left: '0%', opacity: 0 }, { opacity: 1, offset: .1 }, { opacity: 1, offset: .88 }, { left: '100%', opacity: 0 }]")
open('site6/app.js', 'w').write(j)
print('built')
