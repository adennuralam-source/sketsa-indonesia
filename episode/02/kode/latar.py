"""Latar dan benda Episode 2. Semua disimpan di cache."""
import sys,pathlib; _K=pathlib.Path(__file__).resolve().parents[3]; sys.path[:0]=[str(_K/'kode'),str(_K/'episode/02/kode')]
from mesin import *
from konteks import lingkar,bayang,tempel
import konteks as kt
def _sinar(w1='#FFC861',w2='#FFDB8C'):
    I=polos(W+400,H+400,w1,4,5,.12); L=Lembar(W+400,H+400,9); cx,cy=W/2+200,H/2+220
    for i in range(22): a=i*2*pi/22+.05; L.bentuk([(cx,cy),(cx+1700*cos(a),cy+1700*sin(a)),(cx+1700*cos(a+.14),cy+1700*sin(a+.14))],w2,0,lurus=True)
    n=np.clip(1+derau(H+400,W+400,2,5)*.12+derau(H+400,W+400,9,6)*.10,.6,1.1); L.a*=n[...,None]; I.alpha_composite(L.pil()); return I
SINAR=lru_cache(None)(lambda n='sinar',a='#FFC861',b='#FFDB8C':Gbr(simpan(n,lambda:_sinar(a,b))))
KERTAS=lru_cache(None)(lambda w='#F7EDD3',n='kertas':Gbr(simpan(n,lambda:polos(W+300,H+170,w,5,4,.1))))
def _meja(warna='#A96F42',w=W+400,h=H+230):
    I=polos(w,h,warna,9,6,.35); L=Lembar(w,h,10)
    for i in range(8): y=i*200+30; L.garis([(-20,y),(w+20,y+4)],9,(.27,.15,.08),lurus=True); [L.garis([(x,y+40+30*k),(x+130,y+66+20*k),(x+260,y+50+26*k)],5,(.45,.26,.14),alfa=.6) for k,x in enumerate(L.r.uniform(0,w-200,5))]
    I.alpha_composite(L.pil()); return I
MEJA=lru_cache(None)(lambda:Gbr(simpan('meja',_meja)))
def _capt(w='#46505C',tua=True):
    L=Lembar(520,520,31); L.elips(260,260,226,226,None,24) if 0 else None; c=L._ctx(); c.set_source_rgb(*hx(w)); c.set_line_width(24); c.arc(260,260,222,0,2*pi); c.stroke(); c.set_line_width(9); c.arc(260,260,190,0,2*pi); c.stroke()
    c.set_line_width(20); c.set_line_cap(1); c.set_line_join(1); c.move_to(260,140); c.line_to(260,366); c.move_to(196,372); c.line_to(324,372); c.move_to(142,184); c.line_to(378,184); c.stroke()
    for x in(142,378): c.set_line_width(9); c.move_to(x,184); c.line_to(x-44,280); c.move_to(x,184); c.line_to(x+44,280); c.stroke(); c.arc(x,280,50,0,pi); c.close_path(); c.fill()
    c.arc(260,140,16,0,2*pi); c.fill(); L.tindih(L._ambil()); n=derau(520,520,5,4)*.5+derau(520,520,1.4,5)*.4
    if tua: L.a*=np.clip(1.25+n*1.1,.12,1)[...,None]
    return L.getar(.8,12).pil()
CAPT=lru_cache(None)(lambda w='#46505C':Gbr(_capt(w)))
def cap_jatuh(L,x,y,u,k=1.,rot=-.12,w='#46505C'):
    """cap menghantam. u = detik sejak kena"""
    if u>-.14: q=max(0,min(1,(u+.14)/.14)); L.tempel(CAPT(w),x,y,k*(1+1.5*(1-q)**2),rot,min(1,q*2.5))
@lru_cache(None)
def KARTU(i,nama=None):
    kt.KETEMU=['MANDOR'] if nama is None else ['MANDOR','JURAGAN']; return Gbr(kt.kartu(i),j=(163,24))
