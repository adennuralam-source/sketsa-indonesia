"""Adegan 15, "Satu karung lagi": warga ikut menang."""
import sys,pathlib; _K=pathlib.Path(__file__).resolve().parents[3]; sys.path[:0]=[str(_K/'kode'),str(_K/'episode/02/kode')]
from adegan14 import *
from adegan14 import _zig
DUR=35.4; T15=waktu(15); EMAS=((1.04,.94,.80),(1.,.84,.45),.7); KE=semua(EMAS)
def hujan(L,t,x0,x1,n=150,al=1.,v=1500,benih=1,y1=1080,k=.75):
    r=np.random.default_rng(benih)
    for i in range(n): f=r.uniform(0,1); s_=r.uniform(.8,1.3); y=((t*v*s_/1300+f)%1)*(y1+150)-120; L.tempel(GABAH(i),r.uniform(x0,x1)+20*sin(f*9+t*2),y,k*s_,t*8+f*9,al)
def pilar(L):
    for x in(150,1770): L.tempel(TIANG(1100),x,1090,1.0,byg=(10,10,.3))
def jr_piring(k,rt,mulut=0,t=0.,mir=0.): return lambda L,x,y,m:KE['jr'].gambar(L,x,y+18,k,t,rt,(-330,1000-300*mulut),(330,1000-300*mulut),bayang=False,miring=mir,kepala=(0,-18*mulut,0))
GP=lambda n:[L_ for L_ in range(n)]
def isi_padi(n,h): 
    """karung dan gundukan padi di piring kiri"""
    def f(L,x,y,m):
        if h>0: c=L.c; q=[(x-165,y+8),(x-120,y-90*h),(x-40,y-175*h),(x+40,y-172*h),(x+120,y-88*h),(x+165,y+8)]; L.garis(q,10,HITAM,tutup=True,isi='#E9B94A'); r=np.random.default_rng(3); [L.garis([(x+a*140,y-b*150*h*(1-abs(a))),(x+a*140+9,y-b*150*h*(1-abs(a))-4)],6,'#A9772A') for a,b in zip(r.uniform(-1,1,40),r.uniform(0,1,40))]
        karung_isi(n)(L,x,y-(100*h if h>0 else 0)*.6,m)
    return f
def s_hujan(t):
    """padi curian turun ke sisi warga, lalu Juragan melompat ke sisinya"""
    lp=7.62; md=8.35; sd=antara(t,(1.4,.10),(3.2,-.20),(4.0,-.17),(5.4,-.25),(md,-.25),(md+.18,.24),(md+.5,.17),(9.4,.17),(11.8,.27)); g=goncang(t,md+.06,30,.5); hj=ss(.2,1.2,t)*(1-ss(5.6,7.0,t)); kj=antara(t,(md,.34),(9.4,.34),(12.0,.50)); z=antara(t,(0,1.02),(3.0,1.10),(5.9,1.22),(7.3,1.0),(8.3,1.0),(9.3,1.25),(12.9,1.32)); fx=antara(t,(3.0,900),(5.9,760),(7.3,960),(8.3,960),(9.3,1230),(12.9,1230)); fy=antara(t,(0,540),(5.9,560),(7.3,560),(9.3,560)); p=Pentas(L,z,fx,fy,*g,par=.94)
    ms=[9.55+i*.32 for i in range(8)]; am=max([ss(q-.22,q-.05,t)*(1-ss(q+.05,q+.16,t)) for q in ms])
    with p.latar():
        gudang_depan(L,t,sd,isi_padi(6+int(6*ss(1.6,5.0,t)),ss(1.2,4.6,t)),jr_piring(kj,'telan' if am>.2 else 'gigi',am,t) if t>md else batu_isi(3) if t<9.2 else None,timb=True,al=.3,emas=1.,orang=t>md); hujan(L,t,430,760,int(170*hj)); hujan(L,t+.4,100,1800,int(50*hj),.8,1100,5,k=.5)
        for i,q in enumerate(ms):
            v=lin(q-.34,q,t)
            if 0<v<1: X,Y=KD(RT,YT,ZT-9); sc=(kj-.34); L.tempel(BATU(('10','5','20')[i%3]),lerp(1900 if i%2 else 1150,1330,v),lerp(-60 if i%2 else 1000,560-560*sc,v)-160*sin(pi*v),.75*(1-.45*v),v*7)
    with p.depan():
        if t<md: 
            u=lin(lp,md,t); x,y=(1560,1035) if t<lp else (lerp(1560,1330,u),lerp(1035,640,u)-430*sin(pi*u)); KE['jr'].gambar(L,x,y,lerp(.60,.34,u),t,'kaget' if t<6.6 else 'gigi',(-330,1000) if t<lp else (-400,560),(330,1000) if t<lp else (400,560),bayang=t<lp,gepeng=1-.18*ss(7.3,lp,t)*(t<lp))
        KE['sm'].gambar(L,330,1040,.46,t,'biasa',angin=1.5); kret(L,560,1040,.22,t,'senang','sorak',lompat=60*abs(sin(t*6)))
        if t<7.4: L.tempel(teks('PADI WARGA',84,kertas='#FFC928'),420,150,lewat((t-1.6)/.3) if t>1.6 else 0,-.04,byg=(8,12,.35))
        debu(L,1330,760,t-md-.04,.9,9,6,'#E3BF85',420,1.)
    if md<t<md+.07: L.tabir('#FFFFFF',.5)
    cepat(L,t,1330,560,36,520,.35*(t>9.2),'#FFE2B0') if t>9.2 else None
