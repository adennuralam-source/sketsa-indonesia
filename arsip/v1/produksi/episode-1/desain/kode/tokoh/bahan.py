# Siapkan potongan dari desain final: pensil (3 bagian), Semeru utuh, dan Semeru bersepatu bot. Hasil di bahan/
import numpy as np,cv2,math
z=np.load('../adegan/semeru.npz'); B,Pn=z['badan'].astype(np.float32),z['pensil'].astype(np.float32); H,W=B.shape[:2]
def simpan(n,a):   # premultiplied -> lurus, potong pinggir
    y,x=np.where(a[...,3]>20); a=a[y.min():y.max()+1,x.min():x.max()+1].copy(); al=np.maximum(a[...,3:],1)/255; a[...,:3]=np.minimum(a[...,:3]/al,255); cv2.imwrite(f'bahan/{n}.png',a.astype(np.uint8)); print(n,a.shape)
w=1728; s=w/1659; P,R=260,200; x0,y0=P+1395*s,R+1905*s; x1,y1=P+118*s,R-108*s; L=math.hypot(x1-x0,y1-y0); a=math.degrees(math.atan2(y1-y0,x1-x0))
M=cv2.getRotationMatrix2D((x0,y0),a+180,1); M[:,2]+=[L+120-x0,200-y0]; q=cv2.warpAffine(Pn,M,(int(L+240),400),flags=cv2.INTER_CUBIC); simpan('pensil',q)
X=int(L+120); u=int(270*s)
for n,(i,j) in dict(pensil_ujung=(0,120+u+14),pensil_batang=(120+u-34,X-int(210*s)+12),pensil_penghapus=(X-int(210*s)-14,q.shape[1])).items():
    c=np.zeros_like(q); c[:,i:j]=q[:,i:j]; simpan(n,c)
def over(b,t): return b*(1-t[...,3:]/255)+t
simpan('semeru',over(Pn,B))
B2=B.copy(); f=B2[2050+205:]; f[:]=np.where((np.arange(2255,H)[:,None,None]>=2262),0,f); simpan('semeru_tanpakaki',over(Pn,B2))
