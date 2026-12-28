"""Adegan 16, "Dua dari lima": bayaran."""
import sys,pathlib; _K=pathlib.Path(__file__).resolve().parents[3]; sys.path[:0]=[str(_K/'kode'),str(_K/'episode/02/kode')]
from adegan15 import *
from adegan14 import _zig
from mesin import didih
from adegan02 import pegang_pensil
DUR=38.4; T16=waktu(16); K6=semua(); BB={}
def s_pudar(t):
    L.isi('#F0A070'); q=ss(.9,3.4,t); z=antara(t,(0,1.20),(4.3,1.13))
    with L.kamera(z*1.03,antara(t,(0,860),(4.3,930)),500):
        L.tempel(BG('udara','l',terang=1.02,mekar=.22),W/2,H/2); langit_emas(L,t+35,.8*(1-q)); L.garis([(x,y+6) for x,y in _zig()]+[KU(20.4,45,14.1),KU(0,45,22),KU(-20.4,45,14.1)],0,isi='#241A18',al=.9*ss(1.6,3.2,t),tutup=True,halus=False)
        if q<1:                                                                         # memudar dari atas jadi debu
            c=L.c; yb=lerp(60,560,q); c.save(); c.rectangle(0,yb,W,H); c.clip(); lumbung_udara(L,1.); c.restore()
            for i in range(5): c.save(); c.rectangle(0,yb-22*(i+1),W,22); c.clip(); lumbung_udara(L,1.,.8-.16*i); c.restore()
        r=np.random.default_rng(12)
        for i in range(520):
            a=r.uniform(0,1); t0=.9+2.5*a; u=t-t0
            if 0<u<2.6: x,y=r.uniform(520,1120),60+500*a; L.bulat(x+u*r.uniform(-20,150)+18*sin(u*3+i),y-u*r.uniform(10,90)+14*u*u,r.uniform(1.6,5.4),None,EM,al=(1-u/2.6)*.95)
        Z=_zig(); 
        for i in range(0,2*(len(Z)-1)): jj=i//2; x,y=lerp(Z[jj][0],Z[jj+1][0],(i%2)/2),lerp(Z[jj][1],Z[jj+1][1],(i%2)/2); h,ln,wd=(12+46*((i*37)%11)/11,(-26+52*((i*53)%13)/13),(8+12*((i*29)%7)/7)); L.garis([(x-wd,y+20),(x+ln-5,y-h),(x+ln+6,y-h*.8),(x+wd,y+20)],3.5,'#2A2A30',tutup=True,isi=('#8D95A0','#A36F5E','#747C87')[i%3],halus=False)
def gunungan(L,x,y,k):
    q=[(x-620*k,y),(x-470*k,y-130*k),(x-290*k,y-300*k),(x-90*k,y-420*k),(x+70*k,y-425*k),(x+280*k,y-290*k),(x+480*k,y-120*k),(x+630*k,y)]; L.garis(q,14,HITAM,tutup=True,isi='#E3AE3E'); r=np.random.default_rng(3)
    for a,b in zip(r.uniform(-1,1,260),r.uniform(0,1,260)): X,Y=x+a*560*k,y-b*400*k*(1-abs(a)**1.25); L.tempel(GABAH(int(a*9)%4),X,Y,.75*k+.2,a*7)
