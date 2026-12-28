"""Adegan 11, "Seberat gunung": pertarungan pertama."""
import sys,pathlib; _K=pathlib.Path(__file__).resolve().parents[3]; sys.path[:0]=[str(_K/'kode'),str(_K/'episode/02/kode')]
from gudang3d import *
DUR=29.2; T=waktu(11); L=Layar(); K=semua(SEN); TL=(3.45,4.2,4.95)
def besar(t): return antara(t,(3.45,.62),(3.6,.72),(4.2,.72),(4.35,.83),(4.95,.83),(5.12,.98))
def mitro(L): retak(L,790,985,1,1.25,11,4,gepeng=.25); rebah(L,K['mt'],500,985,.54,0.,'nangis',1.,1); L.tempel(teks('11.000.000',190,'#F4F1E8','#3C444B'),690,850,.66,-.02,byg=(14,20,.45))
def berlutut(L,x,y,k,t,rt='biasa',plat=True,**a):
    K['sm'].gambar(L,x,y+(1462-1196)*k,k,t,rt,kaki=False,gepeng=.88,bayang=False,angin=.6,**a)
    if plat: L.tempel(teks('43.000',210,'#F4F1E8','#3C444B'),x,y-690*k/.52,.92*k/.52,-.02+.004*sin(t*46),byg=(14,20,.45))
def s_telan(t):
    gg=[goncang(t,q+.12,13+4*i,.35) for i,q in enumerate(TL)]; dx,dy=sum(q[0] for q in gg),sum(q[1] for q in gg); k=besar(t); z=antara(t,(0,1.),(1.6,1.0),(2.9,1.28),(5.5,1.16)); fx=antara(t,(1.6,960),(2.9,1330)); fy=antara(t,(1.6,540),(2.9,520),(5.5,470)); p=Pentas(L,z,fx,fy,dx,dy); n=sum(t>q-.42 for q in TL)
    with p.latar(): gudang_depan(L,t,.12-.02*n,karung_isi(6),batu_isi(3-n) if n<3 else None)
    with p.depan():
        mitro(L); berlutut(L,400,1035,.52,t,'biasa' if t<3.4 else 'lebar')
        i=next((j for j,q in enumerate(TL) if t<q+.2),None); u=9 if i is None else t-TL[i]; am=ss(-.75,-.35,u)*(1-ss(.02,.2,u)) if u<9 else 0; x=1450
        mx,my=x,1035-(1426-650)*k; rt='telan' if -.3<u<.12 else 'gigi' if t<5.2 else 'tawa'; q=lin(-.42,0,u)
        K['jr'].gambar(L,x,1035,k,t,rt,(-330,1000),(lerp(300,240,am),lerp(1000,330,am)),kepala=(0,-22*am,-.10*am),gepeng=1+.05*math.exp(-min([t-v for v in TL if t>=v]+[9])*8)*sin(t*40),tekuk=(70,90))
        if u<9 and -.42<u<.02: L.tempel(BATU(('10','5','20')[i]),lerp(x+240*k,mx,q),lerp(1035-(1426-330)*k,my,q)-260*sin(pi*q)*k,(1.5)*(1-.55*ss(.7,1,q)),q*6)
        for j,v in enumerate(TL):
            if 0<t-v<.75: L.tempel(teks(('SATU','DUA','TIGA')[j],150,'#FFF7E2',None,18),x-430+j*20,300-90*(t-v),lewat((t-v)/.2)*(1-ss(.5,.75,t-v)),-.08)
    if t>2.9: cepat(L,t,1180,470,40,640,.30+.3*(min([t-v for v in TL if t>=v]+[9])<.2),'#FFE2B0')
def s_bawah(t):
    u=t-5.5; g=goncang(t,7.75,26,.6); k=antara(t,(5.5,.80),(6.6,1.18),(7.0,1.18),(7.75,1.52)); p=Pentas(L,1.+.03*u,960,540,g[0],g[1])
    with p.latar(): L.tempel(BG('bawah',terang=1.12),W/2,H/2); sinar(L,t,.35)
    with p.depan():
        dk=ss(9.35,9.75,t); lo=lin(9.8,10.15,t); K['jr'].gambar(L,1060,1500-2300*lo*lo,k,t,'gigi' if t<7.6 else 'tawa' if t<9.3 else 'gigi',(-360,lerp(1000,1120,dk)),(360,lerp(1000,1120,dk)),gepeng=1-.22*dk*(1-lo)+.25*lo,tekuk=(80,80),bayang=False,miring=.012*sin(t*3))
        K['sb'].gambar(L,330,1240,.44,t,angin=1.2,bayang=False)
        if t>7.75:                                                               # debu atap rontok
            r=np.random.default_rng(3)
            for i in range(40): v=t-7.75-r.uniform(0,.5); X=r.uniform(300,1750); L.bulat(X,60+700*max(0,v)**2+90*max(0,v),r.uniform(3,9),r.uniform(3,9),'#C9A982',al=.8) if v>0 else None
        debu(L,1060,1060,t-9.85,1.5,12,9,'#B99A72',700,1.)
    cepat(L,t,1060,300,46,560,.35*ss(6.9,7.4,t)*(1-ss(8.2,8.8,t))+.6*(lo if t>9.8 else 0),'#FFE2B0'); L.tabir('#FFFFFF',.5*(0<t-7.75<.07))
