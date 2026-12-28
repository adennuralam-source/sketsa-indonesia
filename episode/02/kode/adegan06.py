"""Adegan 6, "Jempol Bu Tum": demo pensil yang lucu, sekaligus petunjuk kunci."""
import sys,pathlib; _K=pathlib.Path(__file__).resolve().parents[3]; sys.path[:0]=[str(_K/'kode'),str(_K/'episode/02/kode')]
from tokoh import *
from mesin import _halus
BL=lambda B:[[[(1920-x,y) for x,y in p],*r] for p,*r in B]
DUR=30.0; T=waktu(6); L=Layar(); K=semua(); B={}
TRUK=lru_cache(None)(lambda:Gbr(A+'benda/truk.png',j=(832,930)))
def meja(L,x,y,w=760,h=210): L.garis([(x-w/2+40,y),(x-w/2+30,y+h)],40,HITAM,halus=False); L.garis([(x-w/2+40,y),(x-w/2+30,y+h)],18,'#8A5A34',halus=False); L.garis([(x+w/2-40,y),(x+w/2-30,y+h)],40,HITAM,halus=False); L.garis([(x+w/2-40,y),(x+w/2-30,y+h)],18,'#8A5A34',halus=False); L.garis([(x-w/2,y-26),(x+w/2,y-26),(x+w/2+14,y+22),(x-w/2-14,y+22)],15,HITAM,tutup=True,isi='#B77B45',halus=False)
def latar(L): L.tempel(SAWAH2(),960,470); L.garis([(-300,900),(960,890),(2300,902),(2300,1400),(-300,1400)],14,HITAM,tutup=True,isi='#C9A66B',halus=False); L.tempel(TRUK(),420,985,1.02,byg=(0,0,0))
def bu(L,t,rt,x=640,y=1010,tekan=1.,k=.60):
    """Bu Tum di belakang meja, jempolnya di piring timbangan"""
    K['bt'].gambar(L,x,y,k,t,rt,(-250,1010),(lerp(330,392,tekan),lerp(760,892,tekan)+3*sin(t*5)*tekan),tekuk=(60,26))
def timb(L,x,y,k,t,tekan=1.):
    a=-.03+.10*tekan+.008*sin(t*3); timbangan(L,x,y,k,-a,lambda L:karung(L,0,12,.36),lambda L:L.tempel(BATU('1'),0,8,1.15)); 
def jempol(L,t,q):
    if q>.5: x,y=640+392*.6+6,1010+(892-1426)*.6+1.8*sin(t*5)-4; L.garis([(x,y),(x+44,y+6)],36,HITAM); L.garis([(x,y),(x+44,y+6)],20,'#C08552')
def warga(L,t,rt,arah=0,lompat=0.):
    for i,(n,x) in enumerate((('t1',1420),('t2',1600),('t3',1785))): K[n].gambar(L,x,1075-abs(sin(t*9+i))*22*lompat,.50,t,rt if isinstance(rt,str) else rt[i],(-190,1060),(190,1060),kepala=(arah*26,0,arah*.05))
def s_a(t):
    z=antara(t,(0,1.05),(2.2,1.0),(3.1,1.38),(5.5,1.48)); fx=antara(t,(2.2,960),(3.1,900)); fy=antara(t,(2.2,540),(3.1,560)); L.isi('#FBE3B0')
    with L.kamera(z,fx,fy): latar(L); bu(L,t,'senyum' if t>3 else 'biasa',tekan=ss(1.3,1.8,t)); meja(L,960,850); timb(L,1040,828,.50,t,ss(1.4,1.9,t)); jempol(L,t,ss(1.4,1.9,t)); warga(L,t,'biasa')
    if t>3.25: L.tempel(teks('PAS 1 KILO',110,kertas='#FFC928'),1420,190,lewat((t-3.25)/.3),.05,byg=(10,14,.3))
def s_b(t):
    u=t-5.4; L.isi('#FBE3B0'); q=ss(7.55,8.15,t); sx=cos(pi*q)
    with L.kamera(1.+.03*u,960,540):
        L.tempel(SAWAH2(),760,470); L.garis([(-300,930),(960,920),(2300,932),(2300,1400),(-300,1400)],14,HITAM,tutup=True,isi='#C9A66B',halus=False); a=t*11; hx_,hy_=-330+18*sin(a),930+22*cos(a*1.3)
        K['sm'].gambar(L,1330,1040,.60,t,'biasa',pensil=False,kiri=(hx_ if q<.1 else -300,hy_ if q<.1 else 1000),pegang=lambda L,A_,B_:L.tempel(PENSIL_T(),A_[0],A_[1],.62,pi-.32+(.05*sin(a) if q<.1 else -.6)),kepala=(-14*(1-q),0,-.03)); kanvas(L,640,830,.92,gb_kecil,sx,belakang=sx>0)
