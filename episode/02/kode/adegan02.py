"""Adegan 2, "Lima orang": siapa Semeru, apa pensilnya, siapa yang dicari."""
import sys,pathlib; _K=pathlib.Path(__file__).resolve().parents[3]; sys.path[:0]=[str(_K/'kode'),str(_K/'episode/02/kode')]
from latar import *
DUR=21.0; T=waktu(2); L=Layar(); S=Semeru(); SB=Semeru(belakang=True); AKHIR1=None
r_=np.random.default_rng(4)
def _desa():
    g=[]; K=HITAM; add=lambda p,tb,a,b:g.append([p,tb,K,a,b]); o=2.55
    add([(250,800),(700,794),(1200,802),(1680,796)],11,o,o+.25)
    for i,(x,s) in enumerate(((560,1.),(800,1.25),(1080,1.1),(1330,.95))):
        a=o+.2+i*.32; y=798; w,h=82*s,92*s; add([(x-w,y),(x-w,y-h)],11,a,a+.05); add([(x+w,y),(x+w,y-h)],11,a+.04,a+.09); add([(x-w*1.35,y-h+6),(x-w*.4,y-h-70*s),(x+w*.4,y-h-70*s),(x+w*1.35,y-h+6),(x-w*1.35,y-h+6)],12,a+.08,a+.24); add([(x-16*s,y),(x-16*s,y-52*s),(x+18*s,y-52*s),(x+18*s,y)],9,a+.22,a+.32)
    for i,x in enumerate((400,1530)): a=o+1.4+i*.2; add([(x,798),(x+12,700),(x+4,610)],11,a,a+.1); [add([(x+4,610),(x+4+dx*.6,570+abs(dx)*.1),(x+4+dx,620+abs(dx)*.2)],9,a+.08,a+.18) for dx in(-90,-46,50,96)]
    for i,(x,y,q) in enumerate(((620,870,90),(960,900,120),(1290,866,90))): add([(x-q,y),(x-q/3,y-9),(x+q/3,y+6),(x+q,y-3)],8,o+1.85+i*.06,o+1.95+i*.06)
    return Nyala(g,False)
DESA=_desa(); OR=Nyala(sum([orang_merah(x,y,k,j,t0,.75) for x,y,k,j,t0 in((960,740,1.12,1,5.55),(610,744,1.0,0,7.9),(1310,744,1.0,2,8.35),(300,760,.92,3,8.8),(1620,760,.96,4,9.2))],[]))
def pegang_pensil(L,x,y,k=.62,rot=-.9):
    """pensil menggambar dengan ujung di (x,y), kepalan di batangnya"""
    L.tempel(PENSIL(),x,y,k,rot+pi,byg=(16,24,.32)); c,s=cos(rot),sin(rot); px,py=x+c*640*k,y+s*640*k; L.garis([(px,py),(px+230*k,py+300*k),(px+640*k,py+980*k),(px+900*k,py+1500*k)],150*k+30,HITAM); L.garis([(px,py),(px+230*k,py+300*k),(px+640*k,py+980*k),(px+900*k,py+1500*k)],150*k-2,'#F3C585'); L.bulat(px,py,118*k,108*k,'#F3C585',17)
    for i in(-1,0,1): L.garis([(px-52*k+i*44*k,py-62*k),(px-22*k+i*44*k,py-8*k)],11*k+4)
def s1(t):
    L.isi('#FFC861'); L.tempel(SINAR(),960,560,1.02+.02*t,t*.07); m=lewat(t/.45); q=ss(1.75,2.1,t)
    ki=None; kn=(lerp(430,470,q),lerp(1000,820,q)-30*sin(t*5)*q) if q>0 else None
    peg=(lambda L,a,b:L.tempel(PENSIL_T(),b[0],b[1],.98,lerp(1.2,-2.0,lewat((t-1.8)/.4)))) if q>0 else None
    S.gambar(L,960+30*q,1650+900*(1-m),1.13+.02*t,t,angin=1.,pensil=q<=0,kanan=kn,pegang=peg)
    kartu(L,'SEMERU','pelukis, 19 tahun',400,800,t-.5,1.15)