def s_jatuh(t):
    """bayangan membesar di lantai, lalu benturan pertama"""
    ht=13.75; u=t-ht; g=goncang(t,ht,52,.7); q=ss(10.9,ht,t); z=antara(t,(10.35,1.30),(12.9,1.62),(13.35,1.04),(ht+.12,1.0)); p=Pentas(L,z,960,antara(t,(10.35,740),(12.9,780),(13.35,560),(ht+.12,540)),g[0],g[1])
    with p.latar(): gudang_depan(L,t,.02+.10*math.exp(-max(0,u)*2)*sin(u*9)*(u>0),karung_isi(6),None)
    with p.depan():
        L.tabir('#0B0710',.34*q); L.bulat(960,985,820*(.25+.75*q),120*(.25+.75*q),'#0A0608',al=.20+.5*q); lk=ss(11.4,11.7,t); ag=ss(12.7,13.2,t)
        berlutut(L,960,1010,.36,t,'lebar' if 11.5<t<12.8 else 'biasa',True if t<12.9 else False,kiri=(lerp(-300,-270,ag),lerp(1000,-10,ag)) if ag>.02 else None,kanan=(lerp(300,270,ag),lerp(1000,-10,ag)) if ag>.02 else None,kepala=(0,-6*lk,-.05*lk),pensil=ag<.5,pegang=(lambda L,a,b:L.tempel(PENSIL(SEN),0,-10-1462+(0),.86,0,j=(1574*.52,75))) if ag>.5 else None)
        if t>13.2: v=lin(13.2,ht,t); y=lerp(-1150,286,v**1.35); K['jr'].gambar(L,960,y+345+(10*math.exp(-u*8)*sin(u*60) if u>0 else 0),.95,t,'gigi',(-430,700),(430,700),bayang=False,gepeng=1.06,tekuk=(80,80))
        bintang(L,960,585,u,.62)
    if u>-.33: cepat(L,t,960,580,60,560,.6,'#FFF3D0')
    if 0<u<.08: L.tabir('#FFFFFF',.9)
    elif .08<u<.14: L.tabir('#0A0608',.6)
    bunyi_(L,'duar',1540,330,u,1.05,.08,.95)
def s_tahan(t):
    """menahan. lantai pecah, tenggelam sampai lutut"""
    TP=(16.95,18.55,19.6); gg=[goncang(t,q,k_,.5) for q,k_ in zip(TP,(34,24,30))]; dx,dy=sum(q[0] for q in gg)+2.5*sin(t*61),sum(q[1] for q in gg)+2.5*cos(t*53); tg=sum(ss(q,q+.1,t) for q in TP)/3; z=antara(t,(14.7,1.02),(16.8,1.14),(17.1,1.0),(19.9,1.12),(22.1,1.20)); p=Pentas(L,z,980,antara(t,(14.7,540),(16.8,500),(17.1,540),(19.9,590)),dx,dy)
    with p.latar(): L.tempel(BG('samping',terang=1.12),W/2,H/2); sinar(L,t,.4); motes(L,t,40,.5)
    with p.depan():
        y=900+130*tg; r=np.random.default_rng(int(t*24)); jx,jy=r.normal(0,2.2,2)
        if tg>0: retak(L,980,985,t-TP[0],1.9,14,9,gepeng=.30); L.bulat(980,985,330*ss(0,.4,tg),70*ss(0,.4,tg),'#120A08'); 
        KS_=.47; yp=y+125-(1462+20)*KS_; tinju(L,980+jx,yp-300+jy-6*sin(t*3),1.72,-pi/2+.10,1500)
        L.c.save(); L.c.rectangle(-500,-900,3000,1885+40); L.c.clip()
        K['sm'].gambar(L,980+jx,y+125+jy,KS_,t,'biasa' if t<16.9 else 'meringis',kaki=True,gepeng=.94,bayang=False,angin=.8,pensil=False,kiri=(-300,-20),kanan=(300,-20),kepala=(0,8,0),pegang=lambda L,a,b:L.tempel(PENSIL(SEN),0,-20-1462,1.0,.012*sin(t*40),j=(1574*.52,75))); L.c.restore()
        for i,a in enumerate(np.linspace(0,2*pi,11,endpoint=False)): 
            if tg>0: X,Y=980+cos(a)*(300+30*sin(i*5)),992+sin(a)*64; L.garis([(X-64,Y+16),(X-24,Y-44-(i%3)*16),(X+34,Y-30),(X+66,Y+14)],10,HITAM,tutup=True,isi=('#6B4A30','#7E5A3C')[i%2],halus=False) if sin(a)>-.2 else None
        keringat(L,980,y-240,t,15.0,.8,2,230); [pecahan(L,980,980,t-q,1.1,14,20+i) for i,q in enumerate(TP)]; debu(L,980,1000,t-TP[0],1.1,10,3,'#B99A72',700,1.1)
        if t<14.95: bintang(L,980,330,t-14.68,.7)
    cepat(L,t,980,520,34,620,.28,'#FFE2B0'); bunyi_(L,'trang',430,260,t-14.72,1.15,-.1,1.1); bunyi_(L,'brak',1480,760,t-TP[0],1.05,.08,.9)
    if t-14.7<.07: L.tabir('#FFFFFF',.8)
