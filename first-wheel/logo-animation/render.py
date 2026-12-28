"""First Wheel Car Care logo animation. Usage: python3 render.py outro|intro [--stills]"""
import sys, subprocess, numpy as np, cv2
from multiprocessing import Pool
from scipy.io import wavfile
W,H,FPS,SR=1080,1920,30,48000
MODE=sys.argv[1] if len(sys.argv)>1 else 'outro'
# key times in seconds
T=dict(outro=dict(burst=.95,lock=1.5,text=1.6,gleam=2.35,out=None,end=5.0),
       intro=dict(burst=.5,lock=.95,text=1.0,gleam=1.45,out=2.35,end=2.7))[MODE]
CX,CY=W/2,880.
cv2.setNumThreads(1)
clip=lambda x:np.clip(x,0,1)
def prog(t,a,b): return float(clip((t-a)/(b-a)))
def eout(x,p=4): return 1-(1-x)**p
def smooth(x): return x*x*(3-2*x)

# ---- cut the logo into its separate pieces ----
src=cv2.imread('logo.jpg').astype(np.float32)/255
S=1.2                                   # logo about 840px wide
M=np.float32([[S,0,CX-635*S],[0,S,CY-815*S]])
img=np.clip(cv2.warpAffine(src,M,(W,H),flags=cv2.INTER_LANCZOS4),0,1)
mx=img.max(2); alpha=clip((mx-.06)/.22)
n,lab,st,cen=cv2.connectedComponentsWithStats((mx>.2).astype(np.uint8),connectivity=8)
ids=[i for i in range(1,n) if st[i,4]>60]
ytxt=S*(957-815)+CY
marks=[i for i in ids if cen[i][1]<ytxt and st[i,4]>2000]
letters=[i for i in ids if cen[i][1]>=ytxt]
def layer(idl):
    m=cv2.dilate(np.isin(lab,idl).astype(np.uint8),np.ones((5,5)))
    a=alpha*m; return np.dstack([img*m[...,None],a]).astype(np.float32)
marks.sort(key=lambda i:(cen[i][0]))
yline=S*(1031-815)+CY
L1=layer([i for i in letters if cen[i][1]<yline]); L2=layer([i for i in letters if cen[i][1]>=yline])
def sil(i): m=lab==i; return img[m].std(axis=1).mean()<.08
PIECES=[]
d=np.array([.56,.83])                   # the logo's own diagonal
for i in marks:
    c=np.array(cen[i]); x,y=(c[0]-CX)/S+635,(c[1]-CY)/S+815
    if not sil(i):
        if x>800: v,dl=np.array([.56,-.83])*1000,.12
        elif y<700: v,dl=np.array([-1100,0.]),0.
        else: v,dl=-d*1000,.06
    else: v,dl=((-d*np.array([1,-1])*1000,.03) if x<720 else (-d*1000,.09))
    PIECES.append((layer([i]),v,dl))
MARK=sum(p[0] for p in PIECES); FULL=clip(MARK+L1+L2)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
R=np.hypot(xx-CX,yy-CY); TH=np.arctan2(yy-CY,xx-CX)
ORG=np.float32([.03,.36,1.]); YEL=np.float32([.25,.78,1.]); WHT=np.float32([1,1,1])
rng=np.random.default_rng(4)
N=130; sa=rng.uniform(0,2*np.pi,N); sv=rng.uniform(300,1500,N); sl=rng.uniform(.35,1.0,N); sw=rng.integers(1,4,N); s0=rng.uniform(.2,2.2,N)
K=30; dust=np.c_[rng.uniform(0,W,K),rng.uniform(300,1500,K),rng.uniform(-14,14,K),rng.uniform(-28,-8,K),rng.uniform(1,2.6,K),rng.uniform(0,6,K)]
grain=rng.normal(0,1,(H,W,1)).astype(np.float32)

def wheel(t):
    b=T['burst']
    if t>b+.22: return 0
    g=eout(prog(t,0,b*.55),3); k=prog(t,b,b+.22)
    rad=250*(.82+.18*g)*(1-.16*smooth(prog(t,b*.72,b)))*(1+1.7*eout(k,2)); fade=(1-k)**2
    ang=26*(t/b)**2.1*b
    tail=lambda n,p:(((TH-ang)*n/(2*np.pi))%1)**p
    lit=prog(t,b*.3,b)
    I=np.exp(-((R-rad)/5)**2)*(tail(1,3)*g*1.3+lit*.9)
    I+=.35*np.exp(-np.abs(R-rad)/26)*(tail(1,3)*g+lit*.6)
    inner=np.exp(-((R-rad*.80)/2.5)**2)*(tail(3,4)*g*.6+.25*lit)
    # five twin spokes
    ph=((TH-ang+np.pi/5)%(2*np.pi/5))-np.pi/5; dist=np.abs(np.abs(ph)*R-(9+R*.05))
    sp=np.exp(-(dist/4)**2)*((R>rad*.16)&(R<rad*.79))*g*.65*(1-k)
    hub=np.exp(-((R-rad*.16)/3)**2)*g*.6
    return ((I[...,None]*(ORG+.55*lit*(YEL-ORG))+(inner+sp+hub)[...,None]*np.float32([.85,.88,.95]))*fade*min(1,t/.12+.05)).astype(np.float32)

