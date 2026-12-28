"""First Wheel outros. python3 outros.py foam|headlights|lights|logo|simple [K]   (lights = no car, logo = glow behind the logo only, simple = shorter, no floor or sparkle)   K=2 -> 4K master + 1080 copy, K=.5 -> quick preview
   python3 outros.py foam .5 --stills 0.2,0.5 out.png"""
import sys, subprocess, numpy as np, cv2
from multiprocessing import Pool
from scipy.interpolate import splprep,splev
from scipy.io import wavfile
MODE=sys.argv[1]; K=float(sys.argv[2]) if len(sys.argv)>2 else 2.
FPS,SR=30,48000; W,H=int(1080*K),int(1920*K); END=5.0; CX,CY=540.,880.
cv2.setNumThreads(1); f32=np.float32
yy,xx=np.mgrid[0:H,0:W].astype(f32)/f32(K)            # everything is in 1080x1920 units
hy,hx=np.mgrid[0:960,0:540].astype(f32)*2+1           # half-res grid for soft light
up=lambda a:cv2.resize(a.astype(f32),(W,H),interpolation=cv2.INTER_LINEAR if K<=.5 else cv2.INTER_CUBIC)
ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((np.asarray(x)-a)/(b-a),0,1))
eo=lambda x,p=3:1-(1-np.clip(x,0,1))**p
def G(i,s,sy=None):
    s=s*K; sy=s if sy is None else sy*K; f=max(1,min(16,int(min(s,sy)/2.5)))
    if f==1: return cv2.GaussianBlur(i,(0,0),sigmaX=max(s,.3),sigmaY=max(sy,.3))
    a=cv2.resize(i,(W//f,H//f),interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(a,(0,0),sigmaX=s/f,sigmaY=sy/f),(W,H),interpolation=cv2.INTER_LINEAR)
def noise(s,seed):
    n=np.random.default_rng(seed).normal(size=(480,270)); q=np.exp(-2*(np.pi*s/4)**2*(np.fft.fftfreq(480)[:,None]**2+np.fft.fftfreq(270)[None]**2)); n=np.fft.ifft2(np.fft.fft2(n)*q).real; return up(n/n.std())
G0=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
WARM,GOLD,COOL=f32([.03,.36,1.]),f32([.25,.78,1.]),f32([1,.94,.87])
N1,N2,N3=noise(46,1),noise(14,2),noise(90,3)
DITH=(np.random.default_rng(0).random((H,W,1)).astype(f32)-.5)/255*1.6

# ---- logo rebuilt with clean edges at any size ----
s8=cv2.fastNlMeansDenoisingColored(cv2.imread('logo.jpg'),None,2,4,5,15); src=s8.astype(f32)/255
mx=src.max(2); lm=G0(cv2.dilate(mx,np.ones((9,9))),2); r=mx/np.maximum(lm,.2); lev=np.maximum(r,mx/.7)*(lm>.25)
ins=((lev>.86)&(mx>.3)).astype(f32); col=src.copy(); num,den=src*ins[...,None],ins.copy()
for s in (1,2.5,6): 
    n_,d_=G0(num,s),G0(den,s); q=np.clip(d_*30,0,1)[...,None]; est=n_/np.maximum(d_,1e-4)[...,None]
    if s==1: fill=est*q; wt=q
    else: fill=fill+est*q*(1-wt); wt=wt+q*(1-wt)
col=np.where(ins[...,None]>0,src,fill)
S=1.2*K; M=f32([[S,0,(CX-635*1.2)*K],[0,S,(CY-815*1.2)*K]])
up_=lambda a:cv2.warpAffine(a.astype(f32),M,(W,H),flags=cv2.INTER_CUBIC)
le=cv2.GaussianBlur(up_(np.clip(lev,0,1)),(0,0),max(.3,.45*S)); d=min(.45,.38/S+.03)
A=ss(.5-d,.5+d,le).astype(f32)[...,None]; C=np.clip(up_(col),0,1); L=C*A
LA=G(A[...,0],11); LB=G(L,12)

def bloom(c,th=.8,k=.4):
    b=np.maximum(c-th,0); return c+k*(G(b,8)+G(b,34)+G(b,95)*1.3)
def gleam(c,t,t0,dur=.8,amp=.85):
    g=(t-t0)/dur
    if not 0<g<1: return c
    u=xx+(yy-CY)*.62-(-90+float(ss(0,1,g))*1500)+170
    return c+(np.exp(-(u/46)**2)+.4*np.exp(-((u+110)/14)**2))[...,None]*A*amp*f32([.9,.96,1])
def star(c,x,y,k,r=1.):
    if k<=.01: return c
    x0,x1=int(max(0,(x-260)*K)),int(min(W,(x+260)*K)); y0,y1=int((y-260)*K),int((y+260)*K)
    X,Y=np.abs(xx[y0:y1,x0:x1]-x),np.abs(yy[y0:y1,x0:x1]-y); rr=X+Y
    v=np.exp(-Y/2.2-X/(55*r))+np.exp(-X/2.2-Y/(75*r))+.8*np.exp(-(X*X+Y*Y)/90)+.18*np.exp(-np.hypot(X,Y)/38)
    c[y0:y1,x0:x1]+=(v*k*ss(255,150,np.maximum(X,Y)))[...,None]*f32([.92,.97,1]); return c
def finish(c,z=1.,dx=0,dy=0,fade=1.):
    if z!=1 or dx or dy: c=cv2.warpAffine(c.astype(f32),f32([[z,0,(CX*(1-z)+dx)*K],[0,z,(CY*(1-z)+dy)*K]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    # soft shoulder so highlights never clip harshly
    c=np.where(c>.85,.85+.15*(1-np.exp(-(c-.85)/.15)),c)*fade
    return (np.clip(c+DITH*(c.max(2,keepdims=True)>.002),0,1)*255+.5).astype(np.uint8)
def lines(P0,P1,v,w):
    s=np.zeros((H,W),np.uint8); a=np.int32(np.asarray(P0)*K*8); b=np.int32(np.asarray(P1)*K*8)
    for p,q,k,ww in zip(a,b,v,w):
        if k>.02: cv2.line(s,(int(p[0]),int(p[1])),(int(q[0]),int(q[1])),int(min(1,k)*255),max(1,int(round(ww*K))),cv2.LINE_AA,3)
    return s.astype(f32)/255
glow=lambda k:(up(np.exp(-((hx-CX)/560)**2-((hy-CY)/360)**2))*k)[...,None]*WARM

# =============================== A: FOAM WASH ===============================
if MODE=='foam':
    g=np.random.default_rng(11); T0,T1=1.12,2.12; SH=2.45
    bl=lambda x,y:1.05-((x-CX)/545)**2-((y-(CY+45))/345)**2
    nat=lambda F,x,y:F[np.clip((y*K).astype(int),0,H-1),np.clip((x*K).astype(int),0,W-1)]
    PF=[]
    for n,a,b,th,z in ((900,36,80,.30,0),(1000,16,38,.16,26),(2600,6,14,.04,22)):
        x,y,q=g.uniform(-30,1110,n),g.uniform(440,1400,n),a+(b-a)*g.random(n)**1.5
        v=bl(x,y)+.11*nat(N1,x,y)+.07*nat(N2,x,y); k=v>th
        PF.append(np.c_[x,y,q,z*np.clip((v-th+.05)*3,0,1)][k])
    PF=np.vstack(PF); n=len(PF); px,py,pq,pz=PF.T
    cen=[(300,770,.02),(800,850,.16),(510,1060,.28)]
    born=np.min([tc+np.hypot(px-x,py-y)/1050 for x,y,tc in cen],0)+g.uniform(0,.07,n)
    front=lambda t:-640+1330*ss(-.35,1.12,(t-T0)/(T1-T0))
    U=lambda x,y:(x-CX)+(y-CY)*.35
    tt=np.linspace(T0-.2,T1+.3,600); ff=front(tt)
    die=np.interp(U(px,py)+g.normal(0,26,n)-10,ff,tt)
    va=np.radians(g.uniform(115,215,n)); vs=g.uniform(250,1000,n); vx,vy=np.cos(va)*vs,np.sin(va)*vs*.7
    HIT=lambda t:(CX+front(t)-.35*(130*np.sin((t-T0)*17)+25),CY+25+130*np.sin((t-T0)*17))
    # micro bubbles
    mb=np.zeros((H,W),f32)
    for _ in range(26000):
        q=(1.6+4.2*g.random()**2)*K; x,y=g.uniform(0,W),g.uniform(420*K,1420*K); y0,x0=int(max(0,y-q)),int(max(0,x-q)); y1,x1=int(y+q+2),int(min(W,x+q+2))
        if x1<=x0: continue
        Y,X=np.ogrid[y0:y1,x0:x1]; mb[y0:y1,x0:x1]=np.maximum(mb[y0:y1,x0:x1],np.sqrt(np.clip(q*q-(X-x)**2-(Y-y)**2,0,None))/K)
    def foam(c,t):
        gr=eo((t-born)/.2,3)*(1+.10*np.sin(np.clip((t-born)/.3,0,1)*np.pi)); s=np.maximum(t-die,0); sc=gr*np.clip(1-s/.30,0,1)**.7
        X=px+vx*s; Y=py+vy*s+900*s*s+16*np.clip(t-.6,0,.6)*(py/CY)**2; Q=pq*sc; idx=np.where((Q>1)&(t>born))[0]
        if not len(idx): return c
        h=np.zeros((H,W),f32)
        for i in idx:
            q=Q[i]; y0,y1,x0,x1=int(max(0,(Y[i]-q)*K)),int(min(H,(Y[i]+q)*K+2)),int(max(0,(X[i]-q)*K)),int(min(W,(X[i]+q)*K+2))
            if y1<=y0 or x1<=x0: continue
            e=q*q-(xx[y0:y1,x0:x1]-f32(X[i]))**2-(yy[y0:y1,x0:x1]-f32(Y[i]))**2; e=np.sqrt(np.maximum(e,0))
            R=h[y0:y1,x0:x1]; np.maximum(R,np.where(e>0,e*.8+f32(pz[i]*sc[i]),0),out=R)
        m=G(np.clip(h/4,0,1),.8)[...,None]; hs=G(h,3.3)+.24*G(mb,.7)
        gx=cv2.Sobel(hs,cv2.CV_32F,1,0,scale=K/8); gy=cv2.Sobel(hs,cv2.CV_32F,0,1,scale=K/8); nz=1/np.sqrt(gx*gx+gy*gy+1)
        li=np.clip((gx*.35+gy*.65+.75)*nz,0,1.15); ao=np.clip(1+(h-G(h,17))/62,.55,1.08); sp=np.clip((gx*.4+gy*.55+.72)*nz,0,1)**30
        v=(.55+.45*li)*ao+.16*sp; e=.9*float(ss(.35,.9,t)); a=(LA*e)[...,None]
        # logo colour glows faintly through the foam
        col=v[...,None]*f32([1.03,.99,.965]); col=col*(1-.36*a)+LB*.36*e
        c=c*(1-.6*G(m[...,0],16)[...,None]); return c*(1-m)+np.clip(col,0,1.03)*m
    # flying foam flecks at each splat
    nf=260; fa=g.uniform(0,2*np.pi,nf); fv=g.uniform(250,1500,nf); fc=g.integers(0,3,nf); fl=g.uniform(.25,.6,nf); fw=g.uniform(2,9,nf)
    # water drops left on the logo
    nd=1500; dx=g.normal(CX,250,nd); dy=g.normal(CY+20,150,nd); dq=2.4+13*g.random(nd)**4
    keep=[]; 
    for i in np.argsort(-dq):
        if not(40<dx[i]<1040 and 590<dy[i]<1290): continue
        if 1020<dy[i]+dq[i] and dy[i]-dq[i]<1205 and 250<dx[i]<830: continue
        if keep and (np.hypot(dx[keep]-dx[i],dy[keep]-dy[i])<dq[keep]+dq[i]+1.5).any(): continue
        keep.append(i)
    dx,dy,dq=dx[keep],dy[keep],dq[keep]; nd=len(dx)
    db=np.interp(U(dx,dy)+70,ff,tt)+g.uniform(0,.18,nd); run=(dq>8)&(g.random(nd)<.45); rs=db+g.uniform(.05,.5,nd)
    # the shine wipes the drops away as it passes
    gt=np.linspace(0,1,400); gp=-90+ss(0,1,gt)*1500-170; dd=np.interp(dx+(dy-CY)*.62,gp,SH+gt*.8)+g.uniform(0,.05,nd)
    Y0,Y1=int(560*K),int(1420*K)
    def drops(c,t):
        s=eo((t-db)/.12)*(1-ss(0,.12,t-dd)); s=np.where(t>db,s,0); q=dq*s; k=np.where(run,np.maximum(t-rs,0),0); Y=dy+260*k*k+22*np.abs(np.sin(k*9))*k; q=q*np.where(run&(np.abs(dx-CX)<300)&(dy<1010),ss(1016,975,Y),1); X=dx+2.5*np.sin(k*14)
        idx=np.where(q>.9)[0]
        if not len(idx): return c
        h=np.zeros((H,W),f32)
        for i in idx:
            r_=q[i]; st=1.08+min(.6,k[i]*1.2); y0,y1,x0,x1=int((Y[i]-r_*st)*K)-1,int((Y[i]+r_*st)*K)+2,int((X[i]-r_)*K)-1,int((X[i]+r_)*K)+2
            if y1>=Y1 or x0<0 or x1>=W: continue
            e=1-((xx[y0:y1,x0:x1]-X[i])**2+((yy[y0:y1,x0:x1]-Y[i])/st)**2)/(r_*r_); R=h[y0:y1,x0:x1]; np.maximum(R,(np.sqrt(np.maximum(e,0))*r_).astype(f32),out=R)
        h=h[Y0:Y1]; hs=cv2.GaussianBlur(h,(0,0),max(.4,.8*K)); gx=cv2.Sobel(hs,cv2.CV_32F,1,0,scale=K/8); gy=cv2.Sobel(hs,cv2.CV_32F,0,1,scale=K/8); nz=1/np.sqrt(gx*gx+gy*gy+1)
        m=np.clip(h*1.3,0,1)[...,None]; cc=c[Y0:Y1].astype(f32)
        ref=cv2.remap(cc,(xx[Y0:Y1]-gx*nz*13)*K,(yy[Y0:Y1]-gy*nz*13)*K-Y0,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        sp=np.clip((gx*.55+gy*.65+.52)*nz,0,1)**24; rim=np.clip((-gx*.5-gy*.7)*nz,0,1)**2
        c[Y0:Y1]=cc*(1-m)+(ref*(.66+.46*nz[...,None])+sp[...,None]*1.05+rim[...,None]*f32([.30,.27,.25]))*m; return c
    # jet streaks and splash
    ns=1700; jp,jw,js,jl,jk=g.random(ns),g.normal(0,1,ns),g.uniform(4.5,7.5,ns),g.uniform(.03,.10,ns),g.uniform(.35,1,ns)
    nq=2600; qb=g.uniform(T0-.03,T1+.02,nq); qa=np.radians(g.uniform(95,330,nq)); qv=150+1150*g.random(nq)**1.7; ql=g.uniform(.15,.5,nq); qw=g.uniform(1.2,4.8,nq); qh=np.array([HIT(b) for b in qb])
    def jet(c,t):
        on=float(ss(T0-.10,T0-.02,t)*ss(T1+.12,T1+.02,t)); s=t-qb; k=(s>0)&(s<ql)
        if k.any():
            f=lambda q:np.c_[qh[k,0]+np.cos(qa[k])*qv[k]*q,qh[k,1]+np.sin(qa[k])*qv[k]*.8*q+1100*q*q]
            sl=lines(f(np.maximum(s[k]-.016,0)),f(s[k]),(1-s[k]/ql[k])**.6,qw[k]); c=c+((sl*.8+G(sl,6)*.3)[...,None])*COOL
        if on<=0: return c
        ox,oy=1230.,150.; x,y=HIT(t); dv=np.array([x-ox,y-oy]); ln=np.hypot(*dv); dv/=ln; nv=np.array([-dv[1],dv[0]])
        p=(jp+t*js)%1; wd=lambda p:(7+52*p**1.3); a=np.c_[ox+dv[0]*ln*p+nv[0]*jw*wd(p)*.5,oy+dv[1]*ln*p+nv[1]*jw*wd(p)*.5]; p2=np.minimum(p+jl,1.03); b=np.c_[ox+dv[0]*ln*p2+nv[0]*jw*wd(p2)*.5,oy+dv[1]*ln*p2+nv[1]*jw*wd(p2)*.5]
        sl=lines(a,b,jk,1+1.6*g_w); al=(hx-ox)*dv[0]+(hy-oy)*dv[1]; ac=(hx-ox)*nv[0]+(hy-oy)*nv[1]; pr=np.clip(al/ln,0,1)
        core=np.exp(-(ac/(5+30*pr**1.3))**2)*(al<ln)*(.80-.25*pr)
        sh=lambda F,vx_,vy_:np.roll(F,(int(vy_*t*K)%H,int(vx_*t*K)%W),(0,1))
        mist=np.exp(-np.hypot((hx-x)*.85,(hy-y))/85)*.95+.42*np.exp(-(np.hypot(hx-x+60,(hy-y-40)*1.1)/230)**2)
        tex=np.clip(.72+.13*sh(N2,-900,500)+.17*sh(N1,-500,300),.2,1.25)
        lay=np.clip(up(core)*.9+sl*.75+up(mist)*tex,0,1.0)*on
        return c*(1-.8*lay[...,None])+lay[...,None]*f32([1.03,.985,.95])*.98
    g_w=g.random(ns)
    def frame(i):
        t=i/FPS; c=glow(.05+.03*float(ss(2.2,3,t))); fr=float(front(t))
        if t>T0-.05:
            u=U(xx,yy); ed=ss(12,-12,u-fr+N2*14).astype(f32)
            if t<T1+.6:   # water film still running over the freshly washed part
                w=(9*np.exp(-np.maximum(fr-u,0)/190)*np.exp(-max(0,t-T1)*6)).astype(f32); k=int(t*520*K)
                qx,qy=np.roll(N2,k,0),np.roll(N1,k//2,0); a=[cv2.remap(v,(xx+qx*w)*K,(yy+qy*w)*K,cv2.INTER_LINEAR) for v in (L,A[...,0])]
                c=c*(1-a[1][...,None]*ed[...,None])+a[0]*ed[...,None]+(np.clip(np.abs(qx)-1.1,0,1)*w*.035*ed*LA)[...,None]*COOL
            else: c=c*(1-A)+L
            c=drops(c.astype(f32),t)
        c=foam(c,t)
        s=t-np.array([z[2] for z in cen])[fc]; k=(s>0)&(s<fl)
        if k.any():
            cx_=np.array([z[:2] for z in cen],float)[fc[k]]; f=lambda q:cx_+np.c_[np.cos(fa[k])*fv[k]*q*(1-.5*q),np.sin(fa[k])*fv[k]*.8*q*(1-.5*q)+700*q*q]
            c=c+lines(f(np.maximum(s[k]-.012,0)),f(s[k]),(1-s[k]/fl[k])**.5,fw[k]*(1-.5*s[k]/fl[k]))[...,None]*.9
        c=jet(c,t); c=gleam(c,t,SH); c=gleam(c,t,SH+1.35,.9,.4)
        c=star(c,985*1.2-222,648*1.2-98,.9*float(np.exp(-((t-SH-.72)/.13)**2)))
        on=float(ss(T0-.1,T0,t)*ss(T1+.1,T1,t)); return finish(bloom(c,.88,.22),1+.035*float(ss(2.1,5.6,t)),on*3*np.sin(t*171),on*3*np.cos(t*143))

# =============================== B: HEADLIGHTS ===============================
else:
    TW=1.62; SH=2.75; SIMPLE=MODE=='simple'; LOGO=MODE=='logo' or SIMPLE
    if LOGO: TW=.80; SH=1.95; END=4.0
    if SIMPLE: TW=.42; SH=1.0; END=3.0
    def curve(p,n=240):
        p=np.array(p,float); k0,k1=p[0,0]==0,p[-1,0]==0; mi=lambda q:q[::-1]*[-1,1]; N=len(p)
        f=np.r_[mi(p)[:-1],p] if k0 else p; f=np.r_[f,mi(p)[1:]] if k1 else f; tck,u=splprep(f.T,s=0,k=min(3,len(f)-1)); a=N-1 if k0 else 0
        return np.array(splev(np.linspace(u[a],u[a+N-1],n),tck)).T
    roof=curve([(0,-205),(90,-202),(165,-182),(215,-120),(255,-72)]); sho=curve([(255,-72),(315,-55),(352,-10),(364,60),(356,130),(335,172)])
    hood=curve([(0,-62),(110,-60),(190,-48),(240,-22),(268,8)]); ws=curve([(0,-184),(80,-181),(146,-164),(192,-114),(222,-72)])
    gri=curve([(0,66),(90,67),(158,76),(176,104),(150,134),(80,140),(0,140)]); lip=curve([(0,166),(150,167),(260,162),(335,172)])
    cre=curve([(70,-56),(88,-20),(104,30),(112,58)]); cre2=curve([(196,-42),(232,-12),(250,6)]); fog=np.array([(230,96),(318,84),(312,128),(248,138),(230,96)],float); mir=curve([(232,-104),(262,-116),(288,-108),(286,-90),(248,-86)])
    drl=curve([(200,28),(250,14),(300,2),(338,-14)]); drl2=np.array([(200,28),(214,46),(262,44)],float)
    out=np.r_[roof,sho,[[300,188],[0,188]]]; ty=np.array([(258,182),(266,232),(340,232),(348,165)],float)
    def P(q,s,z,cy): return np.int32(np.c_[CX+s*q[:,0]*z,cy+q[:,1]*z]*K*8)
    def flip(c,line,t,k):
        n0=int(line*K)
        if n0>=H-3: return c
        n=min(H-n0,n0); rf=np.zeros_like(c); rf[n0:n0+n]=c[n0-n:n0][::-1]; q=np.roll(N2,int(t*14*K),1)
        rf=cv2.remap(rf,((xx+q*3.2*np.clip((yy-line)/160,.15,1.6))*K).astype(f32),((yy+N1*3)*K).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); rf=G(rf,1.6,7)*.65+G(rf,5,22)*.5
        return c+rf*(k*ss(-1,5,yy-line)*np.exp(-np.maximum(yy-line,0)/240)).astype(f32)[...,None]
    def car(t):
        a=max(0,t-.98); z=1.13+.05*t+ (np.exp(3.4*a**1.25)-1)*.62; z=min(z,9); w=float(ss(1,3,z)); cy=905*(1-w)+(CY-26*z)*w
        on=float(ss(.60,.68,t)*(1-.55*np.exp(-((t-.72)/.022)**2)))*(1+.55*np.exp(-max(0,t-.76)*7)*(t>.7)); d=float(ss(.12,.45,t)); rim=float(ss(.55,.95,t))
        b=np.zeros((H,W),np.uint8); st=np.zeros((H,W),np.uint8); dr=np.zeros((H,W),np.uint8)
        for s in (1,-1):
            cv2.fillPoly(b,[P(out,s,z,cy)],255,cv2.LINE_AA,3); cv2.fillPoly(b,[P(ty,s,z,cy)],255,cv2.LINE_AA,3); cv2.fillPoly(b,[P(mir,s,z,cy)],255,cv2.LINE_AA,3)
            for q,k,wd in ((roof,1,2.6),(sho,.85,2.6),(mir,.6,1.8),(hood,.5,1.7),(ws,.32,1.5),(cre,.22,1.4),(cre2,.3,1.4),(gri,.42,1.7),(lip,.62,1.8),(fog,.25,1.4)):
                tmp=st.copy(); cv2.polylines(tmp,[P(q,s,z,cy)],False,int(255*k),max(1,round(wd*K*z**.45)),cv2.LINE_AA,3); st=np.maximum(st,tmp)
            for j in range(1,6):
                yb=66+j*12.3; xb=np.interp(yb,[66,78,104,130,140],[95,160,175,155,90])-6
                cv2.line(st,tuple(int(v) for v in P(np.array([[0,yb]]),s,z,cy)[0]),tuple(int(v) for v in P(np.array([[xb,yb]]),s,z,cy)[0]),46,max(1,round(1.3*K*z**.5)),cv2.LINE_AA,3)
            if d>0:
                n=max(2,int(len(drl)*d)); cv2.polylines(dr,[P(drl[:n],s,z,cy)],False,255,max(1,round(7.5*K*z**.7)),cv2.LINE_AA,3)
                cv2.polylines(dr,[P(drl2,s,z,cy)],False,int(230*d),max(1,round(4.2*K*z**.7)),cv2.LINE_AA,3)
        if MODE=='lights': b[:]=0; st[:]=0      # same lights, no car body or outline
        b,st,dr=(v.astype(f32)/255 for v in (b,st,dr)); fl=cy+232*z; smoke=1+.16*np.roll(N3,int(t*40*K),1)+.05*N1
        c=(up(np.exp(-((hy-(cy-60*z))/(240*z))**2-((hx-CX)/(500*z))**2)*(.05 if MODE=='lights' else .13)*rim)*smoke)[...,None]*WARM
        c=c*(1-.95*b[...,None])
        # paint: soft overhead light on hood, glass and shoulders
        sheen=np.exp(-((hy-(cy-44*z-.00055/z*(hx-CX)**2))/(9*z))**2)*np.exp(-((hx-CX)/(150*z))**2)*.10+np.exp(-((hy-(cy-168*z))/(16*z))**2)*np.exp(-((hx-CX)/(110*z))**2)*.05
        c+=(up(sheen)*b*rim)[...,None]*f32([.55,.75,1])
        gd=up(np.clip(1-(hy-cy+205*z)/(430*z),.18,1)); far=float(1-ss(2.2,4,z)); c+=((st*.85+G(st,3)*.7+G(st,14)*.9)*gd*rim*far)[...,None]*f32([.22,.52,1.])
        c+=((dr*1.25+G(dr,6)*1.0+G(dr,30)*1.3)*(.45+.55*min(1,on+.2)))[...,None]*COOL
        li=0
        for s in (1,-1):
            X,Y=hx-(CX+s*272*z),hy-(cy+26*z); R=np.hypot(X,Y); an=np.arctan2(Y,X)
            li=li+1.9*np.exp(-(R/(17*z))**2)+.5*np.exp(-R/(62*z**1.15))+.45*np.exp(-np.abs(Y)/(3+1.2*z))*np.exp(-np.abs(X)/(300*z))+.10*np.exp(-R/(170*z))**.7*(1+.6*np.sin(an*14+s)+.4*np.sin(an*23+2+t*2))
        c+=(up(li)*on*smoke)[...,None]*COOL; c=c*ss(3,-3,yy-fl).astype(f32)[...,None]
        # pools of light on the floor in front of the car
        pool=sum(np.exp(-((hx-CX-s*300*z)/(150*z))**2) for s in (1,-1))*np.exp(-np.maximum(hy-fl,0)/(120*z))*ss(0,90,hy-fl)*.15*on
        c=flip(c,fl,t,.62)+(up(pool)*(1+.10*N1))[...,None]*COOL
        if a>.02:   # zoom blur while it rushes at us
            k=min(.10,.32*a); c=sum(cv2.warpAffine(c.astype(f32),f32([[q,0,CX*(1-q)*K],[0,q,CY*(1-q)*K]]),(W,H),borderMode=cv2.BORDER_REPLICATE) for q in np.linspace(1-k/2,1+k/2,9))/9
            c=sum(cv2.warpAffine(c.astype(f32),f32([[q,0,CX*(1-q)*K],[0,q,CY*(1-q)*K]]),(W,H),borderMode=cv2.BORDER_REPLICATE) for q in 1+k/8*np.linspace(-.4,.4,5))/5
        return c
    def frame(i):
        t=i/FPS; q=t-TW; c=np.zeros((H,W,3),f32)
        if t<.12 and not LOGO: return finish(c)
        if t<1.62 and not LOGO: c=car(t)*(1-float(ss(1.42,1.60,t)))
        if t>1.06 or LOGO:
            a=max(0,t-.98); zz=1.18+(np.exp(3.4*a**1.25)-1)*.62; px_=min(272*zz,440)-110*float(ss(1.36,1.6,t)) if q<0 else 330; inn=float(ss(1.06,1.56,t))**1.4; dec=float(np.exp(-max(0,q-(0 if SIMPLE else .06))*(8.5 if SIMPLE else 4.6))); sp=1+1.1*max(0,q)
            f=0
            for s in (1,-1):
                X=hx-CX-s*px_*(1-.75*float(ss(0,.7,q))); R=np.hypot(X,hy-CY); f=f+1.5*np.exp(-(R/((90+160*inn)*sp))**2)+.75*np.exp(-R/((140+200*inn)*sp))
            if LOGO:   # one soft glow behind the logo, no lamps and no streak
                inn=float(ss(0,TW,t))**1.6; e_=np.hypot((hx-CX)/1.95,hy-CY); f=1.7*np.exp(-(e_/(235*sp))**2)+.72*np.exp(-e_/(300*sp))
            hor=(not LOGO)*np.exp(-np.abs(hy-CY)/14)*np.exp(-np.abs(hx-CX)/(620*(1-.5*float(ss(0,1.5,q)))))
            warm=float(ss(.02,.5,q)); cl=COOL*(1-warm)+f32([.30,.62,1])*warm; smoke=np.clip(1+.10*np.roll(N3,int(t*50*K),1)+.03*N1,0,2)
            bg=(up(f)*inn*dec*smoke+up(hor)*inn*.8*np.exp(-max(0,q)*2.6))[...,None]*cl+glow(.13*float(ss(0,.8,q))-.04*float(ss(1.2,2.5,q)))
            lit=ss(-.15,.15,float(eo(q/(.36 if SIMPLE else .75),2))*1.35-.15-np.abs(xx-CX)/620).astype(f32)[...,None] if q>0 else 0.
            vis=1. if LOGO else float(ss(1.44,1.60,t)); eg=(np.clip(A[...,0]-G(A[...,0],3.2),0,1)*np.exp(-max(0,q)*3.2)*1.2*(inn if LOGO else 1))[...,None]*vis
            lg=L*lit+bg*.06; c=c*(1-A*vis)+bg*(1-A*vis)+lg*vis*A+eg*cl
            c=gleam(c,t,SH); c=c if SIMPLE else gleam(c,t,SH+1.25,.9,.4)
            rk=0. if SIMPLE else float(ss(0,.5,t if LOGO else q))
            if rk>0:
                c=c*(1-(.55*rk*ss(0,110,yy-1222)).astype(f32)[...,None]); c=flip(c.astype(f32),1222,t,.62*rk)
            if not SIMPLE: c=star(c,985*1.2-222,648*1.2-98,.9*float(np.exp(-((t-SH-.72)/.13)**2)))
        e=0 if LOGO else max(0,t-1.0)*(t<TW)+.6*np.exp(-max(0,q)*9)*(t>=TW); z=1 if SIMPLE else 1+.04*float(ss(TW,TW+3.9,t))+(.05*np.exp(-max(0,q)*5)*(t>=TW) if not LOGO else 0)
        return finish(bloom(c,.86,.30),z,e*11*np.sin(t*97),e*9*np.cos(t*83))

# =============================== SOUND ===============================
def audio(path):
    n=int(END*SR); t=np.arange(n)/SR; r_=np.random.default_rng(5); out=np.zeros((n,2))
    def band(lo,hi):
        x=np.fft.rfft(r_.normal(size=n)); f=np.fft.rfftfreq(n,1/SR); x*=np.exp(-(np.maximum(lo-f,0)/lo*3)**2-(np.maximum(f-hi,0)/hi*3)**2); x=np.fft.irfft(x,n); return x/x.std()
    def on(q,dc,at=300): return np.where(q>0,np.exp(-np.maximum(q,0)*dc)*(1-np.exp(-np.maximum(q,0)*at)),0)
    def chime(t0,a):
        for k,fr in enumerate((1174.7,1760,2349.3,3520,4698.6)):
            for ch in (0,1): q=t-t0-.06*k-.004*ch*k; out[:,ch]+=np.sin(2*np.pi*fr*q)*on(q,3.6)*a*(.8 if k%2==ch else 1)
        s=band(5000,12000)*np.exp(-((t-t0-.3)/.17)**2)*a*.8; out[:,0]+=s; out[:,1]+=np.roll(s,int(.06*SR))
    def boom(t0,a,f0=42): q=np.maximum(t-t0,0); return np.sin(2*np.pi*(f0*q+6*(1-np.exp(-q*18))))*on(t-t0,3.2,900)*a
    if MODE=='foam':
        for x,y,tc in cen:   # soft splats
            q=t-tc-.02; p=x/1080; s=band(180,1500)*on(q,11,120)*.20+boom(tc+.02,.35,58)
            fz=band(3000,9000)*on(q,5,30)*.035; out[:,0]+=(s+fz)*(1.2-p); out[:,1]+=(s+fz)*(.2+p)
        e=ss(T0-.1,T0,t)*ss(T1+.14,T1,t); p=np.clip((t-T0)/(T1-T0),0,1); am=1+.22*np.sin((t-T0)*17)
        for ch in (0,1): pan=.55+.45*(p if ch else 1-p); out[:,ch]+=(band(900,7000)*.15+band(150,700)*.09)*e*am*pan
        for k in range(16): q=t-(T1+r_.uniform(0,.75)); f=r_.uniform(900,2100); pn=r_.random(); s=np.sin(2*np.pi*(f*q+f*1.5*q*q))*on(q,38,900)*.05; out[:,0]+=s*pn; out[:,1]+=s*(1-pn)
        out+=boom(SH+.02,.40)[:,None]; chime(SH+.05,.042)
    else:
        for tc,a in () if LOGO else ((.14,.10),(.60,.32),(.73,.18)): s=band(1200,6000)*on(t-tc,70,3000)*a+np.sin(2*np.pi*110*t)*on(t-tc,16,900)*a*.8; out+=s[:,None]
        hum=(np.sin(2*np.pi*100*t)+.5*np.sin(2*np.pi*200*t))*.018*ss(.6,.7,t)*ss(1.6,1.3,t)*(not LOGO); out+=hum[:,None]
        f=46+9*np.sin(2*np.pi*.9*t)+150*np.clip((t-.9)/.7,0,1)**1.7; ph=2*np.pi*np.cumsum(f)/SR; e=ss(.62,.9,t)*(.35+.65*np.clip((t-.85)/.7,0,1)**1.4)*ss(TW+.10,TW-.02,t)
        eng=sum(np.sin(k*ph+.7*k)/k**.9 for k in (1,1.5,2,3,4,5,6.5,8)); eng=np.tanh(eng*.8)*(1+.12*band(20,60))
        if MODE=='lights': eng=np.sin(ph)*.5+np.sin(2*ph)*.18      # smooth riser, no engine

        for ch in (0,1): out[:,ch]+=eng*e*.27*(not LOGO)+band(400,3500)*np.where(t<TW,np.exp((t-TW)*6.5),np.exp(-(t-TW)*9))*.22
        out+=(boom(TW,.95,40)+band(100,900)*on(t-TW,7,900)*.18)[:,None]; chime(SH+.05,.042)
        sw=band(2000,8000)*on(t-TW-.02,2.6,40)*.03; out[:,0]+=sw; out[:,1]+=np.roll(sw,300)
    for dl,k in ((.031,.20),(.053,.16),(.089,.12),(.137,.08)): m=int(dl*SR); out[m:]+=out[:-m][:,::-1]*k   # small room
    out*=(1-ss(END-.9,END-.02,t))[:,None]; out=np.tanh(out*1.15); out*=.84/np.abs(out).max(); wavfile.write(path,SR,(out*32767).astype(np.int16))

if __name__=='__main__':
    if '--stills' in sys.argv:
        ts=[float(x) for x in sys.argv[sys.argv.index('--stills')+1].split(',')]
        with Pool(4) as p: fr=p.map(frame,[round(x*FPS) for x in ts],chunksize=1)
        fr=[cv2.resize(f[int(200*K):int(1560*K)],(324,408),interpolation=cv2.INTER_AREA) for f in fr]; cv2.imwrite(sys.argv[-1],np.vstack([np.hstack(fr[k:k+6]) for k in range(0,len(fr),6)])); sys.exit()
    wav=f'/tmp/fw_{MODE}.wav'; audio(wav); enc='-pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart'
    cm='out_color_matrix=bt709:out_range=tv'; o=sys.argv[3] if len(sys.argv)>3 else '.'
    if K==2: args=f'-filter_complex [0:v]split[a][b];[a]scale={cm}[x];[b]scale=1080:1920:flags=lanczos:{cm}[y] -map [x] -map 1:a -c:v libx264 -preset medium -crf 16 {enc} {o}/first-wheel-outro-{MODE}-4k.mp4 -map [y] -map 1:a -c:v libx264 -preset slow -crf 14 {enc} {o}/first-wheel-outro-{MODE}-1080.mp4'
    else: args=f'-vf scale={cm} -c:v libx264 -crf 18 {enc} {o}/preview-{MODE}.mp4'
    ff_=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -i {wav} {args}'.split(),stdin=subprocess.PIPE)
    with Pool(4) as p:
        for f in p.imap(frame,range(round(END*FPS))): ff_.stdin.write(f.tobytes())
    ff_.stdin.close(); sys.exit(ff_.wait())