def gb_kecil(L): L.tempel(KERTAS('#FFF9E8','kertas_kanvas'),0,0,.5); L.c.save(); L.c.scale(.50,.50); L.c.translate(-960,-560); GB.gambar(L,99); JP.gambar(L,99); L.c.restore()
K_=HITAM
GB=Nyala(BL([[[(300,900),(1650,900)],12,K_,9.35,9.5],[[(960,900),(960,330)],14,K_,9.36,9.5],[[(560,300),(960,340),(1360,420)],16,K_,9.4,9.55],[[(1360,420),(1210,690)],8,K_,9.5,9.58],[[(1360,420),(1510,690)],8,K_,9.5,9.6],[[(1170,690),(1220,752),(1360,770),(1500,752),(1550,690),(1170,690)],14,K_,9.52,9.7],[[(560,300),(410,570)],8,K_,9.5,9.6],[[(560,300),(710,570)],8,K_,9.5,9.6],[[(370,570),(420,632),(560,650),(700,632),(750,570),(370,570)],14,K_,9.52,9.7],[[(500,566),(490,500),(630,500),(620,566)],12,K_,9.6,9.75],[[(1250,684),(1230,600),(1290,560),(1360,590),(1376,684)],12,K_,9.6,9.75],
  [[(1700,300),(1660,420),(1600,500),(1560,560)],14,K_,9.6,9.8],[[(1900,420),(1800,560),(1700,640),(1640,700)],14,K_,9.6,9.8],[[(1640,700),(1590,730),(1570,700),(1610,660)],14,K_,9.7,9.85]]),False)
JP=Nyala(BL([[[(1560,560),(1500,560),(1450,600),(1428,660),(1440,690),(1476,688),(1510,650),(1560,634),(1610,660)],17,'#D8281F',9.8,10.35],[[(1446,664),(1458,682),(1474,676)],9,'#D8281F',10.3,10.4]]))
def s_c(t):
    z=antara(t,(9.3,1.),(9.9,1.0),(11.4,1.35),(13.5,1.5)); fx=antara(t,(9.9,960),(11.4,590)); fy=antara(t,(9.9,540),(11.4,610)); L.isi('#FFF9E8'); tk=ss(11.5,11.7,t)*abs(sin((t-11.5)*4.4))*14
    with L.kamera(z,fx,fy):
        L.tempel(KERTAS('#FFF9E8','kertas_kanvas'),960,540); GB.gambar(L,t); L.c.save(); L.c.translate(0,tk); JP.gambar(L,t,denyut=.35); L.c.restore()
        if t>11.5: L.garis([(590,470),(590,560)],15,'#D8281F',.9); L.garis([(560,530),(590,566),(620,530)],15,'#D8281F',.9,halus=False)
def s_d(t):
    L.isi('#FBE3B0'); rt='kaget' if t<14. else 'lirik' if t<14.6 else 'senyum'; g=sin(t*17)*.10*(t>14.5); z=1.42+.05*(t-13.5)
    with L.kamera(z,1000,560): 
        latar(L); K['bt'].gambar(L,640,1010,.60,t,rt,(-250,1010),(370+60*g,lerp(892,640,lewat((t-13.75)/.3)) if t<16.6 else 640),tekuk=(60,40)); meja(L,960,850); timb(L,1040,828,.50,t,1-ss(13.7,14.0,t)); keringat(L,640,640,t,13.8,.8,2,190); warga(L,t,'datar_' if 0 else ('takut' if t<14.4 else 'biasa'),-1.*lewat((t-13.55)/.25))
    if 13.5<t<14.3: [L.garis([(960+cos(a)*560,430+sin(a)*330),(960+cos(a)*700,430+sin(a)*420)],13,HITAM,.8) for a in np.linspace(0,2*pi,14,endpoint=False)]