def shift(l,dx,dy): return cv2.warpAffine(l,np.float32([[1,0,dx],[0,1,dy]]),(W,H),flags=cv2.INTER_LINEAR)
def over(c,l,o=1): return c*(1-l[...,3:]*o)+l[...,:3]*o
def sub(t):
    b,lk,tx=T['burst'],T['lock'],T['text']
    c=np.zeros((H,W,3),np.float32)
    after=prog(t,lk-.1,lk+.9)
    if after: c+=np.exp(-((xx-CX)/520)**2-((yy-CY)/330)**2)[...,None]*ORG*(.075*smooth(after)+.13*np.exp(-max(0,t-lk)*5)*(t>=lk))
    c=c+wheel(t)
    if t>=b:
        if t>=lk+.02: c=over(c,MARK)
        else:
            for l,v,dl in PIECES:
                p=prog(t,b+dl,lk-.12+dl); 
                if p<=0: continue
                e=(1-p)**3; c=over(c,shift(l,v[0]*e,v[1]*e),min(1,p*5))
    if t>tx:
        for l,a,dur in ((L1,tx,.5),(L2,tx+.22,.45)):
            p=eout(prog(t,a,a+dur),3)
            if p<=0: continue
            hw=p*330; m=clip((hw-np.abs(xx-CX))/40+ (p>=1)*2)[...,None]
            c=over(c,shift(l,0,14*(1-p)) if p<1 else l,m)
    # sparks at the lock-up
    s=t-lk+.03
    if 0<s<1:
        sp=np.zeros((H,W,3),np.float32)
        for a,v,li,w,r0 in zip(sa,sv,sl,sw,s0):
            if s>li: continue
            f=lambda q:(CX+np.cos(a)*(120*r0+v*(1-np.exp(-3*q))/3*1.4),CY+np.sin(a)*(60*r0+v*(1-np.exp(-3*q))/3)+420*q*q)
            p0,p1=f(max(0,s-.035)),f(s); q=(1-s/li)
            cv2.line(sp,tuple(int(z*8) for z in p0),tuple(int(z*8) for z in p1),tuple(float(z) for z in (ORG+(YEL-ORG)*q)*q*1.3),int(w),cv2.LINE_AA,3)
        c=c+sp*(1-.75*FULL[...,3:])
    return c

