# Potong topi jerami Semeru dari desain final, jadi topi masa kecil persis sama. Hasil: bahan/topi.png
import numpy as np,cv2
b=np.load('../adegan/semeru.npz')['badan'][150:1100,100:2000].copy(); h,w=b.shape[:2]
tp=[(0,660),(150,668),(205,684),(300,708),(450,742),(600,756),(750,742),(880,716),(980,706),(1100,710),(1250,702),(1400,684),(1520,660),(1640,612),(1705,560),(1900,520)]
m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.array(tp+[(w,0),(0,0)],np.int32)],255)
for a,c,r in(((255,700),(215,745),25),((388,725),(362,778),24),((602,745),(606,786),23),((1145,705),(1160,738),21),((1335,695),(1366,730),29),((1525,648),(1565,672),25),((1650,605),(1700,620),25)): cv2.line(m,a,c,255,2*r,cv2.LINE_AA)
B,G_,R_=[b[...,i].astype(int) for i in range(3)]; yy,xx=np.mgrid[:h,:w]; c=np.interp(xx[0],*zip(*tp)); dkt=(yy>c[None]-46); ram=dkt&(R_>120)&(G_<172)&(B<150)&(b[...,3]>0); ram=cv2.dilate(ram.astype(np.uint8),np.ones((5,5)))>0; m[ram]=0   # buang sisa warna rambut dan kulit di bawah tepi topi
m=cv2.GaussianBlur(m,(3,3),0); b=(b*(m[...,None]/255.)).astype(np.float32); a=np.maximum(b[...,3:],1)/255.; b[...,:3]/=a
cv2.imwrite('bahan/topi.png',b.clip(0,255).astype(np.uint8)[30:830,60:1800])