def s_padi(t):
    """gunungan padi, semua orang mengambil, nggak ada yang menimbang"""
    p=Pentas(L,1.04+.03*(t-4.3),960,560)
    with p.latar(): gudang_depan(L,t,0,timb=False,al=.3,emas=.8)
    with p.depan():
        gunungan(L,960,1000,1.0); r=np.random.default_rng(5); [L.bulat(r.uniform(200,1700),(r.uniform(0,900)+60*t)%1000,r.uniform(1.6,5),None,EM,al=.7) for _ in range(70)]
        for i,(k,x,f) in enumerate((('t1',230,1),('mt',520,1),('t2',1400,-1),('t3',1690,-1))): a=.5+.5*sin(t*3.2+i*1.3); KE[k].gambar(L,x,1050,.50,t,'senang' if (i+int(t))%2 else 'biasa',(-150,lerp(1010,760,a)),(150,lerp(1010,760,a)),pegang=lambda L,A_,B_:L.tempel(KRS(),0,(A_[1]+B_[1])/2+150,.42),kepala=(0,0,.03*sin(t*2+i)))
        q=lewat((t-6.9)/.35) if t>6.9 else 0; c=L.c; c.save(); c.translate(960,340); c.rotate(-.16); c.scale(.62*q+.001,.62*q+.001); timbangan(L,0,300,1.,.5) if q>.05 else None; L.garis([(-330,-330),(330,330)],58,HITAM,halus=False); L.garis([(-330,-330),(330,330)],34,'#D9B48A' if 0 else '#B3231A',halus=False); c.restore()
# ---- laci dan catatan
@lru_cache(None)
def CATATAN():
    L_=Lembar(900,1060,91); p=[(40,40),(860,30),(874,540),(850,1030),(460,1020),(50,1036),(28,560)]; warnai(L_,p,'#E9D9B0',luber=0,dasar=.95); L_.bentuk(p,None,15); 
    for i in range(5): L_.garis([(110,560+i*52),(790 if i%2 else 700,556+i*52)],7,'#9A835A')
    L_.garis([(500,960),(800,956)],8,'#6B5A3A'); z=L_.getar(.8,12).pil(); tulis(z,'MODAL TAMBANG',450,150,96,'#2A2523'); return Gbr(z)
TTD=Nyala([[[(520,930),(560,830),(600,900),(620,850),(660,910),(700,840),(720,900),(790,870)],15,'#D8281F',24.6,25.5],[[(540,945),(780,925)],11,'#D8281F',25.4,25.6]])
def catatan(L,t):
    """digambar di koordinat kertas 900x1060, titik nol di tengah"""
    L.tempel(CATATAN(),0,0,1,byg=(18,24,.45)); q=lin(13.9,15.3,t); c=L.c
    if q>0: c.save(); c.rectangle(-450,-300,900*q,170); c.clip(); L.garis([(-350,-215),(350,-222)],110,'#FFC928',.8*(t>14.6)*ss(14.6,15.0,t)); L.tempel(teks('TELAGA BENING',118,'#1A1817',None),0,-222); c.restore()
    c.save(); c.translate(-450,-530); TTD.gambar(L,t,denyut=.3); c.restore()
    if t>25.6: L.tempel(CAPT('#46505C'),-230,330,.46,-.12,ss(25.6,25.8,t))
def s_laci(t):
    u=t-8.95; bk=lewat((t-9.5)/.5) if t>9.5 else 0; kk=ss(10.9,11.6,t); L.isi('#4C3423'); z=antara(t,(8.95,1.0),(11.6,1.04),(13.6,1.06),(14.8,1.34),(16.2,1.40)); fy=antara(t,(13.6,540),(14.8,420))
    with L.kamera(z,960,fy):
        L.tempel(MEJA(),960,540); L.garis([(260,120),(1660,120),(1660,980),(260,980)],20,HITAM,tutup=True,isi='#6E4527',halus=False); L.garis([(330,190),(1590,190),(1590,910),(330,910)],12,HITAM,tutup=True,isi='#5A3820',halus=False)
        d=420*bk; L.garis([(400,300),(1520,300),(1520,760),(400,760)],16,HITAM,tutup=True,isi='#1E120B',halus=False)
        if bk>.02:
            L.garis([(430,330),(1490,330),(1490,330+d),(430,330+d)],0,isi='#3A2415',tutup=True,halus=False); [L.tempel(BATU('10'),1330,560,1.0,.1) if d>250 else None]; 
            if kk<=0 and d>150: c=L.c; c.save(); c.rectangle(430,330,1060,d); c.clip(); c.translate(820,560); c.rotate(-.12); c.scale(.42,.42); catatan(L,t); c.restore()
        y=300+d; L.garis([(380,y),(1540,y),(1540,y+300),(380,y+300)],18,HITAM,tutup=True,isi='#8A5A34',halus=False); L.bulat(960,y+150,46,46,'#C9A227',15); L.tempel(CAPT('#D9B878'),640,y+150,.36)
        if kk>0: L.tabir('#0E0A08',.45*kk); c=L.c; c.save(); c.translate(lerp(820,960,kk),lerp(560,560,kk)); c.rotate(lerp(-.12,-.02,kk)); s_=lerp(.42,.94,kk); c.scale(s_,s_); catatan(L,t); c.restore()