BUKU=None
def s_e(t):
    L.isi('#A96F42'); u=t-16.7
    with L.kamera(1.+.03*u,960,540):
        L.tempel(MEJA(),960,540); L.garis([(330,120),(960,96),(1600,130),(1640,960),(960,1000),(290,950)],20,HITAM,tutup=True,isi='#6E4527'); L.garis([(380,150),(950,130),(950,960),(340,920)],13,HITAM,tutup=True,isi='#FFF7E2',halus=False); L.garis([(950,130),(1550,160),(1590,930),(950,960)],13,HITAM,tutup=True,isi='#FFF7E2',halus=False)
        for i in range(9): L.garis([(420-i*4,270+i*72),(910,262+i*74)],4,'#A9C0CC'); L.garis([(990,262+i*74),(1510+i*4,276+i*72)],4,'#A9C0CC')
        L.tempel(teks('UTANG MAKAN',78,'#5A3E1E',None),650,210,1,-.02); [L.tempel(teks(a,52,'#7A6A55',None),x,y,1,-.01) for a,x,y in(('mas motor   lunas',640,330),('pak sopir   lunas',640,404),('bu sayur   lunas',640,478))]
        q=lin(17.6,18.9,t); c=L.c; c.save(); c.rectangle(980,200,560*q,240); c.clip(); L.tempel(teks('SEMERU',130,'#1A1817',None),1265,320,1,.01); c.restore(); q2=lin(20.75,21.7,t); c.save(); c.rectangle(980,440,600*q2,260); c.clip(); L.tempel(teks('43.000',210,'#1A1817',None),1275,560,1,.01); c.restore()
        px,py=(1000+540*q,350+24*sin(t*40)) if t<19. else (1000+560*q2,600+36*sin(t*34)*(q2<1)); q3=ss(18.95,20.6,t)*(1-ss(20.6,20.75,t)); px+=0; L.garis([(px,py),(px+190,py-240)],40,HITAM,halus=False); L.garis([(px+20,py-26),(px+190,py-240)],20,'#2F6FA8',halus=False); j_=[(px+190,py-20),(px+360,py+190),(px+700,py+760)]; L.garis(j_,190,HITAM); c.save(); p=ca.SurfacePattern(K['bt'].ub.tkt()[0][0]); p.set_extend(1); c.set_line_width(156); c.set_line_cap(1); c.set_source(p); q_=_halus(j_); c.move_to(*q_[0]); [c.line_to(*v) for v in q_[1:]]; c.stroke(); c.restore(); L.bulat(px+130,py-70,96,88,'#C08552',17); [L.garis([(px+66+i*36,py-116),(px+92+i*36,py-70)],10) for i in range(3)]
        if t>21.7: k=lin(21.7,22.0,t); L.garis([(1010,680),(1010+540*k,672)],14,'#1A1817'); L.garis([(1030,712),(1030+500*lin(21.9,22.2,t),702)],14,'#1A1817') if t>21.9 else None
def s_f(t):
    q=ss(24.3,25.6,t); z=lerp(1.,2.35,q)+.05*max(0,t-25.6); L.isi('#FBE3B0'); 
    with L.kamera(z,lerp(960,430,q),lerp(540,560,q)):
        latar(L); K['bt'].gambar(L,1010,1010-abs(sin(t*9))*14,.56,t,'teriak',(-250,1010),(250,1010)); [K[n].gambar(L,x,1060-abs(sin(t*9+i))*24,.52,t,'senang',(-150,1000),(150,1000),kepala=(0,0,.05*sin(t*9+i))) for i,(n,x) in enumerate((('t1',1300),('t2',1500),('t3',1710)))]
        if q>0: L.tabir('#22303A',.55*q)
        h=ss(26.3,27.1,t); K['mt'].gambar(L,430,1075,.62,t,'datar' if t<28.8 else 'sedih',(-215,1050),(lerp(210,150,h),lerp(1050,930,h)),kepala=(12*h,10*h,.05*h),depan=(lambda L,A_,B_:(L.garis([(B_[0]-6,B_[1]-30),(B_[0]-14,B_[1]-74)],48,HITAM),L.garis([(B_[0]-6,B_[1]-30),(B_[0]-14,B_[1]-74)],24,K['mt'].ku)) if h>.5 else None))
        kret(L,250,1085,.13,t,'kedip' if t<24 else 'tanya' if 0 else 'kedip','lambai')
BAB=[(0,s_a),(5.4,s_b),(9.3,s_c),(13.45,s_d),(16.65,s_e),(22.75,s_f)]
def gambar(t):
    i=max(k for k,(a,_) in enumerate(BAB) if t>=a); BAB[i][1](t)
    if i in(4,) and t-BAB[i][0]<.28:
        if i not in B: BAB[i-1][1](BAB[i][0]-.001); L.s.flush(); B[i]=didih(L.a.copy(),t); BAB[i][1](t)
        sobek(L,B[i],(t-BAB[i][0]+.02)/.28)
    if t<.12: L.tabir('#FFFFFF',.5*(1-t/.12))
    L.s.flush(); return L.a
if __name__=='__main__':
    if sys.argv[1]=='foto': X=sys.argv[2:]; foto(gambar,X,'a06'); lembar_foto('a06',X)
    else: rekam(gambar,'a06',DUR,int(sys.argv[2]),int(sys.argv[3]))
