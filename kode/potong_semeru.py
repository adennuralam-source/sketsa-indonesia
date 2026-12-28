"""Semeru desain baru: hapus latar krem dari gambar acuan, simpan transparan.
python3 potong_semeru.py <gambar acuan.jpg> <hasil.png>"""
import sys,cv2,numpy as np
im=cv2.imread(sys.argv[1]); h,w=im.shape[:2]
bg=np.median(im[:40,:40].reshape(-1,3),0); d=np.abs(im.astype(int)-bg).max(2)
m=(d<26).astype(np.uint8)
n,lab=cv2.connectedComponents(m,connectivity=4)                 # latar = yang menyambung ke tepi
tepi=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
luar=np.isin(lab,list(tepi))
for k in range(1,n):                                             # celah di antara kaki dan helai topi, bukan lilitan putih
    if k in tepi: continue
    ys,xs=np.where(lab==k)
    if len(ys)>150 and np.abs(im[ys,xs].astype(int)-bg).mean()<4 and ys.mean()>1230: luar|=lab==k
a=np.where(luar,0,255).astype(np.uint8); a=cv2.erode(a,np.ones((3,3),np.uint8)); a=cv2.GaussianBlur(a,(0,0),.9)
# buang bocoran krem di tepi: tepi memakai warna garis
t=(a>0)&(a<250); out=im.copy(); out[t]=(23,24,26)
ys,xs=np.where(a>0); p=12; y0,y1,x0,x1=max(0,ys.min()-p),ys.max()+p,max(0,xs.min()-p),xs.max()+p
cv2.imwrite(sys.argv[2],np.dstack([out,a])[y0:y1,x0:x1]); print(x1-x0,y1-y0)
