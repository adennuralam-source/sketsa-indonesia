"""Adegan 17, pancingan Episode 3: penunggang tanpa bayangan."""
import sys,pathlib; _K=pathlib.Path(__file__).resolve().parents[3]; sys.path[:0]=[str(_K/'kode'),str(_K/'episode/02/kode')]
from tokoh import *
DUR=20.0; T=waktu(17); L=Layar(); ML=((.52,.60,.86),(.70,.84,1.),.55); AN=Tokoh('an','#2F7F8C','#DDA56B',.86,grade=ML,benih=2); PG=Tokoh('pg','#5A5142','#1B1A22',1.15,grade=ML)
def _malam(w=W+500,h=H+230):
    I=polos(w,h,'#1D2A52',21,6,.3); L_=Lembar(w,h,21); r=L_.r
    for y0,c in((0,'#152044'),(330,'#33457A'),(480,'#54639A')): n=Lembar(w,h,int(y0)+2); n.arsir((-260,y0,w+260,y0+190),sudut=-4,jarak=22,warna=c,tebal=27,kuat=.6,alfa=.7); L_.tindih(n.a)
    for _ in range(110): x,y,q=r.uniform(0,w),r.uniform(0,520),r.uniform(1.6,5); L_.elips(x,y,q,q,'#FFF3C4',0,alfa=.9)
    L_.elips(520,250,104,104,'#FFF6D8',12); [L_.elips(x,y,a,b,'#E6D9A8',0) for x,y,a,b in((482,224,20,15),(556,286,26,18),(540,206,11,9))]
    g=[(1050,700),(1240,520),(1400,392),(1500,372),(1560,396),(1640,370),(1760,420),(1940,560),(2140,700)]; warnai(L_,g,'#39406E',sudut=60,luber=0,dasar=.85); L_.bentuk(g,None,13,tutup=False); [L_.garis([(x,y),(x-40,y+110),(x-60,y+240)],8) for x,y in((1420,440),(1530,430),(1660,430),(1770,480))]
    g=[(1830,700),(1960,500),(2090,440),(2200,520),(2330,700)]; warnai(L_,g,'#2E355F',sudut=70,luber=0,dasar=.85); L_.bentuk(g,None,13,tutup=False)
    p=[(x,700+16*sin(x/230.)) for x in range(-40,w+160,150)]+[(w+80,h+40),(-60,h+40)]; warnai(L_,p,'#6B6F92',sudut=4,luber=0,dasar=.9); L_.bentuk(p,None,13)
    for i in range(13): y=760+i*44; x=r.uniform(-100,w-300); L_.garis([(x,y),(x+160,y-14),(x+330,y+4),(x+520,y-10)],8,'#4C5078'); x=r.uniform(0,w); L_.garis([(x,y+16),(x+140,y+6),(x+260,y+18)],7,'#8E93B8')
    I.alpha_composite(L_.getar(.7,12).pil()); return I
MALAM=lru_cache(None)(lambda:Gbr(simpan('malam_bromo',_malam)))
def bayangan(L,x,y,p,al=.8): L.garis([(x+a,y+b) for a,b in p],0,isi='#1A1B34',al=al,tutup=True)
def batu3(L,x,y,k): bayangan(L,x,y,[(-60*k,0),(60*k,0),(330*k,46*k),(240*k,58*k),(0,24*k)]); L.garis([(x-90*k,y+14*k),(x-70*k,y-52*k),(x-10*k,y-86*k),(x+58*k,y-54*k),(x+88*k,y+14*k)],12,HITAM,tutup=True,isi='#4A4E74')
def kuda(L,x,y,k,f,t,anak=False,ulur=0.):
    """kuda melangkah ke kanan. (x,y) = tanah di tengah badan. Sengaja tanpa bayangan"""
    c=L.c; c.save(); c.translate(x,y); c.scale(k,k); nk=8*abs(sin(f*2*pi)); W1,W2='#4B3A44','#33272F'
    def kaki(px,fs,w): a=.42*sin(2*pi*(f+fs)); b=max(0,sin(2*pi*(f+fs)+1.2))*.7; q=(px+170*sin(a),-330+nk+170*cos(a)); z=(q[0]+175*sin(a-b),min(-10,q[1]+175*cos(a-b))); [L.garis([(px,-350+nk),q,z],b_,wr,halus=False) for b_,wr in((74,HITAM),(44,w))]; L.garis([(z[0]-20,z[1]-4),(z[0]+34,z[1]-4),(z[0]+40,z[1]+12),(z[0]-24,z[1]+12)],12,HITAM,tutup=True,isi='#15131A',halus=False)
    kaki(-210,.5,W2); kaki(230,.0,W2); wv=14*sin(t*2.4); L.garis([(-310,-520+nk),(-400,-500+nk),(-440+wv,-360),(-410+wv*1.4,-210),(-372+wv,-330),(-300,-450+nk)],15,HITAM,tutup=True,isi='#1F1A22')
    L.garis([(-320,-470+nk),(-290,-600+nk),(-120,-622+nk),(60,-600+nk),(230,-640+nk),(330,-560+nk),(320,-420+nk),(180,-340+nk),(-60,-316+nk),(-250,-340+nk)],19,HITAM,tutup=True,isi=W1); kp=10*sin(f*4*pi)
    L.garis([(190,-590+nk),(300,-790+nk+kp),(372,-900+nk+kp),(400,-950+nk+kp),(430,-900+nk+kp),(560,-800+nk+kp),(590,-740+nk+kp),(540,-706+nk+kp),(440,-736+nk+kp),(390,-640+nk),(330,-480+nk)],19,HITAM,tutup=True,isi=W1); L.garis([(200,-640+nk),(236,-780+nk+kp),(320,-900+nk+kp),(388,-950+nk+kp),(350,-820+nk+kp),(290,-660+nk),(250,-580+nk)],14,HITAM,tutup=True,isi='#1F1A22'); L.bulat(452,-842+nk+kp,13,16,'#8FB6D9',8); L.garis([(560,-752+nk+kp),(568,-748+nk+kp)],10); L.garis([(500,-880+nk+kp),(470,-740+nk+kp)],10,'#8A6A3A'); L.garis([(486,-760+nk+kp),(240,-650+nk),(60,-700+nk)],9,'#8A6A3A')
    kaki(-260,.0,W1); kaki(180,.5,W1); L.garis([(-130,-630+nk),(130,-630+nk),(150,-480+nk),(-150,-480+nk)],14,HITAM,tutup=True,isi='#6E3B3B')
    if anak: AN.gambar(L,-215,-250+nk,.44,t,'biasa' if t<8.2 else 'takut',(-120,960),(130,900),bayang=False); 
    PG.gambar(L,20 if anak else -10,-215+nk,.56,t,'biasa',(-150,980),(lerp(170,430,ulur),lerp(960,1010,ulur)),bayang=False,napas=.4)
    L.garis([(-110,-560+nk),(-160,-470+nk),(-60,-430+nk),(90,-430+nk),(170,-470+nk),(110,-560+nk)],14,HITAM,tutup=True,isi='#3F3A30'); c.restore()