@lru_cache(None)
def KENANG():
    f=cv2.imread(A+'konteks/klip01-desa-hidup.png'); f=cv2.resize(f,(1280,720),interpolation=cv2.INTER_AREA).astype(np.float32); g=f.mean(2,keepdims=True); f=np.clip((g+(f-g)*.75)*np.float32([.82,.98,1.10]),0,255); a=np.dstack([f[...,::-1],np.full((720,1280),255)]).astype(np.uint8); I=Image.new('RGBA',(1360,860),(0,0,0,0)); d=__import__('PIL.ImageDraw',fromlist=['x']).Draw(I); d.rectangle((10,10,1350,850),fill='#FFF7E2',outline='#1A1817',width=14); I.paste(Image.fromarray(a),(40,40)); d.rectangle((40,40,1320,760),outline='#1A1817',width=9); return Gbr(I)
def s_desa(t):
    u=t-16.15; L.isi('#3A2320'); 
    with L.kamera(1.+.03*u,960,540): L.tempel(SINAR('sinar_gelap','#4A2A26','#5C3630'),960,560,1.3,.03*t); L.tempel(KENANG(),1330,470,.70*lewat((u-.05)/.35) if u>.05 else 0,.05,byg=(16,24,.5)); K6['sm'].gambar(L,480,1500,1.02,t,'lebar' if t<17.3 else 'sedih',angin=.8,bayang=False)
def s_uang(t):
    """padi jadi uang, uang jadi penghapus desa"""
    L.isi('#F7EDD3'); z=antara(t,(18.1,1.0),(23.5,1.05)); g=goncang(t,22.0,14,.4)
    with L.kamera(z,960,540,*g):
        L.tempel(KERTAS('#F7EDD3','kertas'),960,540,1.1); L.garis([(-200,900),(960,892),(2200,904)],13)
        for i,(x,k) in enumerate(((190,.44),(330,.50),(250,.42))): karung(L,x,905-(130 if i==2 else 0),k,b=(31,44,31)[i])
        for i in range(26):                                                              # uang mengalir
            f=i/26; v=(t*.42+f)%1; a=ss(18.4,19.2,t)
            if a>0 and (t-18.4)*.42>v*.9: x=lerp(400,1120,v); y=760-330*sin(pi*v)+16*sin(i*3); L.bulat(x,y,30,30*abs(cos(t*4+i))+3,'#F2C044',8); 
        w_=[(1330,.62),(1540,.72),(1750,.60)]; hp=ss(21.3,22.9,t)
        for i,(x,s_) in enumerate(w_): 
            al=1-ss(21.35+(2-i)*.42,21.75+(2-i)*.42,t); from_=__import__('adegan07'); (from_.rumahk(L,x,896,s_) if al>.5 else [L.garis([(x-110*s_,890),(x-110*s_,896-130*s_)],5,'#C9BB98'),L.garis([(x+110*s_,890),(x+110*s_,896-130*s_)],5,'#C9BB98'),L.garis([(x-150*s_,896-120*s_),(x,896-225*s_),(x+150*s_,896-120*s_)],5,'#C9BB98')])
        L.tempel(teks('TELAGA BENING',72),1540,600,1 if t<21.5 else 1-ss(21.5,22.3,t),.02,byg=(8,12,.3))
        if t>19.9: q=ss(19.9,20.6,t); px,py=(lerp(1500,1840,q),lerp(200,640,q)) if t<21.2 else (lerp(1840,1240,ss(21.2,22.6,t))+20*sin(t*24),800-60*abs(sin(t*12))); b=PENSIL(); L.tempel(b,px,py,.72,-.75+pi*0,j=(30,75),byg=(16,22,.35)) if 1 else None; [L.bulat(px+r_[0]*160,py+60+r_[1]*90+((t*3+i)%1)*60,9,6,'#EE9AA6' if i%2 else '#D9CDB4',4) for i,r_ in enumerate(np.random.default_rng(int(t*12)).uniform(-1,1,(9,2)))] if 21.2<t<22.7 else None
