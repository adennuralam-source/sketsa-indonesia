"""Adegan 3, "Sepiring nasi": dari piring mundur sampai ke sawah, lalu Pak Mitro."""
import sys,pathlib; _K=pathlib.Path(__file__).resolve().parents[3]; sys.path[:0]=[str(_K/'kode'),str(_K/'episode/02/kode')]
from latar import *
from sawah3d import Sawah
DUR=26.4; T=waktu(3); L=Layar(); M=Tokoh('mt','#7FA3BC','#8F5B3A',.9,grade=((1.02,.95,.86),(1.,.72,.35),.42)); SW=None; B=None
XP,XK,XT=960,-1500,-3820                                                              # letak piring, karung, truk di satu gulungan kertas
def uap(L,x,y,t,k=1.):
    for i in range(3): a=t*1.6+i*2.1; L.garis([(x+i*90-90+18*sin(a+j*1.1)*j/3,y-j*52) for j in range(5)],12*k,'#FFFFFF',.55+.2*sin(a))
def bulir(L,t,t0,t1,x0,y0,x1,y1,n=60,benih=3):
    r=np.random.default_rng(benih)
    for i in range(n):
        a=r.uniform(0,.5); u=(t-t0)/(t1-t0)*1.5-a; dy,p,rr=r.uniform(-60,60),r.uniform(160,420),r.uniform(0,6)
        if 0<u<1: L.tempel(BULIR(i%4),lerp(x0,x1,u)+dy,lerp(y0,y1,u)-4*p*u*(1-u)+dy*.6,.9,rr+t*9)
def s1(t):
    x=antara(t,(5.35,XP),(7.0,XP),(7.55,XK),(9.35,XK),(9.95,XT),(12.2,XT)); v=(antara(t+.02,(5.35,XP),(7.0,XP),(7.55,XK),(9.35,XK),(9.95,XT))-x)/.02; z=antara(t,(0,1.42),(2.6,1.16),(5.2,1.),(9.95,1.),(12.2,1.09))
    L.isi('#A96F42'); g=goncang(t,3.62,8,.3)
    with L.kamera(z,x,540,*g):
        L.tempel(JALAN('jalan2',langit='#F6D9A8',benih=8),XT,560); L.tempel(JALAN('jalan2',langit='#F6D9A8',benih=8),XK,560); L.tempel(MEJA(),XP-300,540); L.tempel(MEJA(),XP,540)
        L.c.save(); L.c.rectangle(-512,-200,26,1600); L.c.set_source_rgb(*hx(HITAM)); L.c.fill(); L.c.restore()
        m=lewat(t/.45); L.tempel(PIRING(),960,610+700*(1-m),1.02,byg=(18,30,.4)); 
        if t<7.6: uap(L,960,330,t)
        L.tempel(KARUNG('BERAS',True),XK+30,985,1.12+.02*sin(t*9)*(7.3<t<8.4),byg=(20,20,.35)); L.tempel(KARUNG('',False),XK-420,960,.8,-.05,byg=(20,20,.3)); L.tempel(KARUNG('',False,44),XK+480,975,.86,.04,byg=(20,20,.3))
        tb=(antara(t,(9.35,0),(9.95,0),(12.4,-170))); L.bulat(XT+tb,940,680,40,'#1A1008',al=.25); L.tempel(PIKAP(),XT+tb,955+3*sin(t*38),1.0,.004*sin(t*31))
        if t>9.9: [L.tempel(PUFF(i%5),XT+tb+720+((t*260+i*130)%520),930-((t*260+i*130)%520)*.12,.35+((t*260+i*130)%520)/700,al=.8*(1-((t*260+i*130)%520)/520)) for i in range(4)]
        bulir(L,t,6.75,7.75,XP,480,XK,420); bulir(L,t,9.2,10.2,XK,420,XT-150,500,benih=8)
        u=t-3.55
        if u>-.1: q=lin(-.1,.07,u); L.tempel(teks('RP 10.000',150,kertas='#FFC928'),1330,820,1+1.2*(1-q)**2,-.09,q,byg=(14,20,.4))
    if 5.6<t<12.4:
        a=ss(5.6,5.8,t); L.tempel(teks('MUNDUR',78),330,130,a,-.03,byg=(8,12,.3)); [L.garis([(120-i*52,130),(120-i*52+44,96),(120-i*52+44,164)],8,HITAM,a*(.4+.6*((int(t*5)+i)%2)),tutup=True,isi='#FFC928',halus=False) for i in(0,1)]
    if abs(v)>900: r=np.random.default_rng(int(t*30)); [L.garis([(X,y),(X+q,y)],r.uniform(3,9),'#FFFFFF',.55,halus=False) for X,y,q in zip(r.uniform(-200,W,26),r.uniform(0,H,26),r.uniform(300,900,26))]