def _tali():
    I=_meja('#9A6238'); L=Lembar(I.width,I.height,11); tl=lambda x:190+74*(1-((x-1160)/960)**2); p=[(x,tl(x)) for x in range(-40,I.width+80,80)]; L.garis(p,15,goyang=0); L.garis(p,7,'#E9D6A4',goyang=0); y,x=np.mgrid[0:I.height,0:I.width].astype(np.float32); g=np.exp(-(((x-1160)/900)**2+((y-370)/480)**2)); a=np.array(I).astype(np.float32); a[...,:3]+=g[...,None]*np.array([74,52,20]); I=Image.fromarray(a.clip(0,255).astype(np.uint8)); I.alpha_composite(L.pil()); return I
TALI=lru_cache(None)(lambda:Gbr(simpan('tali',_tali)))
tali_y=lambda x:70+74*(1-((x-960)/960)**2)
def _jepit(): J=Lembar(60,110,90); q=[(18,8),(42,8),(44,100),(16,100)]; warnai(J,q,'#E8B86A',luber=0,lurus=True); J.bentuk(q,None,8,lurus=True); J.garis([(16,46),(44,46)],7,goyang=0); return J.pil()
JEPIT=lru_cache(None)(lambda:Gbr(_jepit(),j=(30,40)))
BENDA=lru_cache(None)(lambda n,j=None:Gbr(A+f'benda/{n}.png',j))
def orang_merah(x,y,k,jenis,t0,lama=.7):
    """lima bayangan pelaku, garis merah. jenis 0..4 beda topi"""
    R='#D8281F'; P=lambda *p:[(x+a*k,y+b*k) for a,b in p]; tb=13*max(.7,k); bd=P((-190,40),(-170,-150),(-120,-262),(-50,-300),(-96,-360),(-108,-440),(-70,-520),(0,-546),(70,-520),(108,-440),(96,-360),(50,-300),(120,-262),(170,-150),(190,40)); o=[[bd,tb,R,t0,t0+lama]]; e=t0+lama*.8
    for g in(-1,1): o+=[[P((g*62,-458),(g*24,-436)),tb,R,e,e+.1],[P((g*46,-420),(g*34,-412)),tb*1.3,R,e+.05,e+.12]]
    tp=[P((-116,-480),(-92,-560),(0,-600),(92,-560),(116,-480),(-116,-480)),P((-110,-500),(-60,-556),(40,-562),(110,-496)),P((-84,-540),(-76,-650),(76,-650),(84,-540)),P((-104,-520),(-96,-630),(-44,-566),(0,-650),(44,-566),(96,-630),(104,-520)),P((-120,-500),(-130,-660),(-60,-580),(0,-700),(60,-580),(130,-660),(120,-500))][jenis]
    return o+[[tp,tb,R,t0+lama*.5,t0+lama]]
# ================================================================ makanan, karung, kendaraan
def _piring():
    L=Lembar(1240,760,21); c=(620,430)
    warnai(L,lingkar(*c,560,250,22),'#F1F3EE',jarak=20,tebal=26,luber=0,dasar=.95); L.bentuk(lingkar(*c,560,250,22),None,18); L.bentuk(lingkar(c[0],c[1]-6,430,180,20),'#FFFFFF',9)
    for i in range(16): a=i*2*pi/16; L.bentuk(lingkar(c[0]+496*cos(a),c[1]+216*sin(a),16,9,8),'#2F6FA8',0)
    n=[(330,430),(360,300),(440,200),(560,140),(680,136),(800,196),(880,296),(912,430),(800,500),(620,520),(440,496)]; warnai(L,n,'#FFFDF4',jarak=18,tebal=24,luber=0,dasar=1.); r=L.r
    for _ in range(260):
        x,y=r.uniform(340,905),r.uniform(150,510)
        if ((x-620)/290)**2+((y-430)/(300 if y<430 else 88))**2<.93: a=r.uniform(0,pi); L.garis([(x-9*cos(a),y-7*sin(a)),(x+9*cos(a),y+7*sin(a))],9,'#E9DFC4' if r.random()<.55 else '#FFFFFF',goyang=0)
    L.bentuk(n,None,16)
    for i,(x,y) in enumerate(((250,470),(318,520))): q=[(x-86,y-34),(x+70,y-54),(x+90,y+24),(x-66,y+46)]; warnai(L,q,'#C98A3E',jarak=12,tebal=16,luber=0,dasar=.9); L.bentuk(q,None,13,lurus=True)
    s=lingkar(940,500,92,44,12); warnai(L,s,'#C8402F',jarak=11,tebal=14,luber=0,dasar=.95); L.bentuk(s,None,12)
    for a in(-.5,.1,.6): p=[(600,150),(600+90*sin(a),60),(600+150*sin(a),16),(600+70*sin(a)+22,80),(612,150)]; warnai(L,p,'#4F9A45',jarak=9,tebal=12,luber=0,dasar=.9); L.bentuk(p,None,10)
    return L.getar(.8,12).pil()
