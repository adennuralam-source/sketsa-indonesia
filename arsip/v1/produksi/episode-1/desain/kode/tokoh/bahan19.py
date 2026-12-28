"""Siapkan potongan Semeru 19 tahun dari desain final: kepala tanpa isi wajah (alis, mata, mulut digambar ulang di tempat yang sama supaya bisa berubah raut), kepala belakang, sandal, dan motif selendang. Hasil di bahan/"""
import numpy as np,cv2
B=np.load('../adegan/semeru.npz')['badan'].astype(np.float32); H,W=B.shape[:2]; yy,xx=np.mgrid[:H,:W]
def simpan(n,a): al=np.maximum(a[...,3:],1)/255; o=a.copy(); o[...,:3]=np.minimum(o[...,:3]/al,255); cv2.imwrite(f'bahan/{n}.png',o.clip(0,255).astype(np.uint8)); print(n,a.shape)
# kepala: semua di atas garis dagu
gx=[0,850,900,955,1060,1150,1200,1240,W]; gy=[1266,1266,1275,1285,1288,1284,1275,1264,1264]; m=(yy<np.interp(xx[0],gx,gy)[None]).astype(np.float32); m=cv2.GaussianBlur(m,(5,5),0); K=B*m[...,None]
# isi wajah jadi kulit polos
wajah=np.zeros((H,W),np.uint8); cv2.ellipse(wajah,(1055,985),(318,272),0,0,360,1,-1)
gel=(B[...,:3].max(2)<120)&(B[...,3]>200); n,l,st,_=cv2.connectedComponentsWithStats((gel&(yy>870)).astype(np.uint8)); 
hapus=np.zeros((H,W),np.uint8); q=lambda *p:cv2.fillPoly(hapus,[np.array(p,np.int32)+[500,950]],1)
q((288,2),(300,-34),(330,-34),(470,22),(515,52),(520,110),(480,195),(360,195),(355,90),(290,40)); q((580,60),(640,24),(790,-34),(815,-26),(818,2),(815,40),(735,90),(735,195),(612,195),(612,105),(580,100)); q((440,248),(645,248),(645,300),(440,300))
q((262,205),(258,168),(330,146),(352,195),(350,262),(330,268),(300,250)); q((722,215),(740,180),(800,170),(845,176),(838,205),(800,248),(760,268),(725,250))
kul=(np.abs(B[...,:3]-B[1130,1050,:3]).max(2)<16)&(wajah>0)&(hapus==0)&(B[...,3]>250); ys,xs=np.where(kul); s=slice(None,None,97); f=lambda x,y:np.stack([np.ones_like(x),x,y,x*y,x*x,y*y],-1); nx,ny=(xs[s]-1055)/300.,(ys[s]-1050)/200.; c=np.linalg.lstsq(f(nx,ny),B[ys[s],xs[s],:3],rcond=None)[0]; isi=f((xx-1055)/300.,(yy-1050)/200.)@c; print('kulit',isi[1130,1050][::-1].round())
isi+=cv2.GaussianBlur(np.random.default_rng(1).normal(0,1,(H,W)).astype(np.float32),(0,0),2)[...,None]*3; hm=cv2.GaussianBlur((hapus*255).astype(np.uint8),(7,7),0)[...,None]/255.; K[...,:3]=K[...,:3]*(1-hm)+isi*hm
# garis pinggir wajah digambar lagi di tempat tiga garis pipi dan rona menyentuhnya
def garis(pts,w):
    t=np.zeros((H,W),np.uint8); cv2.polylines(t,[np.array(pts,np.int32)+[500,950]],False,255,w,cv2.LINE_AA); t=t[...,None]/255.; K[...,:3]=K[...,:3]*(1-t)+np.array([23,20,20])*t
def poni(p):   # ujung poni yang tertutup alis digambar lagi
    p=np.array(p,np.int32)+[710,830]; t=np.zeros((H,W),np.uint8); cv2.fillPoly(t,[p],255,cv2.LINE_AA); t=t[...,None]/255.; K[...,:3]=K[...,:3]*(1-t)+np.array([20,138,255])*t; t=np.zeros((H,W),np.uint8); cv2.polylines(t,[p],False,255,19,cv2.LINE_AA); t=t[...,None]/255.; K[...,:3]=K[...,:3]*(1-t)+np.array([23,20,20])*t
poni([(152,80),(189,130),(238,84)]); poni([(462,76),(514,128),(540,84)])
garis([(222,130),(236,170),(256,206),(284,238),(318,262),(352,282)],28); garis([(872,118),(858,160),(838,196),(808,228),(775,252),(735,276)],28)
simpan('sm_kepala',K[150:1300,150:1900])
# kepala belakang: topi dibalik, tambalan dan lambang (ada di depan) ditutup jerami dan pita
T=cv2.imread('bahan/topi.png',-1); jr=T[330,560,:3].astype(int).tolist(); hj=np.median(T[400:540,700:800,:3].reshape(-1,3),0).astype(int).tolist(); poli=lambda p,k:cv2.fillPoly(T,[np.array(p,np.int32)],(*k,255),cv2.LINE_AA); ga=lambda p,k,w:cv2.polylines(T,[np.array(p,np.int32)],False,(*k,255),w,cv2.LINE_AA)
poli([(764,85),(995,45),(1040,268),(808,300)],jr); ga([(752,111),(800,114),(860,111),(930,101),(1010,83),(1040,74)],(20,20,23),24)
for a,b,c,d in((800,176,880,170),(930,160,1000,150),(800,238,880,230),(930,222,1005,208)): ga([(a,b),(c,d)],(34,140,206),14)
poli([(806,398),(990,390),(990,556),(806,562)],hj); cv2.imwrite('bahan/sm_topi_belakang.png',T[:,::-1])
# motif selendang, ubin cermin supaya sambungannya mulus
u=B[1600+175:1600+345,850+176:850+222,:3]; u=np.concatenate([u,u[:,::-1]],1); u=np.concatenate([u,u[::-1]],0); cv2.imwrite('bahan/sm_selendang.png',u.clip(0,255).astype(np.uint8)); print('ubin',u.shape)
# sandal
for n,(a,b,c,d) in dict(sm_sandal_ki=(0,0,0,0),sm_sandal_ka=(1,0,0,0)).items():
    x0,x1=(735,1021) if not a else (1099,1385); g=B[2268:2392,x0:x1].copy(); simpan(n,g)
v=lambda n,a:cv2.imwrite(f'/tmp/kerja/p4/{n}.jpg',(a[...,:3]+(255-a[...,3:])*np.array([.9,.6,.9])).clip(0,255).astype(np.uint8))
v('kep',K[150:1300,150:1900]); v('sandal',B[2150:2420,650:1450]); v('selendang',B[1600:2130,850:1300]); 
for n,(x,y) in dict(kuning_atas=(800,1330),kuning_tengah=(720,1500),oranye=(700,2050),hitam=(990,1450),celana=(1000,2150),hijau=(900,700),jerami=(900,560)).items(): print(n,B[y,x,:3][::-1])