def s_pukul(t):
    ht=22.75; u=t-ht; g=goncang(t,ht,40,.4)
    if u<.12:
        p=Pentas(L,1.25,960,620,g[0],g[1])
        with p.latar(): L.tempel(BG('samping',terang=1.12),W/2,H/2)
        with p.depan():
            q=lin(22.15,ht,t); K['sm'].gambar(L,900,1080,.60,t,'lebar',kaki=False,bayang=False,pensil=False,kiri=(-300,-20),kanan=(300,-20),pegang=lambda L,a,b:L.tempel(PENSIL(SEN),0,-20-1462,.92,0,j=(1574*.52,75))); tinju(L,lerp(2500,1190,q**2.4),800,1.75,-.06,1900); bintang(L,1050,790,u,1.1)
        cepat(L,t,1000,760,60,460,.7,'#FFF3D0')
        if u>0: L.tabir('#FFFFFF',.85)
        return
    # terbang ke kiri menembus tiga tumpuk karung
    TB=(24.55,25.25,25.95); v=1 if t<26.7 else max(0,1-(t-26.7)/.5)**1; s_=(t-ht)*3400 if t<26.7 else (26.7-ht)*3400+(1-(1-min(1,(t-26.7)/.5))**2)*850; lari_bg(L,-s_); gg=[goncang(t,q,34,.35) for q in TB+(27.2,)]; r=np.random.default_rng(int(t*30))
    with L.kamera(1.05,960,540,sum(q[0] for q in gg),sum(q[1] for q in gg)):
        for i,q in enumerate(TB): x=980+(t-q)*3400*(1 if t<26.7 else 1)+260; 
        for i,q in enumerate(TB):
            x=700+(t-q)*3400; du=t-q
            if -900<x<9000 and du<1.6: tumpukan(L,x if du<0 else 700+du*1500,1010,1.25,du,1,i+4)
        rt=-(t-ht)*5.2 if t<27.2 else -(27.2-ht)*5.2; y=600+60*sin(t*3) if t<26.9 else lerp(600,930,ss(26.9,27.2,t)); c=L.c; c.save(); c.translate(860,y); c.rotate(rt); K['sm'].gambar(L,0,.5*760,.50,t,'lebar',pensil=False,bayang=False,angin=2.,kiri=(-380,700),kanan=(380,700)); c.restore(); c.save(); c.translate(1230+90*sin(t*5),y-170); c.rotate(-rt*1.3); L.tempel(PENSIL(SEN),0,0,.62,0,j=(787,75)); c.restore()
        for i,q in enumerate(TB):
            if 0<t-q<.62: L.tempel(teks(str(i+1),300,'#FFF7E2',None,26),1480,330,lewat((t-q)/.16)*(1-ss(.42,.62,t-q)),.08)
        debu(L,860,1010,t-27.2,1.6,13,8,'#C9A982',900,1.6)
    if v>.05: [L.garis([(X,Y),(X+q,Y)],w_,'#FFF3D0',.5*v,halus=False) for X,Y,q,w_ in zip(r.uniform(-300,W,30),r.uniform(0,H,30),r.uniform(400,1200,30),r.uniform(3,11,30))]
    bunyi_(L,'brak',1330,260,t-27.2,1.05,.06,.9)
    if 0<u-.12<.08: L.tabir('#FFFFFF',.7)
    if t>27.9: L.tabir('#C9A982',.75*ss(27.9,28.9,t)); L.tabir('#0C0808',ss(28.6,29.15,t))
def gambar(t):
    (s_telan if t<5.5 else s_bawah if t<10.35 else s_jatuh if t<14.7 else s_tahan if t<22.15 else s_pukul)(t); L.s.flush(); return L.a
if __name__=='__main__':
    if sys.argv[1]=='foto': X=sys.argv[2:]; foto(gambar,X,'a11',False); lembar_foto('a11',X)
    else: rekam(gambar,'a11',DUR,int(sys.argv[2]),int(sys.argv[3]),boil=False)