PIRING=lru_cache(None)(lambda:Gbr(simpan('piring',_piring)))
def _karung(t='',buka=False,warna='#D2B07A',benih=31):
    L=Lembar(620,760,benih); p=[(110,200),(70,360),(60,560),(96,700),(310,730),(530,700),(562,560),(548,360),(508,200),(430,168),(310,176),(190,168)]; warnai(L,p,warna,sudut=78,jarak=15,tebal=19,luber=0,dasar=.9)
    for y in range(230,700,34): L.garis([(80,y),(310,y+12),(540,y)],4,tuple(v*.78 for v in hx(warna)),alfa=.55)
    if buka:
        L.bentuk([(116,196),(150,120),(310,92),(470,120),(506,196),(310,236)],'#8E6B3E',15); r=L.r; n=[(140,184),(190,96),(310,54),(430,96),(482,184),(310,222)]; warnai(L,n,'#FFFDF4',jarak=14,tebal=18,luber=0,dasar=1.)
        for _ in range(70): x,y=r.uniform(170,450),r.uniform(80,206); a=r.uniform(0,pi); L.garis([(x-8*cos(a),y-6*sin(a)),(x+8*cos(a),y+6*sin(a))],8,'#E9DFC4',goyang=0)
        L.bentuk(n,None,13)
    else: L.bentuk([(190,176),(226,120),(196,52),(310,84),(424,50),(396,120),(430,176)],warna,15); L.garis([(210,140),(310,158),(412,140)],20,'#8A3B2E',goyang=0)
    L.bentuk(p,None,17); z=L.getar(.8,12).pil()
    if t: tulis(z,t,310,480,120,'#5A3E1E')
    return z
KARUNG=lru_cache(None)(lambda t='',buka=False,b=31:Gbr(simpan(f'karung_{t}_{buka}_{b}',lambda:_karung(t,buka,benih=b)),j=(310,722)))
def _pikap():
    L=Lembar(1500,900,41)
    for x,y in((250,330),(470,300),(690,330),(360,160),(580,150)): z=_karung(benih=int(x)).resize((300,368),Image.LANCZOS); a=np.asarray(z).astype(np.float32)/255; a=a.copy(); a[...,:3]*=a[...,3:]; b=np.zeros((900,1500,4),np.float32); b[y-60:y+308,x-60:x+240]=a; L.tindih(b)
    q=[(110,560),(960,560),(960,700),(110,700)]; warnai(L,q,'#5C87A6',jarak=17,tebal=22,luber=0,lurus=True,dasar=.92); L.bentuk(q,None,18,lurus=True); [L.garis([(x,566),(x,694)],9) for x in range(230,960,120)]
    q=[(960,700),(960,330),(1010,290),(1190,290),(1270,470),(1400,500),(1420,560),(1420,700)]; warnai(L,q,'#5C87A6',jarak=17,tebal=22,luber=0,lurus=True,dasar=.92); L.bentuk(q,None,18,lurus=True); L.bentuk([(1020,340),(1170,340),(1226,470),(1020,470)],'#CFE6EA',14,lurus=True); L.bentuk([(1372,540),(1418,540),(1418,590),(1372,590)],'#FFE27A',11,lurus=True); L.garis([(990,560),(1060,560)],12)
    for x in(320,1190): L.elips(x,722,112,112,'#2B2B2D',16); L.elips(x,722,48,48,'#B8BEC4',13)
    return L.getar(.8,12).pil()
