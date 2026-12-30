import cv2,numpy as np
from PIL import Image
a=cv2.imread('../ph2/r65.jpg');K=1.7;a=cv2.resize(a,None,fx=K,fy=K,interpolation=cv2.INTER_LANCZOS4);b=cv2.GaussianBlur(a,(0,0),2.2);a=cv2.addWeighted(a,1.45,b,-.45,0);H,W=a.shape[:2]
P=lambda q:np.array([((x/1.2426+60)*K,((y-960)/1.2426+190)*K) for x,y in q]).astype(np.int32)
def poly(*q,s=1.0):
    m=np.zeros((H,W),np.uint8)
    for p in q: cv2.fillPoly(m,[P(p)],255,cv2.LINE_AA)
    return cv2.GaussianBlur(m,(0,0),s).astype(np.float32)/255 if s else m
car=poly([(70,1310),(76,1215),(130,1180),(300,1150),(420,1085),(520,1052),(700,1046),(830,1062),(960,1098),(1080,1115),(1135,1135),(1150,1180),(1155,1265),(1130,1320),(1050,1330),(990,1365),(900,1360),(860,1335),(330,1335),(300,1365),(210,1368),(160,1340)],s=0)
k=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n*2+1,)*2)
g=np.full((H,W),cv2.GC_BGD,np.uint8);g[cv2.dilate(car,k(16))>0]=cv2.GC_PR_BGD;g[car>0]=cv2.GC_PR_FGD;g[cv2.erode(car,k(22))>0]=cv2.GC_FGD
hsv=cv2.cvtColor(a,cv2.COLOR_BGR2HSV);blue=(hsv[...,0]>98)&(hsv[...,0]<118)&(hsv[...,1]>120);yy=np.mgrid[0:H,0:W][0];g[blue&(g!=cv2.GC_BGD)&(yy<(1290-960)/1.2426*K+190*K)]=cv2.GC_FGD
cv2.grabCut(a,g,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK);C=np.where((g==1)|(g==3),255,0).astype(np.uint8);C=cv2.morphologyEx(C,cv2.MORPH_OPEN,k(3));ox,oy=int(.045*W),int(.20*H);t=np.zeros((H,W),np.uint8)
for cx_,cy_,r_ in((217,325,67),(798,319,71)):cv2.circle(t,(int(cx_*1.663+ox),int(cy_*1.663+oy)),int(r_*1.663),255,-1)
low=int(358*1.663+oy);C[low:]=np.minimum(C[low:],t[low:])
C=C;C=cv2.GaussianBlur(C,(0,0),1.4).astype(np.float32)[...,None]/255
door=[(406,1145),(440,1112),(496,1079),(560,1068),(674,1064),(664,1128),(640,1131),(520,1139)];q=[(683,1072),(726,1080),(710,1124),(674,1128)]
G=poly([(399,1152),(436,1111),(492,1076),(560,1063),(676,1060),(728,1078),(712,1128),(668,1134),(520,1143)],s=1.3)[...,None]
f=(a.astype(np.float32)/255)**2.2;y=f.mean(2,keepdims=True);Y,X=np.mgrid[0:H,0:W].astype(np.float32);cx,cy=X/W,Y/H
fl=np.exp(-(((cx-.55)/.42)**2+((cy-.88)/.14)**2))[...,None]
bg=(f*.35+y*.65)*(.022+.13*fl);o=bg*(1-C)+f*.92*C
sky=np.clip((cy-.40)/.12,0,1)[...,None]
clear=o*(1-G)+(f*1.05+.02)*G
dark=o*(1-G)+(f*.035+.004+.03*(1-sky)*np.array([1.05,1,.95],np.float32))*G
y0,y1,x0=int(.20*H),int(.97*H),int(.045*W)
for n,v in(('tint-clear',clear),('tint-dark',dark)):
    r=(np.clip(v[y0:y1,x0:],0,1)**(1/2.2)*255).astype(np.uint8);Image.fromarray(r[...,::-1]).save('site/img/'+n+'.webp',quality=84,method=5);print(r.shape);cv2.imwrite(n+'.png',r)
c,d=cv2.imread('tint-clear.png'),cv2.imread('tint-dark.png');cv2.imwrite('v.png',np.vstack([c,cv2.addWeighted(c,.45,d,.55,0),d])[:, :])
