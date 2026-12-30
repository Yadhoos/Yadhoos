import cv2,numpy as np,sys
S=1.6
im=cv2.imread('../gm/shop.jpg');H,W=im.shape[:2]
P=lambda pts:(np.array(pts)*S).astype(np.int32)
def poly(*ps):
    m=np.zeros((H,W),np.uint8)
    for p in ps: cv2.fillPoly(m,[P(p)],255)
    return m
car=[(68,850),(72,800),(96,738),(125,680),(147,640),(168,620),(245,602),(330,595),(480,596),(620,606),(662,626),(745,706),(775,703),(792,715),(790,745),(782,757),(880,772),(960,800),(988,838),(1003,880),(1022,925),(1030,1000),(1028,1070),(1010,1110),(960,1160),(880,1178),(820,1165),(790,1150),(640,1158),(480,1165),(455,1195),(380,1226),(320,1222),(275,1190),(250,1130),(242,1055),(175,1025),(165,1050),(110,1064),(80,1045),(68,980)]
body=[(68,850),(72,800),(96,738),(170,744),(262,757),(292,765),(330,768),(430,750),(700,752),(790,758),(880,772),(960,800),(988,838),(1006,880),(1028,925),(1038,1000),(1036,1066),(975,1070),(600,1094),(555,1094),(385,1084),(330,1000),(245,1032),(150,990),(130,985),(64,985)]
roof=[(140,646),(150,628),(168,614),(245,596),(330,589),(480,590),(622,600),(668,626),(655,626),(640,619),(480,608),(330,607),(280,611),(215,625),(150,645)]
ex=[[(376,836),(470,846),(600,850),(618,880),(612,914),(440,908),(405,885)],[(926,850),(990,842),(1008,890),(940,909)],[(704,948),(893,943),(898,1000),(707,1008)],[(446,994),(562,996),(538,1054),(456,1054)],[(980,974),(1022,970),(1023,1024),(990,1032)],[(610,848),(930,848),(945,905),(925,930),(640,934),(622,900)]]
# car matte by grabcut round a hand-drawn outline
def cut(mask,band):
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(band*2+1,)*2);gm=np.full((H,W),cv2.GC_BGD,np.uint8)
    gm[cv2.dilate(mask,k)>0]=cv2.GC_PR_BGD;gm[mask>0]=cv2.GC_PR_FGD;gm[cv2.erode(mask,k)>0]=cv2.GC_FGD
    y0,y1=int(560*S),int(1260*S);a=im[y0:y1];g=gm[y0:y1].copy();cv2.grabCut(a,g,None,np.zeros((1,65)),np.zeros((1,65)),3,cv2.GC_INIT_WITH_MASK)
    r=np.zeros((H,W),np.uint8);r[y0:y1]=np.where((g==1)|(g==3),255,0);return r
C=cut(poly(car),9);C=cv2.morphologyEx(C,cv2.MORPH_OPEN,np.ones((5,5)));C=cv2.GaussianBlur(C,(0,0),1.3).astype(np.float32)/255
lin=(im.astype(np.float32)/255)**2.2;lum=lin@np.array([.0722,.7152,.2126],np.float32);L=lum**(1/2.2)
B=np.maximum(poly(body),poly(roof));
for e in ex:B[poly(e)>0]=0
B=cv2.GaussianBlur(B,(0,0),1.2).astype(np.float32)/255
sm=np.clip((L-.36)/.20,0,1);sm=sm*sm*(3-2*sm);M=np.minimum(B,C)*sm
# scene: dim the room, keep the car lit
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);x=xx/W;y=yy/H
gray=lum[...,None]
bg=(lin*.45+gray*.55)
glow=np.exp(-(((x-.48)/.42)**2+((y-.80)/.16)**2));wall=np.exp(-(((x-.22)/.22)**2+((y-.36)/.12)**2))
f=(.030+.20*glow*(y>.63)+.16*wall)[...,None]
sign=poly([(144,459),(352,463),(350,610),(300,596),(180,615),(144,640)]);sign=cv2.GaussianBlur(sign,(0,0),1.5).astype(np.float32)[...,None]/255
bg=bg*f*(1-sign)+lin*.62*sign
edge=np.clip(np.minimum(x/.05,(1-x)/.05),0,1);edge=edge*edge*(3-2*edge)
rest=lin*np.array([.92,.90,.90],np.float32)
def recolor(hexc,matte):
    c=np.array([int(hexc[i:i+2],16)/255 for i in(5,3,1)],np.float32)**2.2
    ref=.72;s=np.clip(lum/ref,0,1.25)
    w=M+1e-4;base=cv2.GaussianBlur(lum*w,(0,0),30)/cv2.GaussianBlur(w,(0,0),30);d=np.where(M>.02,lum-base,0)
    if matte:
        s2=cv2.bilateralFilter(s.astype(np.float32),0,.18,14);o=c*(s2**2.1)[...,None]*1.08+.003+(s2[...,None]**5)*.022
    else:
        o=c*(s**2.3)[...,None]*1.05+(np.clip(d-.02,0,1)**1.15)[...,None]*1.5+(np.clip(s,0,1.2)**6)[...,None]*.02+.002
    return o
def comp(paint=None):
    f2=rest if paint is None else rest*(1-M[...,None])+paint*M[...,None]
    o=bg*(1-C[...,None])+f2*C[...,None];o=o*edge[...,None]
    y0,y1=700,2030;o=o[y0:y1];k=np.linspace(0,1,150,dtype=np.float32);o[:150]*=(k*k*(3-2*k))[:,None,None];o[-150:]*=(k*k*(3-2*k))[::-1][:,None,None]
    return (np.clip(o,0,1)**(1/2.2)*255).astype(np.uint8)
if __name__=='__main__':
    from PIL import Image
    J=[('white','#E4E4E1'),('black','#0B0C0E'),('grey','#6A6E73'),('orange','#F05A05'),('blue','#1C4C96'),('green','#0B4A34')];t=[]
    for n,c in J:
        for m in(0,1):
            cc={'black':'#17181A'}.get(n,c) if m else c
            o=comp(None if n=='white' and not m else recolor(cc,m));p=Image.fromarray(o[...,::-1]);p.save(f"img/w-{n}-{'matte' if m else 'gloss'}.webp",quality=80,method=5);t.append(cv2.resize(o,(480,355),interpolation=cv2.INTER_AREA))
    cv2.imwrite('w.png',np.vstack([np.hstack(t[i:i+4]) for i in(0,4,8)]))