PIKAP=lru_cache(None)(lambda:Gbr(simpan('pikap',_pikap),j=(750,834)))
def _jalan(langit='#BFE3EA',tanah='#C9A66B',rumput='#8DB85A',benih=5,w=W+400,h=H+230):
    I=polos(w,h,langit,benih,5,.1); L=Lembar(w,h,benih); r=L.r
    for i,(y,c,a) in enumerate(((560,'#A9CDB0',36),(660,'#8FBE86',28))): p=[(x,y+a*sin(x/190.+i*2)+r.uniform(-10,10)) for x in range(-40,w+120,120)]+[(w+80,h),(-60,h)]; warnai(L,p,c,sudut=8,luber=0,dasar=.85); L.bentuk(p,None,11)
    p=[(-40,800),(w/2,790),(w+40,802),(w+40,h+40),(-40,h+40)]; warnai(L,p,rumput,sudut=6,luber=0,dasar=.9); L.bentuk(p,None,14); p=[(-40,960),(w/2,950),(w+40,962),(w+40,1170),(-40,1170)]; warnai(L,p,tanah,sudut=2,luber=0,dasar=.9); L.garis(p[:3],12); L.garis(p[3:],12)
    for _ in range(60): x,y=r.uniform(0,w),r.choice([r.uniform(820,940),r.uniform(1190,h-10)]); [L.garis([(x+d,y),(x+d*1.8,y-34)],7,'#3F6B34') for d in(-9,0,9)]
    I.alpha_composite(L.getar(.7,12).pil()); return I
JALAN=lru_cache(None)(lambda n='jalan',**k:Gbr(simpan(n,lambda:_jalan(**k))))
@lru_cache(None)
def BULIR(i,w='#FFFDF4'): L=Lembar(70,44,i+60); p=lingkar(35,22,24,11,10); L.bentuk(p,w,6); return Gbr(L.pil())

# ================================================================ tangan merah
def tangan_merah(L,B,T,u,k=1.,lengkung=.25,genggam=0.,t=0.,isi='#FBD9CC',al=1.,arah=None,R='#D8281F',cahaya=1.):
    """lengan keluar dari B menuju T. u 0..1 tumbuh, genggam 0 terbuka .. 1 mencengkeram"""
    if u<=.02: return
    B,T=np.array(B,float),np.array(T,float); d=T-B; n_=np.array([-d[1],d[0]]); K=(B+T)/2+n_*lengkung*(1+.06*sin(t*2.1+B[0])); q=np.linspace(0,min(1,u),22)[:,None]; P=(1-q)**2*B+2*q*(1-q)*K+q*q*T; e=P[-1]-P[-2]; e=e/(np.hypot(*e)+1e-6); w=(62-20*np.linspace(0,min(1,u),22))*k; dP=np.gradient(P,axis=0); N=np.c_[-dP[:,1],dP[:,0]]/(np.hypot(dP[:,0],dP[:,1])[:,None]+1e-6); c=L.c; a0=math.atan2(e[1],e[0]) if arah is None else arah; H_=P[-1]+e*30*k
    J=[]
    for j,(s_,l_) in enumerate(((-.62,.86),(-.22,1.),(.16,1.),(.52,.84))): a=a0+s_*(1-.25*genggam); f=(104*l_*(1-.42*genggam))*k; p=H_+np.array([cos(a),sin(a)])*40*k; m_=p+np.array([cos(a),sin(a)])*f*.55; z=m_+np.array([cos(a+1.5*genggam*(1 if s_>-.4 else 1)),sin(a+1.5*genggam)])*f*.5; J.append((p,m_,z))
    a=a0-1.35+.5*genggam; p=H_+np.array([cos(a),sin(a)])*30*k; J.append((p,p+np.array([cos(a),sin(a)])*38*k,p+np.array([cos(a+.7),sin(a+.7)])*74*k))
    def bentuk(tb,wr,al_):
        c.save(); c.set_line_join(1); c.set_line_cap(1); c.set_source_rgba(*hx(wr),al_); c.new_path(); E1=P+N*w[:,None]; E2=(P-N*w[:,None])[::-1]
        for i,pt in enumerate(np.r_[E1,E2]): (c.move_to if i==0 else c.line_to)(*pt)
        c.close_path(); c.set_line_width(max(.1,tb*2)); (c.fill_preserve(),c.stroke()) if tb>0 else c.fill(); c.new_path(); c.arc(*H_,52*k+tb,0,2*pi); c.fill(); c.set_line_width(33*k+tb*2)
        for p1,p2,p3 in J: c.new_path(); c.move_to(*p1); c.curve_to(*p2,*p2,*p3); c.stroke()
        c.restore()
    if cahaya: 
        q_=1+.2*sin(t*7+B[0]); [bentuk(b*k,R,al*v*q_*cahaya) for b,v in((44,.05),(28,.07),(16,.12))]
    bentuk(7.5*k,R,al); bentuk(-1.5*k,isi,al); 
    for p1,p2,p3 in J[:4]: L.garis([p1*.4+p2*.6,p2],6*k,R,al*.7)
