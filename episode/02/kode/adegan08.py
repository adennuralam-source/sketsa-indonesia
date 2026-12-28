"""Adegan 8, "Semua orang diam"."""
import sys,pathlib; _K=pathlib.Path(__file__).resolve().parents[3]; sys.path[:0]=[str(_K/'kode'),str(_K/'episode/02/kode')]
from tokoh import *
DUR=24.6; T=waktu(8); L=Layar(); K=semua(); KS=semua(((.92,.70,.72),(1.,.62,.28),.5)); B={}
TRUK=lru_cache(None)(lambda g=None:(Gbr(A+'benda/truk.png',j=(832,930)) if not g else Gbr(A+'benda/truk.png',j=(832,930)).warnai((.80,.62,.66),(1.,.62,.28),.5,sumber=(1,-.6))))
from adegan07 import rumahk
SARUNG=None
def sarung():
    global SARUNG
    if SARUNG is None:
        L_=Lembar(980,760,71); p=[(40,60),(300,34),(640,60),(940,40),(952,420),(930,700),(700,672),(480,712),(250,676),(56,716),(30,380)]; warnai(L_,p,'#A8573F',luber=0,dasar=.95); m=topeng(L_,p); a=L_.pil(); d=Image.new('RGBA',a.size,(0,0,0,0)); q=__import__('PIL.ImageDraw',fromlist=['x']).Draw(d)
        for x in range(0,980,92): q.rectangle((x,0,x+38,760),fill=(90,36,26,130))
        for y in range(0,760,92): q.rectangle((0,y,980,y+38),fill=(90,36,26,130))
        z=np.array(d); z[...,3]=(z[...,3]*np.clip(m,0,1)).astype(np.uint8); a.alpha_composite(Image.fromarray(z)); J=Lembar(980,760,72); J.bentuk(p,None,16); [J.garis([(x,60),(x+14,300),(x-10,690)],9,alfa=.35) for x in(210,430,690,840)]; a.alpha_composite(J.pil()); SARUNG=Gbr(a,j=(490,60))
    return SARUNG
def isi_merah(L):
    L.tempel(KERTAS('#FFF9E8','kertas_kanvas'),0,0,.5); L.c.save(); L.c.scale(.47,.47); L.c.translate(-960,-560); JL_(L); L.c.restore()
def JL_(L):
    import adegan07 as a7
    for i,(x,y) in enumerate(a7.RM): rumahk(L,x,y+60,.62)
    a7.JL.gambar(L,99); L.tempel(GUDANG(True),960,740,.21)
def s_a(t):
    L.isi('#FBE3B0'); q=lin(.55,1.35,t); r=ss(1.35,1.6,t); z=antara(t,(0,1.04),(2.9,1.08),(3.6,1.34),(6.6,1.42)); fx=antara(t,(2.9,960),(3.6,1120)); fy=antara(t,(2.9,540),(3.6,560))
    with L.kamera(z,fx,fy):
        L.tempel(SAWAH2(),960,500); L.garis([(-300,930),(960,920),(2300,932),(2300,1400),(-300,1400)],14,HITAM,tutup=True,isi='#C9A66B',halus=False); kanvas(L,620,830,.92,isi_merah)
        if q>0: e=lerp(0,1,ss(0,1,q)); L.tempel(sarung(),lerp(1250,620,e),lerp(330,232,e)-160*sin(pi*e),.90,.35*(1-e)+.012*sin(t*2.6),sy=lerp(.45,1.,ss(.5,1,q)),byg=(10,14,.3))
        K['sm'].gambar(L,1640,1050,.56,t,'biasa',angin=.7); x=antara(t,(0,1900),(.75,1120),(6.6,1120)); lk=(t*2.4)%1 if t<.75 else None; tl=.10*sin(t*2.2)*(t>2.9)
        K['mt'].gambar(L,x,1050,.60,t,'takut' if t<3.4 or int(t*1.1)%3==0 else 'sedih',(lerp(-215,-360,ss(.4,.9,t)*(1-ss(2.2,2.7,t))),lerp(1050,720,ss(.4,.9,t)*(1-ss(2.2,2.7,t)))),(lerp(215,40,ss(3.4,3.8,t)),lerp(1050,742,ss(3.4,3.8,t))),langkah=lk,kepala=(26*sin(t*2.2)*(t>2.6),0,tl)); keringat(L,x,600,t,1.4,.8,2,190)
