"""Adegan 13, "Batu lima belas kilo": Coret menunjuk, satu jari menggambar."""
import sys,pathlib; _K=pathlib.Path(__file__).resolve().parents[3]; sys.path[:0]=[str(_K/'kode'),str(_K/'episode/02/kode')]
from adegan12 import *
from adegan12 import tuple_hex
DUR=33.9; T13=waktu(13); K2=semua(SEN)
KB=Kam3
def s_coret(t):
    p=Pentas(L,antara(t,(0,1.05),(1.3,1.30),(3.0,1.30),(4.3,1.12)),antara(t,(0,900),(1.3,640),(3.0,760),(4.3,960)),antara(t,(0,600),(1.3,650),(4.3,600)))
    with p.latar(): L.tempel(BG('samping',terang=.92),W/2,H/2); sinar(L,t,.42); L.tabir('#1A1420',.12)
    with p.depan():
        berserak(L); terbaring(L,K['sm'],1430,815,.54,t,'sedih' if t<2.2 else 'biasa' if t>2.7 else 'lebar',-1,.80); L.tempel(teks('43.000',210,'#F4F1E8','#3C444B'),1235,690,.62,-.03,byg=(12,18,.4))
        # mengintip dari topi, lompat, jadi panah
        if t<1.25: q=lewat((t-.35)/.4) if t>.35 else 0; kret(L,800,705+70*(1-q),.24*max(.01,q),t,'tanya' if 0 else 'kaget' if t<.9 else 'takut','lambai',lompat=-1)
        elif t<2.35: u=lin(1.25,1.95,t); kret(L,lerp(800,470,u),lerp(705,1010,u),.26,t,'kaget','sorak',lompat=260*4*u*(1-u) if u<1 else 0)
        else:
            u=t-3.15; hp=abs(sin(t*6.2))*46*(t>3.4); 
            if u<0: kret(L,470,1010,.26,t,'senang','sorak',lompat=0)
            else: q=lewat(u/.3,2.4); kret(L,470+70*sin(t*3.1)*(t>3.5),1010,.42*q,t,'senang',ubah='panah',lompat=hp,rot=-.10); [L.garis([(470+cos(a)*(120+300*u),900+sin(a)*(120+300*u)),(470+cos(a)*(170+420*u),900+sin(a)*(170+420*u))],11,'#FFD35D',max(0,1-u*2.4)) for a in np.linspace(0,2*pi,12,endpoint=False)] if u<.42 else None
    motes(L,t,60,.6,'#E8C98F',9,-14)
def s_juragan(t):
    u=t-4.75; hp=abs(sin(t*5.2)); g=0; p=Pentas(L,1.22+.05*u,1180,500)
    with p.latar(): gudang_depan(L,t,.02,karung_isi(6),None)
    with p.depan():
        def batu_(L,a,b): L.tempel(BATU('10'),b[0],b[1]-70-150*hp,1.55,.12*sin(t*5.2),byg=(6,8,.3))
        K2['jr'].gambar(L,1330,1150,.92,t,'gigi' if t<6.3 else 'biasa',(-330,1000),(330,760),depan=batu_,tekuk=(70,70))
        x=690+50*sin(t*6); kret(L,x,560,.62,t,'senang',ubah='panah',lompat=-1,rot=-.04); L.garis([(x+230,520),(x+330,506)],16,'#FFD35D'); L.garis([(x+230,570),(x+330,570)],16,'#FFD35D')
    if u<.1: L.tabir('#FFFFFF',.5*(1-u/.1))