def s_ttd(t):
    L.isi('#4C3423'); z=antara(t,(23.55,1.15),(24.6,1.45),(26.2,1.52),(27.9,1.58))
    with L.kamera(z,1050,antara(t,(23.55,640),(24.6,810))): 
        L.tempel(MEJA(),960,540,1.05); c=L.c; c.save(); c.translate(960,560); c.rotate(-.02); c.scale(.94,.94); catatan(L,t); c.restore()
        if t>26.1: L.tempel(teks('JURAGAN TIMBANG',74,kertas='#FFC928'),1060,1020,lewat((t-26.15)/.3),-.03,byg=(8,12,.35))
@lru_cache(None)
def KARTU_JR():
    M=Layar(326,432); M.garis([(20,20),(306,20),(306,412),(20,412)],13,HITAM,tutup=True,isi='#FFE9B0',halus=False); M.garis([(42,42),(284,42),(284,326),(42,326)],0,isi='#F59A3C',tutup=True,halus=False); c=M.c; c.save(); c.rectangle(42,42,242,284); c.clip(); j=Tokoh('jr','#7C848C','#DDA56B',1.62,L=120); j.gambar(M,163,590,.42,.3,'kaget',(-330,1000),(330,1000),bayang=False); c.restore(); M.garis([(42,42),(284,42),(284,326),(42,326)],9,HITAM,tutup=True,halus=False); M.tempel(teks('JURAGAN',60,'#1A1817',None),163,370); M.s.flush(); return Gbr(M.a[...,[2,1,0,3]].copy(),j=(163,24))
def s_dua(t):
    L.isi('#9A6238'); u=t-27.85; b=28.55; g=goncang(t,b+.42,12,.3); z=antara(t,(27.85,1.12),(29.0,1.04),(30.9,1.0)); fl=lin(b-.1,b+.28,t)
    with L.kamera(z,antara(t,(27.85,700),(29.0,960)),antara(t,(27.85,430),(29.0,540)),*g):
        L.tempel(TALI(),960,540)
        for i in range(5):
            x=250+i*355; y=tali_y(x)+4; ay=.05*sin(t*1.7+i); kr=KARTU(i) if i!=1 or fl<.5 else KARTU_JR(); sx=abs(cos(pi*fl)) if i==1 else 1; L.tempel(kr,x,y,1,(-.05,.035,-.04,.05,-.035)[i]+ay,sx=max(.03,sx),byg=(14,20,.42)); L.tempel(JEPIT(),x,y)
        L.tempel(teks('KETEMU',58,kertas='#FFC928'),256,tali_y(250)+318,1,-.13,byg=(6,9,.3)); v=t-b-.42
        if v>-.1: q=lin(-.1,.03,v); L.tempel(teks('KETEMU',58,kertas='#FFC928'),611,tali_y(605)+318,1+1.2*(1-q)**2,-.09,q,byg=(6,9,.3))
        s_='1 DARI 5' if v<.1 else '2 DARI 5'; L.tempel(teks(s_,190,kertas='#FFC928'),1080,790,1+.25*math.exp(-max(0,v-.1)*7)*(v>.1),-.05,byg=(14,20,.4)); K6['sm'].gambar(L,330,1580,.64,t,'biasa',angin=.6,bayang=False); kret(L,1620,1050,.40,t,'senang' if v>.1 else 'kedip','sorak' if v>.1 else 'lambai',lompat=50*abs(sin(t*6))*(v>.1))