def s_b(t):
    """dulu ada yang protes"""
    L.isi('#E6E4DC'); q=ss(9.3,9.6,t); g=goncang(t,11.35,20,.45); z=antara(t,(6.6,1.),(9.2,1.06),(12.9,1.1))
    with L.kamera(z,960,540,*g):
        L.tempel(KERTAS('#DAD6CC','kertas_dulu'),960,540,1.1); L.tempel(GUDANG(False),1120,960,.80); L.garis([(-200,962),(960,954),(2200,964)],14)
        if t<9.45:
            a=abs(sin(t*7)); K['t3'].gambar(L,430,1010,.60,t,'yakin',(-230,1000),(250,470-40*a),kepala=(0,0,.03*sin(t*7))); L.tempel(teks('INI NGGAK ADIL!',74),560,190,lewat((t-7.7)/.3) if t>7.7 else 0,-.05+.02*sin(t*7),byg=(8,12,.3))
        else:
            h=ss(11.2,11.35,t); K['t3'].gambar(L,430,1010+20*h,.60,t,'sedih' if t<11.3 else 'takut',(-230,1050),(230,1050),gepeng=1-.22*h,miring=.05*h); n='4 JUTA' if t<11.2 else '8 JUTA'; u=t-11.2
            if t<11.2: L.tempel(teks('4 JUTA',110,'#F4F1E8','#3C444B'),430,210,lewat((t-9.7)/.3) if t>9.7 else 0,-.03,byg=(10,14,.35))
            else: w_=lin(0,.15,u); L.tempel(teks('8 JUTA',210,'#F4F1E8','#3C444B'),430,lerp(-120,340,w_*w_),1,-.03,byg=(12,18,.4)); debu(L,430,1010,u-.15,.9,9,4,'#BDB8AA',420,.8)
            if t<10.9: L.tempel(teks('BESOKNYA',84),1230,150,lewat((t-9.55)/.3),.02,byg=(8,12,.3))
RD=[(230,700,1.15),(620,660,1.),(980,690,1.1),(1350,655,1.),(1720,705,1.15)]
def s_c(t):
    """jendela menutup satu per satu"""
    L.isi('#C8605A')
    with L.kamera(1.02+.012*(t-12.9),960,540):
        L.tempel(SENJA(),760,520); L.garis([(-300,900),(960,890),(2300,902),(2300,1400),(-300,1400)],14,HITAM,tutup=True,isi='#7E6246',halus=False)
        for i,(x,y,k) in enumerate(RD):
            t0=13.35+i*.42; q=ss(t0,t0+.14,t); g=2.5*math.exp(-max(0,t-t0-.14)*9)*sin(t*70) if t>t0+.14 else 0; y=905; x=x+g; w,h=150*k,250*k; L.garis([(x-w,y),(x-w,y-h),(x+w,y-h),(x+w,y)],15,HITAM,tutup=True,isi='#B98C5F',halus=False); L.garis([(x-w*1.3,y-h+16),(x-w*.55,y-h-130*k),(x+w*.55,y-h-130*k),(x+w*1.3,y-h+16)],15,HITAM,tutup=True,isi='#7E3F2C',halus=False)
            wx,wy,ww,wh=x-30*k,y-h*.60,72*k,66*k; L.garis([(wx-ww,wy-wh),(wx+ww,wy-wh),(wx+ww,wy+wh),(wx-ww,wy+wh)],13,HITAM,tutup=True,isi='#FFE08A' if q<1 else '#3A2A22',halus=False)
            if q<1:
                n=('t1','t2',None,'t3','t1')[i]; L.c.save(); L.c.rectangle(wx-ww+6,wy-wh+6,2*ww-12,2*wh-12); L.c.clip()
                if n: L.tempel(KS[n].p('k_sedih'),wx,wy+30*k+866*.20,.20)
                L.c.restore(); L.tempel(KABUT(128,'#FFD873'),wx,wy,1.5*k,0,.30*(1-q))
            for s_ in(-1,1): L.garis([(wx+s_*ww,wy-wh),(wx+s_*ww*lerp(1.95,.02,q),wy-wh-(10*(1-q))),(wx+s_*ww*lerp(1.95,.02,q),wy+wh+(10*(1-q))),(wx+s_*ww,wy+wh)],12,HITAM,tutup=True,isi='#6E4527',halus=False)
        KS['mt'].gambar(L,960,1130,.52,t,'sedih',(-215,1050),(215,1050),kepala=(14*sin(t*1.6),4,.04*sin(t*1.6)))
