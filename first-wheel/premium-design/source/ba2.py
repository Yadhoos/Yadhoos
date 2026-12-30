import cv2,numpy as np,sys
from PIL import Image
U=sys.argv[1]
def save(a,n,q=80): Image.fromarray(a[...,::-1]).save('site/img/'+n+'.webp',quality=q,method=5)
a=cv2.resize(cv2.imread(U+'/1.jpg'),(1600,1066),interpolation=cv2.INTER_AREA);h,w=a.shape[:2];k=1.6
P=lambda p:(np.array(p)*k).astype(np.int32)
m=np.zeros((h,w),np.uint8)
cv2.fillPoly(m,[P([(180,178),(420,190),(640,205),(800,212),(1000,270),(1000,478),(830,482),(780,492),(640,470),(560,450),(470,425),(395,410),(396,360),(368,322),(364,262),(300,232),(235,238)]),P([(205,520),(250,556),(620,606),(700,575),(780,568),(780,664),(130,664)])],255)
m=cv2.GaussianBlur(m,(0,0),5).astype(np.float32)/255
rng=np.random.default_rng(7);S=np.zeros((h*2,w*2),np.float32)
for cx,cy,v,n,sc in((545,245,1,1500,1.25),(800,330,.55,900,1.5),(300,215,.6,420,.8),(420,610,.35,420,1.1)):
    for _ in range(n):
        r=(rng.gamma(2.0,46)+4)*sc*2*k;a0=rng.uniform(0,360);sp=min(60,rng.uniform(2200,9000)/r);c=(int((cx+rng.normal(0,30))*k*2),int((cy+rng.normal(0,14))*k*2))
        p=cv2.ellipse2Poly(c,(int(r),int(r*rng.uniform(.5,.62))),int(rng.uniform(-8,14)),int(a0),int(a0+max(3,sp)),2)
        t=np.exp(-r/(150*k*2))*v*rng.uniform(.1,.8);cv2.polylines(S,[p],False,float(min(1,.05+t)),1,cv2.LINE_AA)
for _ in range(650):
    x,y=rng.uniform(180,1000)*k*2,rng.uniform(180,660)*k*2;g=rng.normal(.25,.5);L=rng.uniform(12,95)*k;cv2.line(S,(int(x),int(y)),(int(x+L*np.cos(g)),int(y+L*np.sin(g)*.5)),float(rng.uniform(.08,.4)),1,cv2.LINE_AA)
S=cv2.resize(S,(w,h),interpolation=cv2.INTER_AREA)
f=a.astype(np.float32)/255;l=cv2.GaussianBlur(f.mean(2),(0,0),45);soft=cv2.GaussianBlur(f,(0,0),7)
d=f*.50+soft*.36+np.array([.082,.086,.092],np.float32)+(S*(.26+l*1.2))[...,None]*np.array([.93,.97,1],np.float32)
b=f*(1-m[...,None])+np.clip(d,0,1)*m[...,None];b=(np.clip(b,0,1)*255).astype(np.uint8);save(b,'before');save(a,'after')
cv2.imwrite('ba.png',np.hstack([cv2.resize(b,(900,600)),cv2.resize(a,(900,600))]))