def s_butum(t):
    """tangannya gemetar"""
    gm=(3.4*sin(t*41)+2.2*sin(t*67))*(t>32.2); dk=ss(35.0,35.5,t); z=antara(t,(30.8,1.),(32.9,1.05),(33.6,1.62),(34.9,1.72),(35.4,1.12),(38.4,1.2)); fx=antara(t,(32.9,960),(33.6,960),(35.4,960)); fy=antara(t,(32.9,540),(33.6,800),(34.9,810),(35.4,560),(38.4,520)); L.isi('#C8605A')
    with L.kamera(z,fx,fy):
        L.tempel(SENJA(),760,520,1.05); L.garis([(-300,960),(960,950),(2300,962),(2300,1500),(-300,1500)],14,HITAM,tutup=True,isi='#7E6246',halus=False); from_=__import__('adegan08'); L.tempel(from_.TRUK(1),330,1010,1.0)
        def kertas_(L,a,b):
            if dk<1: c=L.c; c.save(); c.translate((a[0]+b[0])/2+gm,(a[1]+b[1])/2-20+gm*.7+700*dk); c.rotate(.02+gm*.004+.3*dk); c.scale(.40,.40); L.tempel(CATATAN(),0,0,1,byg=(18,24,.4)); L.tempel(teks('TELAGA BENING',118,'#1A1817',None),0,-222); c.restore()
        ki=(lerp(-175,-300,dk)+gm,lerp(935,1000,dk)+gm*.8); kn=(lerp(175,250,dk)+gm,lerp(935,1090,dk)-gm*.6)
        from_.KS['bt'].gambar(L,960,1120,.80,t,'biasa' if t<31.6 else 'kaget' if t<32.6 else 'datar' if t<35.3 else 'lirik' if t<36.4 else 'datar',ki,kn,pegang=kertas_,kepala=(0,16*(1-dk),0),tekuk=(60,60) if dk<.5 else (70,-30),tangan_dulu=False)
        if t<33.: from_.KS['sm'].gambar(L,1560,1060,.52,t,'biasa',angin=.8)
        else: from_.KS['sm'].gambar(L,1560,1060,.52,t,'sedih' if t<35 else 'biasa',angin=.8)
    L.tabir('#120A10',ss(37.4,38.3,t))
BAB=[(0,s_pudar),(4.3,s_padi),(8.95,s_laci),(16.15,s_desa),(18.1,s_uang),(23.55,s_ttd),(27.85,s_dua),(30.8,s_butum)]
def gambar(t):
    i=max(k for k,(a,_) in enumerate(BAB) if t>=a); BAB[i][1](t)
    if i in(4,7) and t-BAB[i][0]<.28:
        if i not in BB: BAB[i-1][1](BAB[i][0]-.001); L.s.flush(); BB[i]=didih(L.a.copy(),t) if i!=2 else L.a.copy(); BAB[i][1](t)
        sobek(L,BB[i],(t-BAB[i][0]+.02)/.28)
    elif i and t-BAB[i][0]<.1: L.tabir('#FFFFFF',.4*(1-(t-BAB[i][0])/.1))
    L.s.flush()
    if i>=2: L.a[:]=didih(L.a,t); L.s.mark_dirty()                                        # bagian 2D: garisnya hidup
    return L.a
if __name__=='__main__':
    PT_=269/FPS                                                                       # dipotong dua, sisipan adegan19.py di tengahnya
    if sys.argv[1]=='foto': X=sys.argv[2:]; foto(gambar,X,'a16',False); lembar_foto('a16',X)
    else: rekam(gambar,'a16a',PT_,0,1,boil=False); rekam(lambda t:gambar(t+PT_),'a16b',DUR-PT_,0,1,boil=False)