DB='#EADFC2'
SB=Nyala([[[(760,360),(1160,360),(1210,800),(960,846),(710,800),(760,360)],15,DB,8.6,10.5],[[(860,360),(856,270),(960,214),(1064,270),(1060,360)],15,DB,10.5,11.2],[[(880,500),(880,690)],22,DB,11.4,11.7],[[(850,528),(880,500)],22,DB,11.35,11.42],[[(1010,500),(960,540),(958,650),(1010,694),(1064,650),(1062,540),(1010,500)],22,DB,11.8,12.6]],False)
BM=Nyala([[[(800,430),(1120,430),(1150,760),(770,760),(800,430)],20,'#D8281F',13.95,14.5],[[(830,480),(1090,730)],13,'#D8281F',14.45,14.6],[[(960,450),(1120,600)],13,'#D8281F',14.5,14.65],[[(790,600),(930,740)],13,'#D8281F',14.55,14.7]])
def jari(L,x,y,t):
    """tangan dengan satu jari menggambar"""
    ku=tuple_hex(K['sm'].ku); hx_,hy=x-190,y+86; j_=[(hx_-40,hy+30),(hx_-420,hy+190),(hx_-900,hy+560)]; L.garis([(a+10,b+22) for a,b in j_],196,'#120A08',.35); L.garis(j_,196,HITAM); L.garis(j_,160,ku); L.garis([(hx_,hy-20),(x-6,y+4)],70,HITAM); L.bulat(hx_-30,hy,112,104,ku,18); L.garis([(hx_-10,hy-14),(x-6,y+4)],38,ku); [L.garis([(hx_+30,hy+10+i*40),(hx_+74,hy+20+i*36),(hx_+36,hy+44+i*36)],15,HITAM) for i in range(2)]
def s_gambar(t):
    z=antara(t,(7.2,1.04),(8.6,1.10),(13.2,1.0),(15.2,.96),(18.6,.96),(19.4,1.42),(21.8,1.5)); fx=antara(t,(7.2,900),(13.2,960),(18.6,960),(19.4,960)); fy=antara(t,(7.2,560),(18.6,540),(19.4,590)); g=goncang(t,14.5,8,.3)
    with L.kamera(z,fx,fy,*g):
        L.tempel(BG('lantai',terang=.86),960,540,1.10); L.tabir('#1A1420',.22); r=np.random.default_rng(4); [L.tempel(GABAH(i),r.uniform(0,W),r.uniform(0,H),r.uniform(.6,1.1),r.uniform(0,6),byg=(3,4,.4)) for i in range(30)]
        SB.gambar(L,t); BM.gambar(L,t,denyut=.3)
        if t>14.6: L.garis([(800,430),(1120,430),(1150,760),(770,760)],0,isi='#D8281F',al=.20*(1+.4*sin(t*7))*ss(14.6,15,t),tutup=True,halus=False)
        if t<13.3: x,y=SB.ujung(t) if t>8.6 else (lerp(560,760,ss(7.6,8.6,t)),lerp(760,360,ss(7.6,8.6,t))); jari(L,x-(t>12.7)*(t-12.7)**2*1600,y+3*sin(t*37)+(t>12.7)*(t-12.7)**2*900,t)
        def lb(a,b,x,y,t0,w,kt_): q=lewat((t-t0)/.3) if t>t0 else 0; L.tempel(teks(a,66),x,y-112,q,-.03,byg=(8,12,.4)); L.tempel(teks(b,150,w,kt_),x,y+30,q,.02,byg=(12,16,.4))
        if t<18.9: lb('TULISANNYA','10 KG',380,420,15.0,'#1A1817','#FFF7E2'); lb('BERATNYA','15 KG',1545,620,16.95,'#FFF7E2','#B3231A')
        if t>19.6: L.tempel(teks('BESI',150,'#FFF7E2','#B3231A'),960,600,lewat((t-19.65)/.3),-.05,byg=(12,16,.4))
def s_timbang(t):
    """timbangan yang sama, tanpa besinya"""
    u=t-21.75; L.isi('#F7EDD3'); cp=24.35; a=antara(t,(cp,.24),(cp+.5,-.22),(cp+.9,-.14),(cp+1.2,-.17))+.010*sin(t*3); g=goncang(t,cp+.05,14,.4)
    with L.kamera(1.+.02*u,960,560,*g):
        L.tempel(KERTAS('#F7EDD3','kertas'),960,540,1.1); L.garis([(-200,960),(2200,956)],13); 
        def ka(L):
            L.tempel(BATU('10'),0,8,1.25)
            if t<cp: L.garis([(-46,-78),(46,-78),(56,-6),(-56,-6)],9,'#D8281F',tutup=True,isi='#D8281F',al=.55+.2*sin(t*8),halus=False); [L.garis([(-46,-78),(46,-78),(56,-6),(-56,-6)],w_,'#D8281F',al_,tutup=True,halus=False) for w_,al_ in((44,.07),(26,.10))]
        timbangan(L,960,960,1.12,a,lambda L:karung(L,0,12,.40),ka)
        if t>=cp: v=t-cp; X,Y=1330+520*v,700-900*v+1500*v*v; c=L.c; c.save(); c.translate(X,Y); c.rotate(v*7); L.garis([(-60,-40),(60,-40),(70,50),(-70,50)],13,HITAM,tutup=True,isi='#B3231A',halus=False); c.restore()
        q=t-cp-.25; 
        if t<cp+.25: L.tempel(teks('KURANG',170,'#F4F1E8','#3C444B'),960,165,.86,-.05,byg=(12,18,.4))
        else:
            for s_ in(-1,1): c=L.c; c.save(); gk=teks('KURANG',170,'#F4F1E8','#3C444B'); c.translate(960+s_*260*q,165+1500*q*q-200*q); c.rotate(-.05+s_*2.2*q); c.rectangle(-500 if s_<0 else 0,-200,500,400); c.clip(); L.tempel(gk,0,0,.86); c.restore()
            if t>25.3: L.tempel(teks('NGGAK PERNAH KURANG',130,kertas='#FFC928'),960,165,lewat((t-25.3)/.3),-.03,byg=(12,18,.4))
