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
for cx,cy,v,n,sc in((560,240,1,2600,1),(650,370,.8,1700,.8),(760,430,.8,1300,.7),(880,320,.75,1700,1),(260,195,.8,900,.7),(470,300,.6,1300,.9),(330,610,.5,700,.8),(700,630,.45,700,.8)):
    for _ in range(n):
        r=(rng.gamma(2.0,46)+4)*sc*2*k;a0=rng.uniform(0,360);sp=min(60,rng.uniform(2200,9000)/r);c=(int((cx+rng.normal(0,7))*k*2),int((cy+rng.normal(0,4))*k*2))
        p=cv2.ellipse2Poly(c,(int(r),int(r*rng.uniform(.5,.62))),int(rng.uniform(-8,14)),int(a0),int(a0+max(3,sp)),2)
        t=np.exp(-r/(150*k*2))*v*rng.uniform(.35,1);cv2.polylines(S,[p],False,float(min(1,.15+t)),1,cv2.LINE_AA)
S=cv2.resize(S,(w,h),interpolation=cv2.INTER_AREA)
f=a.astype(np.float32)/255;l=cv2.GaussianBlur(f.mean(2),(0,0),45);soft=cv2.GaussianBlur(f,(0,0),7)
d=f*.50+soft*.36+np.array([.082,.086,.092],np.float32)+(S*(.30+l*1.5))[...,None]*np.array([.93,.97,1],np.float32)
b=f*(1-m[...,None])+np.clip(d,0,1)*m[...,None];b=(np.clip(b,0,1)*255).astype(np.uint8);save(b,'before');save(a,'after')
cv2.imwrite('ba.png',np.hstack([cv2.resize(b,(900,600)),cv2.resize(a,(900,600))]))
# opening scene: a layer with only the studio lights
def led(i):
    g=i.astype(np.float32)/255;L=g.max(2);q=np.clip((L-.80)/.16,0,1)[...,None];c=g*q;return np.clip(c*.9+cv2.GaussianBlur(c,(0,0),14)*.9+cv2.GaussianBlur(c,(0,0),50)*.7,0,1)
H=cv2.imread('../ref1/img/hero.jpg');save(H,'hero',82);save((led(H)*255).astype(np.uint8),'hero-led',60)
o=cv2.imread('../gm/owner.jpg');y0,y1=int(2400*.10),int(2400*.90);p=cv2.resize(o[y0:y1],(1080,int((y1-y0)*1080/1800)),interpolation=cv2.INTER_AREA);save(p,'hero-m',80);save((led(p)*255).astype(np.uint8),'hero-m-led',60)
def grade(i,s=.75,g=1.12,t=(1,.99,1.0)):
    f=(i.astype(np.float32)/255)**g;y=f.mean(2,keepdims=True);return (np.clip((y+(f-y)*s)*np.array(t),0,1)*255).astype(np.uint8)
rs=lambda i,W=1500:cv2.resize(i,(W,int(i.shape[0]*W/i.shape[1])),interpolation=cv2.INTER_AREA)
i5=cv2.imread(U+'/5.jpg');save(rs(grade(i5[:int(i5.shape[0]*.90)],.7,1.25)),'ppf');save(rs(grade(cv2.imread(U+'/2.jpg'),.7,1.2)),'inside')
c=cv2.imread('../ref1/img/m-ceramic.jpg');save(rs(grade(c,.6,1.3),1300),'ceramic')
t=cv2.cvtColor(np.array(Image.open('img/w-black-gloss.webp').convert('RGB')),cv2.COLOR_RGB2BGR);save(rs(t[120:820,120:1220],1300),'tint',84)
s=cv2.imread('../gm/shop.jpg');save(rs(s[420:2080],1300),'studio2');save(rs(o[380:2100],1300),'studio1');save(rs(cv2.imread('../ref1/img/g-wall.jpg'),1000),'studio3');save(rs(cv2.imread('../ref1/img/g-marble.jpg'),900),'studio4')