# ================================================================ sawah 2D, timbangan, lumbung, gudang
def _sawah2(langit='#FBE3B0',jauh='#A9C98C',padi=('#E9B83F','#D99A2B'),w=W+400,h=H+230,benih=7,gn='#8FB3B5'):
    I=polos(w,h,langit,benih,5,.1); L=Lembar(w,h,benih); r=L.r; p=[(1200,620),(1430,430),(1560,320),(1620,300),(1690,316),(1830,440),(2060,620)]; warnai(L,p,gn,sudut=60,luber=0,dasar=.8); L.bentuk(p,None,12,tutup=False); p=[(x,600+30*sin(x/210.)) for x in range(-40,w+120,140)]+[(w+80,h),(-60,h)]; warnai(L,p,jauh,sudut=8,luber=0,dasar=.85); L.bentuk(p,None,12)
    for i,y in enumerate((720,850,1010)):
        p=[(x,y+14*sin(x/160.+i)) for x in range(-40,w+120,120)]+[(w+80,h),(-60,h)]; warnai(L,p,padi[i%2],sudut=80,jarak=14,tebal=17,luber=0,dasar=.8); L.bentuk(p,None,12)
        for x in np.arange(-10,w,34-4*i):
            t=(38+16*i)*r.uniform(.8,1.2); yy=y+14*sin(x/160.+i)+6; L.garis([(x,yy+t*.4),(x+r.uniform(-4,4),yy-t*.4),(x+t*.34,yy-t*.62)],6+i,'#8A6A1E' if r.random()<.5 else '#A9802A',goyang=0); L.elips(x+t*.42,yy-t*.52,7+i*2,12+i*3,'#F6D06A',4)
    I.alpha_composite(L.getar(.7,12).pil()); return I
SAWAH2=lru_cache(None)(lambda n='sawah2',**k:Gbr(simpan(n,lambda:_sawah2(**k))))
def timbangan(L,x,y,k=1.,sudut=0.,kiri=None,kanan=None,warna='#6B747C',emas='#C9A227'):
    """timbangan dua piring. (x,y) = kaki. sudut positif: kanan turun. kiri/kanan(L): isi piring, titik nol di dasar piring"""
    c=L.c; c.save(); c.translate(x,y); c.scale(k,k); L.garis([(-130,0),(-96,-44),(96,-44),(130,0)],16,HITAM,tutup=True,isi=warna,halus=False); L.garis([(0,-44),(0,-560)],46,HITAM); L.garis([(0,-44),(0,-560)],20,warna); s_=sin(sudut); cs=cos(sudut); R=330
    ps=[(-R*cs,-560-R*s_),(R*cs,-560+R*s_)]
    for (px,py),isi_ in zip(ps,(kiri,kanan)):
        L.garis([(px,py),(px-150,py+300)],8); L.garis([(px,py),(px+150,py+300)],8); c.save(); c.translate(px,py+300)
        if isi_: isi_(L)
        c.restore(); L.garis([(px-172,py+296),(px-120,py+344),(px,py+360),(px+120,py+344),(px+172,py+296)],14,HITAM,tutup=True,isi=emas)
    L.garis(ps,44,HITAM,halus=False); L.garis(ps,18,emas,halus=False); L.bulat(0,-560,38,38,emas,14); L.garis([(0,-590),(0,-640)],14); L.bulat(0,-650,18,18,emas,11); c.restore()