def s_berdiri(t):
    """Pak Mitro bangkit"""
    u=t-12.95; b=ss(13.55,14.75,t); pc=14.55; g=goncang(t,pc,10,.3); p=Pentas(L,1.16+.03*u,960,600,*g)
    with p.latar(): L.tempel(BG('samping',terang=1.02),W/2,H/2); L.tempel(KABUT(128,'#FFC95A'),1100,200,8,0,.4,op=12); motes(L,t,60,.9,EM,9,30)
    with p.depan():
        if b<.35: rebah(L,KE['mt'],520,960,.70,t,'nangis' if t<13.4 else 'yakin',1-b*1.2,1)
        else: KE['mt'].gambar(L,960,1090,.70,t,'yakin',(lerp(-240,-330,1-b),lerp(1050,640,1-b)),(lerp(240,330,1-b),lerp(1050,640,1-b)),miring=.5*(1-b)*1.2,gepeng=lerp(.8,1,b),bayang=b>.8)
        gb=teks('11.000.000',190,'#F4F1E8','#3C444B'); y0=lerp(730,300,ss(.0,1,b)); x0=lerp(760,960,b)
        if t<pc: L.tempel(gb,x0+3*sin(t*50),y0,.86,-.02+.02*sin(t*47)*b,byg=(14,20,.45)); [L.garis([(x0-120+i*110,y0-60),(x0-100+i*110,y0),(x0-140+i*110,y0+50)],7,'#F4F1E8',ss(13.9+i*.2,14.1+i*.2,t)) for i in range(3)]
        else:
            v=t-pc; r=np.random.default_rng(4)
            for i in range(14):
                gx,gy=(i%7-3)*gb.w/7,(i//7-.5)*gb.h/2; c=L.c; c.save(); c.translate(960+gx*.86+gx*2.6*v,300+gy*.86+(r.uniform(-900,-200))*v+1700*v*v); c.rotate(r.uniform(-8,8)*v); c.scale(.86,.86); c.rectangle(-gb.w/14-3,-gb.h/4-3,gb.w/7+6,gb.h/2+6); c.clip(); L.tempel(gb,-gx,-gy); c.restore()
WG=[('mt',15.6,17.9),('t1',18.35,19.7),('t2',18.75,20.05),('t3',19.15,20.4),('t1',20.2,21.25),('t3',20.5,21.5),('t2',20.8,21.75),('t1',21.1,22.0),('t3',21.4,22.25)]
def s_karung(t):
    """satu karung, lalu satu lagi"""
    n=sum(t>b for _,_,b in WG); sd=.27-.30*(0 if n==0 else .22+.78*(n-1)/(len(WG)-1)); st=[b for _,_,b in WG if t>b]; sd+=.02*math.exp(-(t-st[-1])*6)*sin((t-st[-1])*22) if st else 0; z=antara(t,(15.1,1.36),(17.6,1.36),(18.3,1.06),(20.2,1.02),(22.4,1.0)); fx=antara(t,(15.1,520),(17.6,600),(18.3,860),(20.2,960)); fy=antara(t,(15.1,640),(17.6,600),(18.3,560)); g=goncang(t,17.95,6,.2); p=Pentas(L,z,fx,fy,*g,par=.94)
    with p.latar(): gudang_depan(L,t,sd,isi_padi(12+n,1.),jr_piring(.50,'gigi' if n<2 else 'biasa' if n<4 else 'kaget',0,t),al=.3,emas=1.,orang=True)
    with p.depan():
        if t>18.2: KE['sm'].gambar(L,1640,1050,.46,t,'biasa',angin=1.2); kret(L,1420,1055,.22,t,'senang','sorak',lompat=50*abs(sin(t*6)))
        for i,(k,a,b) in enumerate(WG):
            if t<a-.0: continue
            x0=-160 if i else 180; x1=330-(i%3)*70; xs=lerp(x0,x1,ss(0,1,lin(a,b-.55,t))); lm=lin(b-.5,b,t); lk=(t*2.0+i*.3)%1 if t<b-.55 else None; pg=t<b-.5
            if t>b+.35 and i<len(WG)-1: xs=lerp(x1,(-60,90,240,-40,120,60,180,20,100)[i]+20,ss(b+.35,b+1.2,t))
            y=1030+(i%3)*18; KE[k].gambar(L,xs,y,.46 if k!='mt' else .47,t,'yakin' if pg else 'senang' if t>21.8 else 'biasa',(-130,560) if pg else (-215,1050),(130,560) if pg else (215,1050),langkah=lk,pegang=(lambda L,A_,B_:L.tempel(KRS(),0,-1010,.62)) if pg else None)
            if 0<lm<1: L.tempel(KRS(),lerp(xs,590,lm),lerp(y-440,560,lm)-250*sin(pi*lm),lerp(.29,.215,lm),lm*5)
    if 17.95<t<18.6: [L.garis([(590+cos(a)*(70+260*(t-17.95)),470+sin(a)*(70+260*(t-17.95))),(590+cos(a)*(110+420*(t-17.95)),470+sin(a)*(110+420*(t-17.95)))],9,EM,1-(t-17.95)/.65) for a in np.linspace(0,2*pi,12,endpoint=False)]
def s_jungkit(t):
    """timbangannya terjungkit"""
    j=23.75; at=26.35; u=t-j; sd=antara(t,(22.4,-.03),(23.4,-.05),(j,-.10),(j+.10,-.42),(j+.35,-.36),(24.6,-.38)); g=goncang(t,j+.08,44,.6); g2=goncang(t,at,30,.5); v=max(0,u-.06); y=640-700*v if v<1. else -60; z=antara(t,(22.4,1.0),(23.6,1.10),(j+.1,1.0),(25.0,1.0)); p=Pentas(L,z,960,540,g[0]+g2[0],g[1]+g2[1],par=.94)
    with p.latar(): gudang_depan(L,t,sd,isi_padi(21,1.1),jr_piring(.50,'kaget',ss(23.2,23.6,t),t) if u<.06 else None,al=.3,emas=1.,orang=True)
    with p.depan():
        for i,(k,x) in enumerate((('t1',90),('mt',250),('t2',400),('t3',560))): KE[k].gambar(L,x,1050+(i%2)*14-abs(sin(t*8+i))*30*(u>.2),.46,t,'yakin' if u<0 else 'senang',(-215,1050) if u<.2 else (-300,600),(215,1050) if u<.2 else (300,600),kepala=(0,0,0))
        KE['sm'].gambar(L,1640,1050,.46,t,'biasa' if u<0 else 'lebar' if u<1 else 'biasa',angin=1.4)
    if v>0 and t<at+.1:
        q=v/ (at-j); x=1330-120*q; yy=640-1500*(1-(1-min(1,q*1.0))**1.0)*1.05; rt=v*7; c=L.c; c.save(); c.translate(x,yy); c.rotate(rt); KE['jr'].gambar(L,0,330,.40*(1-.25*q),t,'kaget',(-430,600),(430,600),bayang=False); c.restore(); cepat(L,t,x,yy,50,360,.6*(1-q*.5),'#FFF3D0')
    debu(L,1330,820,u-.05,1.,10,8,'#E3BF85',460,1.); bunyi_(L,'sreet',960,260,u-.05,1.0,-.1,.9)
    if 0<u<.07: L.tabir('#FFFFFF',.8)
RT_=[(0,30,22)]+[(i*50,i*26+30,22) for i in range(1,7)]
def s_terbang(t):
    """tujuh gudang ditembus satu per satu"""
    W0=[26.6,28.45,28.95,29.38,29.95,30.35,30.70,31.02]; P_=[KU(*q) for q in RT_]+[KU(350,212,20)]; gg=[goncang(t,q,22-1.5*i,.35) for i,q in enumerate(W0)]; akhir=31.45; z=antara(t,(26.6,1.12),(28.3,1.05),(30.9,1.34),(31.5,1.40),(32.6,1.06),(35.4,1.12)); fx=antara(t,(26.6,900),(28.3,980),(30.9,1420),(31.5,1450),(32.6,860),(35.4,850)); fy=antara(t,(26.6,500),(28.3,540),(30.9,470),(31.5,440),(32.6,520),(35.4,500)); L.isi('#F0A070')
    with L.kamera(z*1.03,min(max(fx,W/2/z/1.03+40),W-W/2/z/1.03-40),min(max(fy,H/2/z/1.03+30),H-H/2/z/1.03-30),sum(q[0] for q in gg),sum(q[1] for q in gg)):
        L.tempel(BG('udara','l',terang=1.02,mekar=.22),W/2,H/2); langit_emas(L,t,.8); lumbung_udara(L,1.); Z=_zig(); 
        for i in range(0,2*(len(Z)-1)): jj=i//2; x,y=lerp(Z[jj][0],Z[jj+1][0],(i%2)/2),lerp(Z[jj][1],Z[jj+1][1],(i%2)/2); h,ln,wd=(12+46*((i*37)%11)/11,(-26+52*((i*53)%13)/13),(8+12*((i*29)%7)/7)); L.garis([(x-wd,y+20),(x+ln-5,y-h),(x+ln+6,y-h*.8),(x+wd,y+20)],3.5,'#2A2A30',tutup=True,isi=('#8D95A0','#A36F5E','#747C87')[i%3],halus=False)
        sk=[(150/ (1+.30*i)) for i in range(8)]
        for i in range(1,8):
            if t>W0[i]: x,y=P_[i]; s_=sk[i]/150; L.bulat(x,y+34*s_,86*s_,26*s_,'#1A1210',al=.9); [L.garis([(x+cos(a)*80*s_,y+34*s_+sin(a)*24*s_),(x+cos(a)*104*s_,y+34*s_+sin(a)*30*s_-46*s_),(x+cos(a+.35)*80*s_,y+34*s_+sin(a+.35)*24*s_)],4,HITAM,tutup=True,isi='#6A6F78',halus=False) for a in np.linspace(0,2*pi,9,endpoint=False)]
        # Juragan memantul dari atap ke atap
        pt=[(KU(0,30,40),26.6)]+[(P_[i],W0[i]) for i in range(1,8)]+[((1900,120),akhir)]
        for (a,ta),(b,tb) in zip(pt,pt[1:]):
            if ta<=t<tb: q=(t-ta)/(tb-ta); i=pt.index((b,tb)); hp=(620,150,120,120,80,60,40,30)[min(7,i-1)]; x=lerp(a[0],b[0],q); y=lerp(a[1],b[1],q)-4*hp*q*(1-q); s_=lerp(sk[min(7,i-1)],sk[min(7,i)],q)/150*(1.5 if i==1 else 1.); c=L.c; c.save(); c.translate(x,y); c.rotate(t*11); KE['jr'].gambar(L,0,130*s_,.17*s_,t,'kaget',(-430,600),(430,600),bayang=False); c.restore()
        for i in range(1,8):
            x,y=P_[i]; s_=sk[i]/150; u=t-W0[i]; debu(L,x,y+20*s_,u,.62*s_,9,20+i,'#E3BF85',330,.9); pecahan(L,x,y,u,.42*s_,12,30+i,('#6A6F78','#7C5142'))
            if 0<u<.75: L.tempel(teks(str(i),260,'#FFF7E2',None,26),x,y-150*s_-60*u,.62*s_*lewat(u/.16)*(1-ss(.5,.75,u)),-.06)
        if 0<t-akhir<.7: u=t-akhir; x,y=1888,126; q=sin(pi*u/.7); [L.garis([(x+cos(a)*70*q,y+sin(a)*70*q),(x-cos(a)*70*q,y-sin(a)*70*q)],7,'#FFFFFF',q) for a in(0,pi/2,pi/4,-pi/4)]
        r=np.random.default_rng(8); [L.bulat(r.uniform(100,1750),900-1000*((t*f+g_)%1),r.uniform(1.6,4.6),None,EM,al=.8*sin(pi*((t*f+g_)%1))) for f,g_ in zip(r.uniform(.12,.3,90),r.uniform(0,9,90))]
    lb=[(28.45,'1 GUDANG' if 0 else '')]
    for t0,s_ in((28.33,'SATU GUDANG'),(29.25,'TIGA GUDANG'),(30.35,'TUJUH GUDANG')):
        u=t-t0
        if 0<u<(.85 if s_[0]!='T' or s_[1]=='I' else 1.5): L.tempel(teks(s_,150,kertas='#FFC928'),480,170,lewat(u/.22),-.05,byg=(12,18,.4))
    if t<26.7: L.tabir('#FFFFFF',.7*(1-(t-26.6)/.1))
def gambar(t):
    (s_hujan if t<12.95 else s_berdiri if t<15.1 else s_karung if t<22.4 else s_jungkit if t<26.6 else s_terbang)(t); L.s.flush(); return L.a
if __name__=='__main__':
    PT_=389/FPS                                                                       # dipotong dua, sisipan adegan18.py di tengahnya
    if sys.argv[1]=='foto': X=sys.argv[2:]; foto(gambar,X,'a15',False); lembar_foto('a15',X)
    else: rekam(gambar,'a15a',PT_,0,1,boil=False); rekam(lambda t:gambar(t+PT_),'a15b',DUR-PT_,0,1,boil=False)