def s2(t):
    L.isi('#F7EDD3'); z=antara(t,(2.5,1.08),(5.4,1.02),(7.6,1.),(9.6,.90),(11.6,.87)); fy=antara(t,(2.5,640),(5.3,600),(7.6,520),(9.6,520))
    g=goncang(t,5.6+.7,6)
    with L.kamera(z,960,fy,*g):
        L.tempel(KERTAS(),960,540,1.32); OR.gambar(L,t); DESA.gambar(L,t)
        if 2.5<t<4.95: x,y=DESA.ujung(t); pegang_pensil(L,x,y+4*sin(t*31))
        elif 4.95<=t<7.6:
            x,y=DESA.ujung(9) if t<5.5 else OR.ujung(min(t,6.4)); q=ss(6.45,7.0,t); q0=ss(4.95,5.5,t); x0,y0=DESA.ujung(9); x1,y1=OR.ujung(5.56); x,y=(lerp(x0,x1,q0),lerp(y0,y1,q0)-90*sin(pi*q0)) if t<5.5 else (x+900*q,y-300*q); pegang_pensil(L,x,y)
        q=ss(8.9,9.5,t)
        if q>0: SB.gambar(L,960,1330-150*q,.42,t,angin=1.6)
    if 6.3<t<7.55: L.tempel(teks('DISEMBUNYIKAN',96,'#D8281F'),440,300,lewat((t-6.3)/.28),-.06,byg=(10,14,.3))
def s3(t):
    L.isi('#A96F42'); g=goncang(t,11.86,16,.35); z=1.0+.05*ss(11.8,15.,t)
    with L.kamera(z,960,540,*g):
        L.tempel(MEJA(),960,540); q=lin(11.66,11.86,t); L.tempel(BENDA('surat'),960,560,(1.42)*(1+.9*(1-q)**2),-.05+.22*(1-q),min(1,q*3),byg=(18+60*(1-q),26+90*(1-q),.4))
        for i,(x,y) in enumerate(((-300,-20),(-75,10),(150,0),(-185,150),(65,166))):
            t0=12.95+i*.3; u=t-t0; X,Y=960+(x+75)*1.02+20,560+(y+78)*1.
            if u>0: a=lin(0,.2,u); L.s.flush(); L.c.save(); L.c.set_line_width(12); L.c.set_line_cap(1); L.c.set_source_rgb(*hx('#D8281F')); L.c.translate(X,Y); L.c.scale(1,.62); L.c.arc(0,0,88+18*(1-lewat(u/.3)),-2,-2+2*pi*a+.001); L.c.restore(); L.c.set_line_width(12); L.c.set_source_rgb(*hx('#D8281F')); L.c.stroke()
        if t>14.0: L.tempel(teks('5 TANDA TANGAN',78),1490,250,lewat((t-14.0)/.3),.06,byg=(10,14,.35))
def s4(t):
    L.isi('#9A6238'); q=ss(17.75,18.7,t); z=1.0+.02*(t-15)+1.05*q; g=goncang(t,19.32,20,.4); g2=goncang(t,15.42,10,.3)
    with L.kamera(z,lerp(960,605,q),lerp(540,330,q),g[0]+g2[0],g[1]+g2[1]):
        L.tempel(TALI(),960,540)
        for i in range(5):
            x=250+i*355; y=tali_y(x)+4; ay=.05*sin(t*1.7+i)+(.10*math.exp(-(t-16.45)*3)*sin((t-16.45)*14+i) if t>16.45 and i else 0); L.tempel(KARTU(i),x,y,1,(-.05,.035,-.04,.05,-.035)[i]+ay,byg=(14,20,.42)); L.tempel(JEPIT(),x,y)
        if t>15.3: u=lin(15.3,15.42,t); L.tempel(teks('KETEMU',58,kertas='#FFC928'),256,tali_y(250)+318,1+1.2*(1-u)**2,-.13,min(1,u*3),byg=(6,9,.3))
        if t>15.0: L.tempel(teks('1 DARI 5',190,kertas='#FFC928'),1020,790,lewat((t-15.75)/.32) if t>15.75 else 0,-.05,byg=(14,20,.4))
        S.gambar(L,330,1580+700*q,.64,t,'biasa',angin=.6,bayang=False)
        cap_jatuh(L,605+6,tali_y(605)+250,t-19.32,.40,-.16,'#C9D2D6')
def gambar(t):
    global AKHIR1
    if t<2.5: s1(t)
    elif t<11.66: s2(t)
    elif t<15.: s3(t)
    else: s4(t)
    if t<.34:
        if AKHIR1 is None: f=cv2.imread(A+'konteks/klip01-gambar-terakhir.png'); AKHIR1=np.dstack([f,np.full((H,W),255,np.uint8)])
        sobek(L,AKHIR1,(t+.03)/.34)
    for t0 in(2.5,11.66,15.):
        if 0<=t-t0<.1: L.tabir('#FFFFFF',.5*(1-(t-t0)/.1))
    L.s.flush(); return L.a
if __name__=='__main__':
    if sys.argv[1]=='foto': X=sys.argv[2:]; foto(gambar,X,'a02'); lembar_foto('a02',X)
    else: rekam(gambar,'a02',DUR,int(sys.argv[2]),int(sys.argv[3]))