BATU=lru_cache(None)(lambda n:Gbr(TOK+f'batu_{n}.png',j=(90*Q,(110+60)*Q),skala=1/Q))
def _lumbung():
    L=Lembar(1100,1200,51)
    for x in(230,440,660,870): q=[(x-26,1150),(x-24,800),(x+24,800),(x+26,1150)]; warnai(L,q,'#8A5A34',sudut=86,jarak=9,tebal=12,luber=0,lurus=True,dasar=.95); L.bentuk(q,None,14,lurus=True); L.bentuk([(x-58,816),(x+58,816),(x+48,792),(x-48,792)],'#6E4527',11,lurus=True)
    q=[(170,800),(930,800),(960,430),(140,430)]; warnai(L,q,'#C98F55',sudut=88,jarak=16,tebal=20,luber=0,lurus=True,dasar=.95)
    for x in range(200,940,64): L.garis([(x,436),(x+(x-550)*-.03,794)],7,'#7E5430')
    L.bentuk(q,None,17,lurus=True); L.bentuk([(440,800),(660,800),(660,520),(440,520)],'#6E4527',15,lurus=True); L.garis([(550,526),(550,794)],9); [L.bulat_ if 0 else L.elips(x,664,11,11,'#F2C860',7) for x in(524,576)]
    for x in(300,800): L.bentuk([(x-54,560),(x,506),(x+54,560),(x,614)],'#F2C860',11,lurus=True); L.elips(x,560,14,14,'#B5452F',7)
    q=[(40,450),(300,130),(550,40),(800,130),(1060,450),(900,416),(550,392),(200,416)]; warnai(L,q,'#9A6B3A',sudut=62,jarak=14,tebal=18,luber=0,dasar=.95)
    for i in range(16): x=110+i*58; L.garis([(x,430-26*sin((x-40)/1020*pi)),(550+(x-550)*.42,130+abs(x-550)*.10)],7,'#6A4422')
    L.bentuk(q,None,18); L.garis([(490,20),(550,60),(610,20)],16)
    for i in range(7): y=830+i*46; L.garis([(500-6*i,y),(600+6*i,y)],15)
    L.garis([(506,806),(450,1150)],13); L.garis([(594,806),(650,1150)],13); return L.getar(.8,12).pil()
LUMBUNG=lru_cache(None)(lambda:Gbr(simpan('lumbung',_lumbung),j=(550,1150)))
def _tiang(t=760):
    L=Lembar(220,t+60,52); q=[(76,t+30),(80,30),(140,30),(144,t+30)]; warnai(L,q,'#8A5A34',sudut=86,jarak=9,tebal=12,luber=0,lurus=True,dasar=.95); L.bentuk(q,None,16,lurus=True)
    for i in range(int((t-120)/130)): y=130+i*130; L.bentuk([(84,y+34),(110,y),(136,y+34),(110,y+68)],'#E3B54A',9,lurus=True); L.garis([(82,y+94),(138,y+94)],8)
    L.bentuk([(40,52),(180,52),(168,24),(52,24)],'#6E4527',13,lurus=True); return L.getar(.8,12).pil()
TIANG=lru_cache(None)(lambda t=760:Gbr(simpan(f'tiang{t}',lambda:_tiang(t)),j=(110,t+30)))
def _gudang(cap_=True):
    L=Lembar(1900,1100,53); q=[(80,1060),(80,420),(950,110),(1820,420),(1820,1060)]; warnai(L,q,'#8B949B',sudut=88,jarak=16,tebal=20,luber=0,lurus=True,dasar=.95)
    for x in range(120,1810,58): L.garis([(x,1050),(x,424-(310*(1-abs(x-950)/870)))],6,'#5F6870')
    L.bentuk(q,None,20,lurus=True); L.garis([(30,452),(950,122),(1870,452)],58,HITAM,lurus=True); L.garis([(34,450),(950,122),(1866,450)],30,'#545C63',lurus=True); q=[(560,1060),(560,520),(1340,520),(1340,1060)]; warnai(L,q,'#4C545B',sudut=88,jarak=16,tebal=20,luber=0,lurus=True,dasar=.95); L.bentuk(q,None,18,lurus=True); L.garis([(950,526),(950,1056)],14); [L.elips(x,800,16,16,'#C9A227',9) for x in(906,994)]
    for x in(300,1600): L.bentuk([(x-90,640),(x+90,640),(x+90,780),(x-90,780)],'#2F363C',14,lurus=True); L.garis([(x,646),(x,774)],10)
    z=L.getar(.8,12).pil()
    if not cap_: return z
    c=_capt('#D8DEE2',False).resize((270,270),Image.LANCZOS); z.alpha_composite(c,(815,228)); return z