def s_d(t):
    """karung terakhir, lalu berangkat"""
    L.isi('#C8605A'); u=t-17.1; jl=antara(t,(17.1,1500),(18.6,1180),(20.6,1180),(21.4,1060)); ak=ss(18.9,19.6,t); tr=ss(20.3,20.75,t); kr=0 if t<22.2 else -(t-22.2)**2*330; z=antara(t,(17.1,1.12),(20.6,1.0),(24.6,1.))
    if t>21.9: z=.95+.01*(t-21.9)
    with L.kamera(z,960,560):
        L.tempel(SENJA(),760,520,1.08); L.garis([(-300,900),(960,890),(2300,902),(2300,1400),(-300,1400)],14,HITAM,tutup=True,isi='#7E6246',halus=False); gy=(4*sin(t*31) if t>21.9 else 0)
        L.tempel(GUDANG(True),1690,902,.20,al=ss(21.6,22.4,t)*0); L.bulat(560-kr,1005,640,34,'#120A08',al=.35)
        kx,ky=(1330,1000) if ak<=0 else (lerp(1330,jl,ak),lerp(1000,560,ak)-120*sin(pi*ak)); 
        if tr>0: kx,ky=lerp(jl,180-kr,tr),lerp(560,395,tr)-230*sin(pi*tr)
        if tr>=1: KS_K(L,180-kr,418+gy,.36)
        if t<21.9: KS['mt'].gambar(L,1580,1030,.50,t,'sedih' if t<20.8 else 'takut',(-215,1050),(215,1050))
        else: KS['mt'].gambar(L,716-kr,446+gy,.36,t,'datar',(-215,1010),(215,1010),bayang=False)
        L.tempel(TRUK(1),560-kr,1015+gy,.94)
        lk=(t*1.6)%1 if t<18.6 else None; ag=ak>0 and tr<1
        if t<21.9: KS['sm'].gambar(L,jl,1045,.50,t,'biasa',langkah=lk,pensil=True,kiri=(-250,330) if ag else None,kanan=(250,330) if ag else None,tekuk=(70,70),angin=.9)
        if tr<1: KS_K(L,kx,ky if ak>0 else 1010,.46,-.06*sin(pi*tr)*10)
        for i in range(5):
            v=(t*2.4+i*.2)%1
            if t>22.3: L.tempel(PUFF(i,'#A98A6A'),-150-kr-v*240,985-v*60,.4+.7*v,al=(1-v)*.9)
        if t>21.9: KS['sm'].gambar(L,932-kr,478+gy+272*.29,.29,t,'biasa',angin=1.6,bayang=False,kaki=False)
    if t>24.2: L.tabir('#000000',ss(24.2,24.6,t)*.0)
def KS_K(L,x,y,k,rot=0.): L.tempel(_ks(),x,y,k,rot,byg=(10,12,.3))
@lru_cache(None)
def _ks(): return KARUNG('').warnai((.86,.68,.66),(1.,.62,.28),.5)
BAB=[(0,s_a),(6.55,s_b),(12.9,s_c),(17.05,s_d)]
def gambar(t):
    i=max(k for k,(a,_) in enumerate(BAB) if t>=a); BAB[i][1](t)
    if i in(1,2) and t-BAB[i][0]<.28:
        if i not in B: BAB[i-1][1](BAB[i][0]-.001); L.s.flush(); B[i]=didih(L.a.copy(),t); BAB[i][1](t)
        sobek(L,B[i],(t-BAB[i][0]+.02)/.28)
    L.s.flush(); return L.a
if __name__=='__main__':
    if sys.argv[1]=='foto': X=sys.argv[2:]; foto(gambar,X,'a08'); lembar_foto('a08',X)
    else: rekam(gambar,'a08',DUR,int(sys.argv[2]),int(sys.argv[3]))