def s_pintu(t):
    u=t-27.35; bk=ss(27.5,28.15,t); g=goncang(t,28.1,20,.4); g2=goncang(t,29.98,16,.5); L.isi('#120C0C'); z=antara(t,(27.35,1.),(28.2,1.05),(29.8,1.12),(30.1,1.26),(33.9,1.34)); lb=170+620*bk
    with L.kamera(z,960,560,g[0]+g2[0],g[1]+g2[1]):
        L.c.save(); L.c.rectangle(960-lb,-300,2*lb,1700); L.c.clip(); L.tempel(SINAR('sinar_emas','#FFC247','#FFE39A'),960,600,1.1,t*.10); K3['bt'].gambar(L,960,1090,.80,t,'galak' if 0 else 'biasa' if t<29.9 else 'teriak',(-300,1000) if t<29.9 else (-420,860+14*sin(t*30)*(t<32.6)),(330,640-30*abs(sin(t*8))*(29.9<t<32.6)),pegang=None,depan=lambda L,a,b:L.tempel(CENTONG(),b[0],b[1]-20,1.25,.28+.10*sin(t*16)*(29.9<t<32.6))); L.c.restore()
        for s_ in(-1,1):
            x0=960+s_*lb; x1=960+s_*(lb+900); L.garis([(x0,-300),(x1,-300),(x1,1400),(x0,1400)],20,HITAM,tutup=True,isi='#3A3033',halus=False); [L.garis([(x0+s_*i*64,-300),(x0+s_*i*64,1400)],8,'#241C1E',halus=False) for i in range(1,14)]; L.garis([(x0+s_*8,-300),(x0+s_*8,1400)],16,'#FFCF6B',.8*bk,halus=False); L.bulat(x0+s_*70,620,26,26,'#C9A227',12)
        L.garis([(-300,1040),(2300,1040),(2300,1500),(-300,1500)],14,HITAM,tutup=True,isi='#2A1F1C',halus=False); c=L.c; c.save(); lg=ca.LinearGradient(0,1040,0,1300); lg.add_color_stop_rgba(0,1,.80,.40,.75*bk); lg.add_color_stop_rgba(1,1,.80,.40,0); c.set_source(lg); c.move_to(960-lb,1046); c.line_to(960+lb,1046); c.line_to(960+lb*1.7,1500); c.line_to(960-lb*1.7,1500); c.close_path(); c.fill(); c.restore()
    if t>29.95: cepat(L,t,960,440,46,560,.55*(1-ss(32.4,33.2,t)),'#FFF7DA')
    q=t-32.02
    if q>-.12: w_=lin(-.12,.05,q); L.tempel(teks('LUNAS!',300,'#1A1817','#FFC928'),960,880,1+1.4*(1-w_)**2,-.07,w_,byg=(18,26,.5))
    if 27.35<t<27.45: L.tabir('#FFFFFF',.4)
K3=semua(((1.0,.94,.86),(1.,.85,.5),.6))
def gambar(t):
    (s_coret if t<4.75 else s_juragan if t<7.2 else s_gambar if t<21.75 else s_timbang if t<27.35 else s_pintu)(t); L.s.flush(); return L.a
if __name__=='__main__':
    if sys.argv[1]=='foto': X=sys.argv[2:]; foto(gambar,X,'a13',False); lembar_foto('a13',X)
    else: rekam(gambar,'a13',DUR,int(sys.argv[2]),int(sys.argv[3]),boil=False)
