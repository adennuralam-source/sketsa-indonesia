"""Sisipan adegan 16: sawahnya selamat, dan lukisannya nggak merah lagi."""
import sys,pathlib; _K=pathlib.Path(__file__).resolve().parents[3]; sys.path[:0]=[str(_K/'kode'),str(_K/'episode/02/kode')]
from tokoh import *
from adegan03 import CAPS
from adegan07 import tanah,rumahk
DUR=15.6; T19=waktu(19); L=Layar(); K=semua(((.96,.84,.80),(1.,.70,.36),.45)); KP=semua()
def sore(L,x=960): L.tempel(SAWAH2('sawah_sore',langit='#F6A56A',jauh='#C98F5E',padi=('#E9A93A','#D08A2B'),gn='#7E5A7C'),x,560)
def papan(L,x,y,rot,k=1.):
    c=L.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); L.garis([(0,0),(0,-430)],52,HITAM,halus=False); L.garis([(0,0),(0,-430)],26,'#6B747C',halus=False); L.tempel(CAPS(),0,-500,.62,0); c.restore()
def s_cabut(t):
    L.isi('#F6A56A'); cb=1.95; u=t-cb; z=antara(t,(0,1.06),(1.7,1.12),(4.9,1.02)); g=goncang(t,cb,8,.25)
    with L.kamera(z,antara(t,(0,960),(4.4,980)),560,*g):
        sore(L); L.garis([(-300,930),(960,920),(2300,932),(2300,1400),(-300,1400)],14,HITAM,tutup=True,isi='#B98A5A',halus=False); tr=ss(.9,1.8,t); X=1130
        if u<0: papan(L,X+2.6*sin(t*44)*tr,1010,.05*sin(t*30)*tr,1.28)
        else: papan(L,X+620*u,1010-760*u+1150*u*u,4.6*u,1.28) if u<1.5 else None; debu(L,X,1010,u,.7,7,3,'#D9B98A',300,.8)
        x=antara(t,(0,520),(.8,905)); lk=(t*2)%1 if t<.8 else None; K['mt'].gambar(L,x,1030,.56,t,'yakin' if t<2.1 else 'senang',(-215,1050) if u>=0 or t<.8 else (-60,900),((215,1050) if t<.8 else (330,850+20*sin(t*30)) if u<0 else (330,560-24*abs(sin(t*7)))),langkah=lk,miring=-.05*tr*(u<0)); K['sm'].gambar(L,1660,1050,.52,t,'biasa',angin=1.); kret(L,1430,1050,.22,t,'senang','sorak' if u>0 else 'lambai',lompat=60*abs(sin(t*6))*(u>0))
    if t<3.4: L.tempel(teks('17.05',150),300,190,lewat((t-.35)/.3) if t>.35 else 0,-.04,byg=(10,14,.35))
def s_lukis(t):
    u=t-4.55; L.isi('#F6A56A'); q=ss(9.0,9.6,t); sx=cos(pi*q); a=t*10
    with L.kamera(antara(t,(4.55,1.03),(8.4,1.08),(9.8,1.12),(10.6,1.8)),antara(t,(4.55,960),(9.8,900),(10.6,830)),antara(t,(4.55,540),(9.8,540),(10.6,500))):
        sore(L); L.garis([(-300,930),(960,920),(2300,932),(2300,1400),(-300,1400)],14,HITAM,tutup=True,isi='#B98A5A',halus=False); K['mt'].gambar(L,330,1000,.50,t,'biasa',(-215,1050),(230,1000)); [L.tempel(KARUNG('',False,b),x,1000,.42,byg=(10,12,.25)) for x,b in((120,31),(520,44))]
        K['sm'].gambar(L,1500,1050,.58,t,'biasa',pensil=False,kiri=(-330+16*sin(a),900+20*cos(a*1.3)) if q<.1 else (-300,1000),pegang=lambda L,A_,B_:L.tempel(PENSIL_T(),A_[0],A_[1],.62,pi-.30+(.05*sin(a) if q<.1 else -.6)),kepala=(-12*(1-q),0,-.02)); kanvas(L,900,850,.80,lambda L:isi(L,t),sx,belakang=sx>0)
def isi(L,t):
    L.tempel(KERTAS('#FFF9E8','kertas_kanvas'),0,0,.5); L.c.save(); L.c.scale(.47,.47); L.c.translate(-960,-600); lukisan(L,t); L.c.restore()
def lukisan(L,t):
    """susunan yang sama dengan adegan 7, tanpa satu pun tangan"""
    L.garis([(-400,905),(300,898),(960,908),(1700,900),(2500,906)],13); [L.garis([(x,905+(x*7)%60+20),(x+50,905+(x*7)%60+20)],6,'#8C7B5C') for x in range(-200,2300,130)]
    for i in range(24): x=60+i*80; L.garis([(x,900),(x+6,850),(x+26,835)],7,'#C09A3A'); L.bulat(x+30,838,8,16,'#EBC25A',4,rot=.5)
    rumahk(L,1560,890,1.25); karung(L,360,985,.60)
    def cangkul(L,A_,B_): L.garis([(B_[0]+10,B_[1]-330),(B_[0]-6,B_[1]+330)],32,HITAM,halus=False); L.garis([(B_[0]+10,B_[1]-330),(B_[0]-6,B_[1]+330)],14,'#9A6238',halus=False); L.garis([(B_[0]-10,B_[1]-330),(B_[0]+130,B_[1]-320),(B_[0]+150,B_[1]-250),(B_[0]-6,B_[1]-286)],13,HITAM,tutup=True,isi='#9AA3A8',halus=False)
    KP['mt'].gambar(L,900,1000,.62,t,'senang' if t>11.6 else 'biasa',(-215,1050),(330,960),pegang=cangkul,bayang=False)
def s_penuh(t):
    L.isi('#FFF9E8'); z=antara(t,(10.6,1.35),(12.6,1.0),(15.6,.96))
    with L.kamera(z,960,560):
        L.tempel(KERTAS('#FFF9E8','kertas_kanvas'),960,560,1.35); lukisan(L,t); r=np.random.default_rng(5)
        for i in range(40): f=r.uniform(0,9); v=(t*r.uniform(.10,.2)+f)%1; L.bulat(r.uniform(0,W),1000-900*v,r.uniform(2,6),None,'#FFD35D',al=.8*sin(pi*v)*ss(11.5,12.5,t))
def gambar(t):
    (s_cabut if t<5.0 else s_lukis if t<10.6 else s_penuh)(t)
    if t>15.3: L.tabir('#0C0808',ss(15.3,15.58,t)*.0)
    for t0 in(5.0,10.6):
        if 0<=t-t0<.1: L.tabir('#FFFFFF',.4*(1-(t-t0)/.1))
    L.s.flush(); return L.a
if __name__=='__main__':
    if sys.argv[1]=='foto': X=sys.argv[2:]; foto(gambar,X,'a19'); lembar_foto('a19',X)
    else: rekam(gambar,'a19',DUR,int(sys.argv[2]),int(sys.argv[3]))