def s2(t):
    global SW
    if SW is None: SW=Sawah(LBS)
    z=antara(t,(11.8,1.02),(15.9,1.10),(17.2,1.24),(24.,1.30)); fy=antara(t,(11.8,.50),(15.9,.50),(17.2,.53)); fx=antara(t,(11.8,.50),(15.9,.49),(17.2,.47),(24.,.48)); g=goncang(t,23.22,22,.45); g2=goncang(t,18.9,3,.2)
    SW.ke(L,t,z,fx,fy,g[0],g[1]); r=np.random.default_rng(2)
    for i in range(7): u=(t*.045+i*.13)%1; bx,by=300+u*1500,250+i%3*46+30*sin(u*9+i); f=sin(t*9+i*1.7)*9; L.garis([(bx-17,by-f),(bx,by),(bx+17,by-f)],4,'#2A2A33',.75)
    if t>15.7:                                                                         # Pak Mitro di pematang depan
        q=ss(15.75,16.5,t); y=1130+720*(1-q); L.c.save(); a=ss(18.4,18.8,t)*(1-ss(21.3,21.7,t)); sd=ss(22.9,23.25,t); rt='biasa' if t<18.5 else 'senang' if t<21.5 else 'biasa' if t<22.9 else 'takut' if t<24.2 else 'sedih'
        ki=(lerp(-225,-330,a),lerp(1050,640,a)-22*a*abs(sin(t*6.5))); kn=(lerp(225,330,a),lerp(1050,640,a)-22*a*abs(sin(t*6.5))); lp=-26*a*abs(sin(t*6.5))
        def ikat(L,A_,B_):
            for x_,y_,s in((*A_,-1),(*B_,1)): [L.garis([(x_+s*4,y_+120),(x_+j*7,y_-60),(x_+j*24,y_-230-abs(j)*-6),(x_+j*40+s*20,y_-250)],12,'#B8862B' if j%2 else '#E3B54A') for j in range(-4,5)]; [L.bulat(x_+j*40+s*22,y_-246,15,30,'#F2C860',6,rot=j*.2) for j in range(-4,5)]; L.garis([(x_-34,y_+22),(x_+34,y_+22)],20,'#8A3B2E')
        M.gambar(L,470,y+lp,.80,t,rt,ki,kn,pegang=ikat,bayang=False,kepala=(0,14*sd,0)); L.c.restore()
        kartu(L,'PAK MITRO','petani',1130,790,min(t-16.75,(21.7-t)*2),1.2)
    u=t-23.15
    if u>-.12: q=lin(-.12,.07,u); L.tabir('#1B2430',.20*ss(0,.4,u)); L.tempel(CAPS(),1330,440,.98*(1+1.3*(1-q)**2),-.10,q)
    if t>21.9: k=lewat((t-21.95)/.3); L.tempel(teks('17.00',170,kertas='#FFF7E2'),1330 if t<23.05 else 1330,190 if t>23 else 430,k*lerp(1,.8,ss(22.9,23.1,t)),.03,byg=(12,18,.4))
@lru_cache(None)
def CAPS():
    I=Image.new('RGBA',(980,360),(0,0,0,0)); d=__import__('PIL.ImageDraw',fromlist=['x']).Draw(I); d.rounded_rectangle((24,24,956,336),34,outline='#3A4450',width=26,fill=(236,238,240,235)); d.rounded_rectangle((62,62,918,298),18,outline='#3A4450',width=9); tulis(I,'DISITA',490,186,230,'#3A4450'); a=np.asarray(I).astype(np.float32); n=derau(360,980,5,4)*.4+derau(360,980,1.4,5)*.35; a[...,3]*=np.clip(1.2+n,.35,1); return Gbr(Image.fromarray(a.clip(0,255).astype(np.uint8)))
LBS=2240
def gambar(t):
    global B
    if t<11.75: s1(t)
    else:
        s2(t)
        if t<12.15:
            if B is None: s1(11.74); L.s.flush(); B=didih(L.a.copy(),11.74); s2(t)
            sobek(L,B,(t-11.75)/.4)
    for t0 in(0,):
        if 0<=t-t0<.1: L.tabir('#FFFFFF',.5*(1-(t-t0)/.1))
    L.s.flush(); return L.a
if __name__=='__main__':
    if sys.argv[1]=='foto': X=sys.argv[2:]; foto(gambar,X,'a03'); lembar_foto('a03',X)
    else: rekam(gambar,'a03',DUR,int(sys.argv[2]),int(sys.argv[3]))