GUDANG=lru_cache(None)(lambda c=True:Gbr(simpan(f'gudang{int(c)}',lambda:_gudang(c)),j=(950,1060)))
def karung(L,x,y,k=1.,rot=0.,b=31,byg=True): L.tempel(KARUNG('',False,b),x,y,k,rot,byg=(12,14,.28) if byg else None)

def kanvas(L,x,y,k=1.,isi=None,sx=1.,belakang=False,w=900,h=620):
    """kanvas di kaki kayu. (x,y) = tengah bawah kanvas. isi(L): gambar dengan titik nol di tengah kanvas"""
    c=L.c; c.save(); c.translate(x,y); c.scale(k,k)
    for a,b in((-300,-430),(300,430),(0,0)): L.garis([(a*.45,-h-80),(b*1.,330 if a else 250)],40,HITAM,halus=False); L.garis([(a*.45,-h-80),(b*1.,330 if a else 250)],18,'#B77B45',halus=False)
    c.scale(max(.02,abs(sx)),1); L.garis([(-w/2-24,-h-24),(w/2+24,-h-24),(w/2+24,24),(-w/2-24,24)],17,HITAM,tutup=True,isi='#C98F55',halus=False)
    if belakang: L.garis([(-w/2+20,-h+20),(w/2-20,-h+20),(w/2-20,-20),(-w/2+20,-20)],10,HITAM,tutup=True,isi='#E9D9B4',halus=False); L.garis([(-w/2+20,-h/2),(w/2-20,-h/2)],44,HITAM,halus=False); L.garis([(-w/2+20,-h/2),(w/2-20,-h/2)],24,'#B77B45',halus=False)
    else:
        L.garis([(-w/2,-h),(w/2,-h),(w/2,0),(-w/2,0)],9,HITAM,tutup=True,isi='#FFF9E8',halus=False)
        if isi: c.save(); c.rectangle(-w/2+4,-h+4,w-8,h-8); c.clip(); c.translate(0,-h/2); isi(L); c.restore()
    c.scale(1/max(.02,abs(sx)),1); L.garis([(-330,40),(330,40)],44,HITAM,halus=False); L.garis([(-330,40),(330,40)],22,'#B77B45',halus=False); c.restore()
def keringat(L,x,y,t,t0,k=1.,n=2,dx=150):
    for i in range(n):
        u=t-t0-i*.13
        if u>0: q=(u%.95); L.garis([(x+(1 if i%2 else -1)*dx*k,y+q*70*k-24*k),(x+(1 if i%2 else -1)*dx*k+13*k,y+q*70*k+8*k),(x+(1 if i%2 else -1)*dx*k,y+q*70*k+22*k),(x+(1 if i%2 else -1)*dx*k-13*k,y+q*70*k+8*k)],7*k,HITAM,tutup=True,isi='#73C2EA',al=1-ss(.7,.95,q))

def _senja(w=W+400,h=H+230):
    a=np.array(polos(w,h,'#F08A4B',15,5,.12)).astype(np.float32); y=np.linspace(0,1,h)[:,None,None]; k=np.dstack([np.interp(y[...,0],[0,.35,.6,1],v) for v in((92,226,255,255),(60,110,170,190),(110,96,96,110))]); a[...,:3]=a[...,:3]*.25+k*.75; I=Image.fromarray(a.clip(0,255).astype(np.uint8)); L=Lembar(w,h,16); r=L.r
    for y0,c in((120,'#8E4A78'),(230,'#C8605A'),(330,'#F3A05C')): n=Lembar(w,h,int(y0)); n.arsir((-260,y0-60,w+260,y0+70),sudut=-4,jarak=22,warna=c,tebal=27,kuat=.6,alfa=.5); L.tindih(n.a)
    L.elips(1500,520,150,150,'#FFE9A0',0); L.elips(1500,520,120,120,'#FFF6D0',0); I.alpha_composite(L.getar(.7,12).pil()); return I
SENJA=lru_cache(None)(lambda:Gbr(simpan('senja',_senja)))