def kabut(L,t,al=1.):
    for i in range(9): L.tempel(KABUT(128,'#AEB8DC'),((i*330+t*(34+8*(i%3)))%2700)-380,760+(i%4)*86,4.4,0,.34*al,sy=.34)
def adegan(t):
    L.isi('#1D2A52'); z=antara(t,(0,1.),(2.6,1.04),(3.4,1.75),(4.9,1.85),(5.35,1.0),(9.2,1.08)); fx=antara(t,(2.6,960),(3.4,900),(5.35,960)); fy=antara(t,(2.6,560),(3.4,830),(4.9,830),(5.35,560)); 
    with L.kamera(z,fx,fy):
        L.tempel(MALAM(),960,540); batu3(L,300,905,1.0); batu3(L,1640,870,.8)
        if t<5.2:
            x=lerp(420,1010,lin(0,5.2,t)); kuda(L,x,990,.72,(t*.62)%1,t); batu3(L,120,1040,1.3)
            if t>3.3: a=ss(3.3,3.9,t); n=26; [L.garis([(x+cos(q)*330,1006+sin(q)*46),(x+cos(q+.13)*330,1006+sin(q+.13)*46)],9,'#FFF3C4',.95) for q in np.linspace(0,2*pi*a,max(2,int(n*a)),endpoint=False)]; L.tempel(teks('?',150,'#FFF3C4',None,16),x,1000,lewat((t-3.8)/.3) if t>3.8 else 0)
        elif t<6.9:                                                                    # anaknya ragu, tangannya terulur
            bayangan(L,1420,985,[(-60,0),(60,4),(420,66),(470,92),(380,98),(60,30)]); AN.gambar(L,1420,985,.46,t,'biasa' if t<6.3 else 'takut',(-190,1050),(lerp(190,-0,0),1050) if t<6.2 else (190,1050),bayang=False); kuda(L,820,985,.74,.06,t,ulur=ss(5.6,6.1,t))
        else:
            x=lerp(700,1330,lin(6.9,10.2,t)); kuda(L,x,990,.74,(t*.62)%1,t,anak=True); bayangan(L,x-110,1002,[(-46,0),(46,2),(300,54),(338,76),(270,82),(40,24)])            # cuma bayangan anaknya yang tersisa
    kabut(L,t,.8+.7*ss(8.6,9.8,t)); 
def kartu(t):
    L.isi('#1D2A52'); u=t-9.9
    with L.kamera(1.03,960,540): L.tempel(MALAM(),960,540)
    kabut(L,t,1.3); L.tabir('#0E1430',.52); L.tempel(teks('EPISODE 3',96,kertas='#FFC928'),960,120,lewat(u/.3) if u>0 else 0,-.02,byg=(10,14,.4)); L.tempel(teks('PENUNGGANG TANPA BAYANGAN',150,'#FFF7E2',None,22),960,270,lewat((u-.2)/.35) if u>.2 else 0,-.01)
    for x in(500,1420):
        q=lewat((u-.5)/.35) if u>.5 else 0; w,h=370*q,208*q; L.garis([(x-w,690-h),(x+w,690-h),(x+w,690+h),(x-w,690+h)],14,HITAM,tutup=True,isi='#2B3560',halus=False) if q>.02 else None
    if u>.9: k=(t*.35)%1; c=L.c; c.save(); kuda(L,-200+2300*lin(10.4,21.,t),1062,.20,(t*.8)%1,t,anak=True); c.restore()
def gambar(t):
    adegan(t) if t<9.9 else kartu(t)
    if t<.25: L.tabir('#0A0A12',1-t/.25)
    if 9.9<=t<10.1: L.tabir('#AEB8DC',.8*(1-(t-9.9)/.2))
    if t>19.5: L.tabir('#0A0A12',ss(19.5,19.95,t))
    L.s.flush(); return L.a
if __name__=='__main__':
    if sys.argv[1]=='foto': X=sys.argv[2:]; foto(gambar,X,'a17'); lembar_foto('a17',X)
    else: rekam(gambar,'a17',DUR,int(sys.argv[2]),int(sys.argv[3]))
