"""Adegan 4, judul: tujuh tangan merah mencengkeram judulnya satu per satu."""
import sys,pathlib; _K=pathlib.Path(__file__).resolve().parents[3]; sys.path[:0]=[str(_K/'kode'),str(_K/'episode/02/kode')]
from latar import *
DUR=4.8; L=Layar()
def _latar():
    I=polos(W+300,H+170,'#2C3A3A',12,6,.5); w,h=I.size; L_=Lembar(w,h,13); r=L_.r; p=[(-40,900),(400,872),(900,896),(1500,868),(w+40,892),(w+40,h+40),(-40,h+40)]; warnai(L_,p,'#4A3323',sudut=6,luber=0,dasar=.9); L_.bentuk(p,None,15)
    for _ in range(70): x,y=r.uniform(0,w),r.uniform(930,h-20); L_.garis([(x,y),(x+r.uniform(30,90),y+r.uniform(-6,6))],7,'#2E1E14')
    for x in np.arange(30,w,78): [L_.garis([(x+d,890),(x+d*2.1,890-r.uniform(50,110)),(x+d*4+10,890-r.uniform(90,150))],9,'#B98C33' if d%2 else '#7C6A2A') for d in(-7,0,7)]
    I.alpha_composite(L_.getar(.7,12).pil()); return I
LJ=lru_cache(None)(lambda:Gbr(simpan('judul',_latar)))
HR=[(300,470),(575,452),(850,470),(1110,450),(1380,470),(1640,455),(960,700)]
def huruf(L,t):
    for j,(kt_,y,t0) in enumerate((('TUJUH',360,.10),('TANGAN',650,.35))):
        f=fon(330); w=[f.getlength(c)*.98 for c in kt_]; x=W/2-sum(w)/2
        for i,c in enumerate(kt_):
            g=HF(c); u=(t-t0-i*.045)/.34; m=lewat(u,2.); s=sum(1 for n in range(7) if t>TT[n]); go=3.5*math.exp(-min([t-q for q in TT if t>=q]+[9])*9); r=np.random.default_rng(int(t*24)*10+i+j*7)
            if u>0: L.tempel(g,x+w[i]/2+r.normal(0,go),y-900*(1-m)+r.normal(0,go),1,.02*sin(t*2+i+j)+(-.03,.02,.035,-.02,.03,-.035)[i],byg=(12,18,.5))
            x+=w[i]
@lru_cache(None)
def HF(c): I=Image.new('RGBA',(420,480),(0,0,0,0)); tulis(I,c,210,240,330,'#FFF3D2',22,'#15110E'); return Gbr(I)
TT=(.62,.76,.90,1.04,1.18,1.32,1.50)
TGN=[((60,1150),(505,410),.16,-.15,1),((760,1160),(770,232),.05,None,0),((1860,1150),(1420,400),-.16,pi+.15,1),((280,1170),(425,690),.10,-.05,1),((1160,1160),(1165,226),-.05,None,0),((1640,1170),(1492,690),-.10,pi+.05,1),((960,1190),(965,212),.03,None,0)]   # dasar, tujuan, lengkung, arah tangan, di depan huruf
def gambar(t):
    L.isi('#2C3A3A'); g=goncang(t,1.5,10,.3); g2=goncang(t,2.52,16,.5); z=1.0+.012*t
    with L.kamera(z,960,540,g[0]+g2[0],g[1]+g2[1]):
        L.tempel(LJ(),960,540); q=ss(.5,1.6,t); L.tempel(KABUT(128,'#D8281F'),960,1000,9,0,.30*q*(1+.15*sin(t*6)),sy=.42)
        for depan in(0,1):
            if depan: huruf(L,t)
            for n,(B_,T_,lk,ar,dp) in enumerate(TGN):
                if dp==depan: u=(t-TT[n]+.02)/.16; tangan_merah(L,B_,T_,lewat(u,.8) if u>0 else 0,1.05,lk,ss(.10,.24,t-TT[n]),t,isi='#5A1512',arah=ar); debu(L,B_[0],1010,t-TT[n]+.1,.45,5,n,'#6B4A33',200,.6)
        if t>2.5: L.tempel(teks('EPISODE 2',92,kertas='#FFC928'),960,945,lewat((t-2.52)/.3),-.02,byg=(10,14,.5))
    if t<.1: L.tabir('#FFFFFF',.7*(1-t/.1))
    if t>DUR-.25: L.tabir('#000000',ss(DUR-.25,DUR-.02,t))
    L.s.flush(); return L.a
if __name__=='__main__':
    if sys.argv[1]=='foto': X=sys.argv[2:]; foto(gambar,X,'a04'); lembar_foto('a04',X)
    else: rekam(gambar,'a04',DUR,int(sys.argv[2]),int(sys.argv[3]))