def frame(i):
    t=i/FPS; lk=T['lock']
    n=24 if t<lk+.02 else (6 if t<T['text']+.1 else 1)
    c=sum(sub(max(0,t+(j/n-.5)*.6/FPS)) for j in range(n))/n
    # gloss sweep, only on the logo
    for a,amp in ((T['gleam'],1.),(T['gleam']+1.55,.55)):
        g=prog(t,a,a+.75)
        if 0<g<1 and (T['out'] is None or a<T['out']):
            x=-60+smooth(g)*(W+520); u=xx+(yy-CY)*.62-x+200
            band=np.exp(-(u/42)**2)+.45*np.exp(-((u+105)/14)**2)
            c+=(band[...,None]*FULL[...,3:]*amp*.8)*np.float32([.85,.95,1])
    if t>lk:
        for x0,y0,vx,vy,r,p in dust:
            q=t-lk; z=.16*smooth(prog(q,0,.8))*(.6+.4*np.sin(p+q*2)); 
            d0=np.zeros((13,13),np.float32); cx,cy=int(x0+vx*q),int(y0+vy*q)
            if 8<cx<W-8 and 8<cy<H-8:
                k=np.exp(-((xx[:13,:13]-6)**2+(yy[:13,:13]-6)**2)/(r*r*1.6))[...,None]
                m=1-FULL[cy-6:cy+7,cx-6:cx+7,3:]; c[cy-6:cy+7,cx-6:cx+7]+=k*z*2*YEL*m
    # flash + bloom
    fl=np.exp(-max(0,t-lk)*13)*(t>=lk)
    if fl>.01: c+=(np.exp(-(R/620)**2)*fl*.24)[...,None]*np.float32([.3,.62,1])
    sm=cv2.resize(np.maximum(c-(.8 if t>lk+.5 else .62+.36*max(0,t-lk)),0),(W//4,H//4),interpolation=cv2.INTER_AREA)
    bl=cv2.GaussianBlur(sm,(0,0),7)*.35+cv2.GaussianBlur(sm,(0,0),26)*.35
    c+=cv2.resize(bl,(W,H))*(.45+.9*fl+.7*(t<lk))
    # camera: punch on impact, slow push in
    q=max(0,t-lk); z=1+(.05*np.exp(-q*9) if t>=lk else 0)+.03*prog(t,lk,T['end'])
    sh=9*np.exp(-q*11)*(t>=lk); 
    A=np.float32([[z,0,CX*(1-z)+sh*np.sin(q*95)],[0,z,CY*(1-z)+sh*np.cos(q*80)]])
    if t>=lk: c=cv2.warpAffine(c,A,(W,H),flags=cv2.INTER_CUBIC)
    if T['out']: c=c*(1-smooth(prog(t,T['out'],T['end']-.05)))
    lum=c.max(2,keepdims=True); c=c+grain*.006*(lum>.004)*(lum<.5)
    return (clip(c)*255+.5).astype(np.uint8)

def audio():
    n=int(T['end']*SR); t=np.arange(n)/SR; r=np.random.default_rng(1); b,lk=T['burst'],T['lock']
    def band(x,lo,hi):
        F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(F*np.exp(-(np.maximum(lo-f,0)/lo*3)**2-(np.maximum(f-hi,0)/hi*3)**2),len(x))
    out=np.zeros((n,2))
    # wheel spin-up
    f=45+170*np.clip(t/b,0,1)**2; ph=2*np.pi*np.cumsum(f)/SR; env=np.clip(t/b,0,1)**1.6*np.exp(-np.maximum(t-b,0)*14)
    spin=(np.sin(ph)+.4*np.sin(2*ph)+.2*np.sin(3*ph))*env*.22
    for ch in (0,1):
        nz=r.normal(size=n); hi=band(nz,500,3800); hi/=hi.std()
        out[:,ch]+=spin+hi*env*(.6+.4*np.sin(ph/6+ch))*.07
        w=np.exp(-((t-(b+.22))/.13)**2); out[:,ch]+=hi*w*.16          # whoosh
        c=np.where(t>=lk,np.exp(-(t-lk)*32),0); out[:,ch]+=hi*c*.25  # impact click
        for g,a in ((T['gleam'],1),(T['gleam']+1.55,.5)):
            if T['out'] and g>T['out']: continue
            sh=band(nz,5000,11000); sh/=sh.std(); out[:,ch]+=sh*np.exp(-((t-g-.35-.05*ch)/.16)**2)*.022*a
            for k,fr in enumerate((1568,2349,3136,4699)):
                q=t-g-.12-.07*k; out[:,ch]+=np.where(q>0,np.sin(2*np.pi*fr*q)*np.exp(-q*4.5)*(1-np.exp(-q*300)),0)*.022*a
    q=np.maximum(t-lk,0); on=t>=lk
    boom=np.sin(2*np.pi*(44*q+ 60*(1-np.exp(-q*18))/18*2))*np.exp(-q*3.4)*on*.75
    metal=sum(np.sin(2*np.pi*fr*q)*np.exp(-q*dc)*am for fr,dc,am in ((412,7,.09),(683,8,.07),(1127,10,.05),(1891,13,.03)))*on
    out+=(boom+metal)[:,None]
    end=T['out'] or T['end']-.9; out*=(1-np.clip((t-end)/(T['end']-end),0,1))[:,None]
    out=np.tanh(out*1.2); out*=.84/np.abs(out).max(); wavfile.write(f'/tmp/fw_{MODE}.wav',SR,(out*32767).astype(np.int16))

if __name__=='__main__':
    if '--stills' in sys.argv:
        ts=[float(x) for x in sys.argv[sys.argv.index('--stills')+1].split(',')]
        with Pool(4) as p: fr=p.map(frame,[round(x*FPS) for x in ts])
        cv2.imwrite(sys.argv[-1],np.hstack([cv2.resize(f[350:1430],(480,480),interpolation=cv2.INTER_AREA) for f in fr[:4]]) if len(fr)<=4 else np.vstack([np.hstack([cv2.resize(f[350:1430],(480,480),interpolation=cv2.INTER_AREA) for f in fr[k:k+4]]) for k in range(0,len(fr)-len(fr)%4,4)])); sys.exit()
    audio()
    ff=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -i /tmp/fw_{MODE}.wav -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -preset slow -crf 14 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart first-wheel-{MODE}.mp4'.split(),stdin=subprocess.PIPE)
    with Pool(4) as p:
        for f in p.imap(frame,range(round(T['end']*FPS))): ff.stdin.write(f.tobytes())
    ff.stdin.close(); sys.exit(ff.wait())
