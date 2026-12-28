"""Adegan 4: Tiga malam (38,3 detik). Potongan pertama dipanjangkan 6,3 detik untuk kalimat pembuka (revisi Aden), potongan lain nggak berubah.
Foto: KODE=... python3 adegan4.py foto 2 8 ... | Klip: python3 adegan4.py 0 240 v0.mp4 (jalankan siapkan4.py dulu)"""
import os,sys,math,subprocess,functools; SINI=os.path.dirname(os.path.abspath(__file__)); KODE=os.path.abspath(os.environ.get('KODE',os.path.join(SINI,'../../kode'))); PWD0=os.getcwd()
sys.path[:0]=[KODE+'/adegan',SINI]; os.chdir(KODE+'/adegan'); import numpy as np,cv2,film as f; DESA=f.baca('desa.png'); GUNUNG=f.baca('gunung.png'); os.chdir(PWD0); import panggung as g
from panggung import W,H,FPS,XX,YY,ss,A,f32,Tm,Sm,Rm,putar,ke,Boneka,Tempat,tumpuk,bayang,FL,Z0
from efek4 import *; import json
AWAL,GESER=4.2,6.3; DUR=32.+GESER; C1,C2,C3,C4,C5,C6=4.7,9.5,17.2,20.9,27.0,29.2   # waktu lama; waktu video = waktu ini + GESER. Potongan desa jalan dari -AWAL sampai C1+GESER-AWAL. potongan: desa, hutan terbakar, lereng hujan, tanah longsor, pohon jati, wajah Mbah Karso, dahan
SK,SL,KK,WG,DB=(-150,40,1500,1500),(250,900,700,620),(-250,40,1500,1500),(-200,0,1600,1500),(0,0,1000,360); T={}; TGN=json.load(open(KODE+'/tokoh/pose/pose4.json'))['tangan']
def halus(x): x=min(1.,max(0.,x)); return x*x*(3-2*x)
def kedip(t,*w): return any(abs(t-q)<.07 for q in w)
class TempatZ(Tempat):   # tempat yang tahu letak dunia tiap titik tanahnya, untuk aliran air dan retakan
    def __init__(s,ff):
        super().__init__(ff); d=np.load(ff); z=d['z']; h,w=z.shape; v,u=np.mgrid[0:h,0:w].astype(f32)*2+1; n=math.radians(s.naik); at=-(v-s.vc)/FL*z; s.WX=(s.p[0]+(u-s.uc)/FL*z).astype(f32); s.WY=(s.p[1]+z*math.cos(n)-at*math.sin(n)).astype(f32); s.M=cv2.GaussianBlur((d['m'].astype(f32)/255 if 'm' in d else np.ones_like(z))*(z<200),(0,0),.8)
    def peta(s,i,langkah=2):
        q=s.L[i][1]; tx,tz,ty=s.t3; k_=langkah; hx=(XX[::k_,::k_]+.5-W/2)/s.zm+s.cx; hy=(YY[::k_,::k_]+.5-H/2)/s.zm+s.cy; Q=cv2.remap(q,hx/2,hy/2,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); k=Q/np.maximum(1-tz*Q,.2)
        return ((hx-((hx-s.uc)*tz-FL*tx)*k)/2).astype(f32),((hy-((hy-s.vc)*tz+FL*ty)*k)/2).astype(f32)
def tempat(n,z=0):
    if n not in T: T[n]=(TempatZ if z else Tempat)(SINI+f'/lapisan/{n}.npz')
    return T[n]
def bidik(S,p,zm,ox,oy,gs=(0,0,0)):   # kamera yang menaruh titik dunia p di layar (ox,oy), dijaga tetap di dalam gambar
    S.kamera(0,0,1.,gs); u,v,_=S.titik(*p); cx=u-W/2-(ox-W/2)/zm; cy=v-H/2-(oy-H/2)/zm; a,b=W/2/zm+6,H/2/zm+6; S.kamera(np.clip(cx,a,max(a,S.w-a)),np.clip(cy,b,max(b,S.h-b)),zm,gs)
@functools.lru_cache(None)
def alas(n,y0): a=cv2.imread(g.PS+n+'.png',-1)[...,3]; return y0+np.where((a>120).any(1))[0][-1]/Z0
KB=[alas(f'sk4_kaki{i}',900) for i in range(12)]; WB={j:[alas(f'wg_{j}{i}',0) for i in range(12)] for j in('pemuda','ibu','tani','gendong')}
# ---------------- Semeru Kecil
class Anak(Boneka):
    def __init__(s,arah,rim,tint,kuat=.8): super().__init__(SK,1.218/1090,(600,1326),arah,rim,tint,kuat)
    def atas(s,I,B,kepala,ang=0.,topi=0.,naik=0.,badan='sk4_badan'):   # badan, kepala, topi
        I=s.pasang(I,badan,B); KP=B@putar(ang,600,745); I=s.pasang(I,kepala,KP); return s.pasang(I,'sk4_topi',KP@Tm(0,-naik)@putar(topi,600,500),kuat=.6)
    def lari(s,I,x,y,ppm,fase,kepala,t,miring=8.,ku=1.):
        i=int(fase*12)%12; j=(i+6)%12; lo=max(KB[i],KB[j]); M=s.di(x,y,ppm)@Tm(0,1326-lo-16*abs(math.sin(2*math.pi*fase))); I=s.pasang(I,f'sk4_kaki{j}',M@Tm(30,0),kt=SL,kuat=.3); I=s.pasang(I,f'sk4_kaki{i}',M@Tm(-30,0),kt=SL); b=math.sin(4*math.pi*fase+.6)
        return s.atas(I,M@putar(miring+2.2*math.sin(2*math.pi*fase),600,1060),kepala,3*b-miring*.4,3.5*b,7+7*b)
    def diri(s,I,x,y,ppm,kepala,t,ang=0.,miring=0.,jongkok=0.,gemetar=1.,topi=0.):
        M=s.di(x,y,ppm); q=gemetar*2.2*math.sin(t*47)*(.6+.4*math.sin(t*5)); [s.pasang(I,'sk4_kaki',M@Tm(a,0)@Tm(600,1326)@Sm(1,1-jongkok*.5)@Tm(-600,-1326),kt=SL) for a in(44,-44)]
        return s.atas(I,M@Tm(q,jongkok*130)@putar(miring,600,1060)@Tm(600,1100)@Sm(1,1+.012*math.sin(t*8))@Tm(-600,-1100),kepala,ang+.5*math.sin(t*41)*gemetar,topi)
def warga(I,B,j,x,y,ppm,fase,hadap=1,miring=4.):
    i=int(fase*12)%12; M=B.di(x,y,ppm,hadap)@Tm(0,1400-WB[j][i]-14*abs(math.sin(2*math.pi*fase)))@putar(miring,600,1040); return B.pasang(I,f'wg_{j}{i}',M)

# ---------------- 1. Desa di Telaga Bening, api di lereng
K=f.K; _y,_x=np.mgrid[0:f.lh,0:f.lw].astype(f32)/K
def _malam():
    v=np.clip(_y/f.HOR,0,1)[...,None]; s=(1-v)*A(.020,.032,.085)+v*A(.075,.090,.185); r=np.random.default_rng(6)
    for _ in range(330):
        x,y=int(r.random()*f.lw),int(r.random()**1.2*440*K); b=.15+.75*r.random()**3; s[y,x]+=b; 
        if b>.45: s[y-1:y+2,x]+=b*.35; s[y,x-1:x+2]+=b*.35
    a=f.AW[...,3:]; l=f.AW[...,:3].mean(2,keepdims=True); aw=np.dstack([l*A(.085,.105,.20)+a*A(.012,.018,.04),a*.9]).astype(f32); x2=(np.arange(f.AW.shape[1])-f.MX)[None]/K; hg=np.exp(-(((x2-1500)/620)**2+((_y[:,:1]-430)/250)**2)).astype(f32)[...,None]
    aw[...,:3]+=f.AW[...,:3].mean(2,keepdims=True)*hg*A(.62,.20,.04); s+=np.exp(-(((_x-1500)/680)**2+((_y-470)/210)**2))[...,None]*A(.40,.125,.025)
    ga=GUNUNG[...,3:]; gl=GUNUNG[...,:3].mean(2,keepdims=True); gn=np.dstack([gl*A(.24,.29,.50)+ga*A(.036,.044,.090)+gl*np.exp(-(((_x-1420)/520)**2+((_y-540)/190)**2))[...,None]*A(.85,.28,.06),ga]).astype(f32)
    d=DESA; jd=(ss(.80,.95,d[...,0])*ss(.60,.75,d[...,1])*(d[...,2]<.70)*(_x<800))[...,None]; l=d[...,:3].mean(2,keepdims=True); dn=np.dstack([(d[...,:3]*.5+l*.5)*A(.21,.26,.44)*(1-jd)+jd*A(1.25,.80,.34),d[...,3:]]).astype(f32); return s.astype(f32),aw,gn,dn
LANGIT,AWAN,GNG,DSM=_malam(); X3,Y3=np.meshgrid(np.arange(640,dtype=f32)*3+1.5,np.arange(360,dtype=f32)*3+1.5)
def _puncak():   # garis atas pepohonan dan bukit, tanpa batang kelapa
    a=cv2.resize(DESA[...,3],(640,360),interpolation=cv2.INTER_AREA)>.5; t=np.array([np.argmax(a[:,i]) if a[:,i].any() else 200 for i in range(640)],float)*3; o=np.array([np.percentile(t[max(0,i-22):i+23],80) for i in range(640)]); return np.convolve(np.pad(o,9,'edge'),np.ones(19)/19,'valid')
PC=_puncak(); puncak=lambda x:float(np.interp(x,np.arange(640)*3+1.5,PC))
def garis(y,t): t=t*1.35+.5; return 1455-118*t-.10*(y-420)+46*ambil(NA,np.asarray(y,f32)*.9,np.full_like(np.asarray(y,f32),t*7+40))+12*ambil(NB,np.asarray(y,f32)*2.2,np.full_like(np.asarray(y,f32),t*22))   # muka api di lereng: x menurut y
_r=np.random.default_rng(15); API1=[(a,b,c,i) for i,(a,b,c) in enumerate(_r.random((120,3)))]; API2=[(1010+34*i+20*_r.random(),_r.random(),i) for i in range(28)]
def desa(t):
    e_=(t+AWAL)/(C1+GESER); z=1.05+.13*halus(e_*.95+.02); F=(1060,560); pan=(26-30*e_,6-10*e_); k_=lambda q:1+(z-1)*(.55+.45*q/.6); pp=lambda q:(pan[0]*(.35+.65*q/.6),pan[1]); zd=k_(.6); wl=int(round(zd*(f.WL-F[1])+F[1]+pan[1])); hh=max(wl,H-wl)+40; off=hh-wl; kd=.86+.14*math.sin(t*11)*math.sin(t*7.3+1)
    P=lambda x,y:(zd*x+F[0]*(1-zd)+pp(.6)[0],zd*y+F[1]*(1-zd)+pan[1]+off)
    S=f.warp(LANGIT,k_(0),F,pp(0),W,hh,off); S=f.ov(S,f.warp(AWAN,k_(0),F,pp(0),W,hh,off,dx=f.MX-(t*9)*K)); S=f.ov(S,f.warp(GNG,k_(.3),F,(pp(.3)[0],pan[1]),W,hh,off)); c=[]
    for x,b,i in API2:   # lidah api di balik puncak bukit dan pepohonan
        y=puncak(x)+14; w=float(ss(-60,40,x-garis(y,t)))
        if w>.05: q=P(x,y); api(S,*q,(46+44*b)*zd,(70+95*b)*zd*w*(.9+.1*math.sin(t*5+i)),t,i,1.,c)
    # bukit: bagian yang sudah terbakar jadi hitam, dekat api jadi terang
    gx=garis(Y3[:,:1],t); dj=X3-gx+10*ambil(NB,X3*1.6,Y3*1.6); hb=ss(-6,10,dj); br=(np.exp(-np.maximum(-dj,0)/75)*1.7+np.exp(-np.maximum(-dj,0)/260)*.9)*(1-hb)*kd; bt=np.exp(-(dj/9)**2)*1.1+hb*ss(1.1,2.4,ambil(NC,X3*.8,Y3*2.1)*.8+ambil(NB,X3*.7,Y3*.9)*.9+.25*np.sin(t*4+X3*.3))*np.exp(-np.maximum(dj,0)/150)*.9
    pt=cv2.resize(np.dstack([hb,br,bt]).astype(f32),(f.lw//2,f.lh//2),interpolation=cv2.INTER_LINEAR); D=DSM_[...,:3]*(1-.72*pt[...,:1])+DTR*pt[...,1:2]*A(1.35,.50,.13)+DSM_[...,3:]*pt[...,2:]*A(1.,.36,.05); D=np.dstack([D,DSM_[...,3]]); s_=zd/(K/2); MD=np.array([[s_,0,F[0]*(1-zd)+pp(.6)[0]],[0,s_,F[1]*(1-zd)+pan[1]+off]],f32); S=f.ov(S,cv2.warpAffine(D.astype(f32),MD,(W,hh),flags=cv2.INTER_LINEAR))
    for a,b,e,i in API1:   # muka api di lereng
        x0=float(garis(500.,t)); y=puncak(min(1900,max(x0,900)))+18+a*max(30,600-puncak(min(1900,max(x0,900)))); x=float(garis(y,t))+18*(b-.35)+46*b*(b>.6); 
        if y<600: q=P(x,y); api(S,*q,(13+20*e*e)*zd,(20+44*e*e)*zd*(.55+.6*a),t,100+i,1.,c)
    cahaya(S,c,.10); hx,hy=XX[:hh:8,::8][:hh//8] if 0 else XX[:(hh//8)*8:8,::8],YY[:(hh//8)*8:8,::8]; fx=P(garis(420.,t)+130,0)[0]; ks=np.exp(-((hx-fx-60-(P(0,420)[1]-hy)*.32)/(210+.55*np.maximum(P(0,420)[1]-hy,0)))**2)*ss(P(0,520)[1],P(0,380)[1],hy); S[:(hh//8)*8]=asap(S[:(hh//8)*8].copy(),t,ks,(.24,.115,.085),3,30,14,1.5,.05,.92)
    for i,(j,v,x0) in enumerate((('pemuda',1.,980),('ibu',.86,1040),('gendong',.94,1130),('tani',.9,1215),('ibu',1.03,1330))):   # warga di tepi seberang
        x=x0-118*v*(t+AWAL); q=P(x,609+3*(i%2)); warga(S,WR1,j,*q,21*zd,(t+AWAL)*3.1*v+i*.3,-1)
    n=H-wl; p=(np.arange(n,dtype=f32)+1)/(H*.45); q_=p+.035; xs=np.arange(W,dtype=f32)-W/2; u=(xs[None]*.055/q_[:,None]**.8+t*7)%1024; v=(np.repeat((150*q_**-.5)[:,None],W,1)+t*17)%1024   # danau, sama dengan film.latar
    a=cv2.remap(f.N1,u.astype(f32),v.astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); b=cv2.remap(f.N2,((u*1.3-t*21)%1024).astype(f32),((v*1.7+t*13)%1024).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); ka=np.clip(p*2.2,.06,1)[:,None]; nn=a*.62+b*.38
    my=hh-1-(np.arange(n,dtype=f32)[:,None]+2)+nn*(3+9*ka); mx=xs[None]+W/2+(a*2.5+b*1.5)*ka; R=cv2.remap(S,np.broadcast_to(mx,(n,W)).astype(f32),np.clip(my,0,hh-1).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); fr=.90-.30*np.clip(p,0,1)[:,None,None]; I=np.empty((H,W,3),f32); I[:wl]=S[off:hh]; w_=R*fr+A(.012,.022,.05)*(1-fr)
    w_+=(np.clip((nn-.75)*1.7,0,1)*np.exp(-np.abs(xs[None]+W/2-fx)/(120+420*np.clip(p,0,1)[:,None]))*kd)[...,None]*A(1.,.40,.08)*.75; I[wl:]=w_
    for i,(j,v,x0,y0,h_) in enumerate((('tani',2.9,1420,1010,.0),('pemuda',3.5,2330,1006,.1),('ibu',2.7,1880,1016,.2),('gendong',3.1,2620,1012,.3),('tani',3.3,3900,1008,.5),('ibu',3.0,4150,1015,.7))):   # warga berlari di tepi dekat
        pm=205; x=x0-v*pm*t; warga(I,WR,j,x+(z-1)*(x-F[0]),y0+(1.05-z)*60,pm*z,v*t/1.25+h_,-1)
    tepi_dekat(I,t,z,fx); bara(I,t,70,.9,-60,0,1.0); return I
_r=np.random.default_rng(77); RMP=[(x,_r.uniform(26,78)*(1+.9*(_r.random()<.12)),_r.uniform(-.5,.5),_r.random()) for x in np.sort(_r.uniform(-60,W+60,620))]
def tepi_dekat(I,t,z,fx):   # tanah dan rumput gelap di tepi dekat, tempat warga berlari
    xs=np.arange(0,W+20,20); yt=lambda x:1006+9*np.sin(x*.0061+1)+5*np.sin(x*.017)-(z-1.05)*60; P=np.r_[np.c_[xs,yt(xs)],[[W+20,H+20],[-20,H+20]]].round().astype(np.int32); cv2.fillPoly(I,[P],(.030,.026,.046),cv2.LINE_AA)
    for x,h_,mr,q in RMP:
        y=float(yt(x))+6+38*q*q; a=mr*h_+h_*(.16*math.sin(t*2.3+x*.011)+.09*math.sin(t*4.1+x*.03)); tb=4+3*q; c=.5+.5*math.exp(-((x-fx)/520)**2)*(1-q); B=np.array([[x-tb,y],[x-tb*.4+a*.45,y-h_*.6],[x+a,y-h_],[x+tb*.6+a*.45,y-h_*.6],[x+tb,y]])
        cv2.fillPoly(I,[B.round().astype(np.int32)],(.040+.085*(c-.5),.034+.030*(c-.5),.055),cv2.LINE_AA)
DSM_=cv2.resize(DSM,(f.lw//2,f.lh//2),interpolation=cv2.INTER_AREA); DTR=cv2.resize(DESA[...,:3],(f.lw//2,f.lh//2),interpolation=cv2.INTER_AREA); RDM=f.RD*A(.10,.10,.17,1); GELAP_=(.075,.055,.075); WR=Boneka(WG,1.65/1060,(600,1400),1,(1.15,.46,.10),GELAP_,1.1); WR1=Boneka(WG,1.65/1060,(600,1400),1,(1.,.42,.10),(.03,.025,.04),.5)
# ---------------- 2. Hutan terbakar: Semeru Kecil lari mendekap buku
SA=Anak(-1,(1.25,.52,.12),(.98,.87,.80),1.); WB2=Boneka(WG,1.65/1060,(600,1400),-1,(1.2,.42,.08),(.06,.04,.05),.9); DBB=Boneka(DB,2.7/1000,(500,235),1,(1.,.45,.1),(1.,.9,.8),.4)
_r=np.random.default_rng(21); API3=[(-23+46*(i+.8*_r.random())/17,27.4,3.6+4.*_r.random(),5.5+5*_r.random(),i) for i in range(17)]; API4=[(x,14.8,w,h,40+i) for i,(x,w,h) in enumerate(((-9.6,2.6,3.6),(-6.6,1.9,2.6),(-3.4,1.4,1.7),(3.9,1.7,2.2),(6.7,2.7,3.9),(9.8,2.4,3.2)))]; API5=[(x,8.9,w,h,60+i) for i,(x,w,h) in enumerate(((-4.7,1.15,1.7),(-2.9,.6,.75),(2.6,.55,.7),(4.6,1.25,1.8)))]
def _xs(u): return -4.35+4.55*(1-(1-min(u,2.05)/2.05)**1.55) if u<2.05 else .20-.22*float(ss(2.1,2.5,u))
def bakar(t):
    S=tempat('bakar'); u=t-C1; yk=7.9; x=_xs(u); gy=goyang(t,7*math.exp(-max(u-2.02,0)*4)*(u>2.02),9); zm=1.20+.17*halus(u/4.8); km=np.mean([_xs(max(0,u+q)) for q in np.linspace(-.25,.75,11)]); bidik(S,(km*.80+.35,yk,.80),zm,W/2+gy[0],H*.60+gy[1],(.22-.34*u/4.8,.45*u/4.8,0)); c=[]; I=S.lapis(0,t,0)[...,:3].astype(f32)/255; tk=lambda x,y:S.titik(x,y,z_bakar(x,y))
    def nyala(L,k=1.):
        for a,y,w,h,i in L:
            for o,ww,hh in((-.32,.50,.66),(.33,.46,.58),(.0,.60,1.)) if w>1.5 else ((0,1.,1.),): px,py,p=tk(a+o*w,y); api(I,px,py+.05*p,w*ww*p,h*hh*p*(.92+.12*math.sin(t*4.3+i+o*9)),t,i*3+o*4,1.,c)
    nyala(API3); I_=tumpuk(I,S.lapis(1,t,0)); asap(I,t,.8,(.40,.135,.05),1,34,16,1.7,.35,.55); nyala(API4)
    for i,(j,v,x0) in enumerate((('tani',3.3,-6.5),('ibu',3.0,-3.4),('gendong',3.1,-9.8),('pemuda',3.8,-11.5))): a=x0+v*u; px,py,p=tk(a,14.6); warga(I,WB2,j,px,py,p,v*u/1.3+i*.27,1)
    tumpuk(I,S.lapis(2,t,0)); nyala(API5); tumpuk(I,S.lapis(3,t,0)); cahaya(I,c,.07)
    j=u-1.72   # dahan terbakar jatuh di depannya
    if j>0:
        q=min(j/.36,1.); lp=max(0,j-.36); zb=5.6*(1-q*q)+.22*abs(math.sin(lp*11))*math.exp(-lp*6); bx,by,bp=S.titik(1.85,8.0,z_bakar(1.85,8.0)+.14+zb); mr=-46*(1-q)+7+6*math.exp(-lp*7)*math.sin(lp*20); bayang(I,bx,by+zb*bp,1.2*bp,.5*q,1); DBB.pasang(I,'dahan_bakar',DBB.di(bx,by,bp,1,1,mr)); d=[]
        for e,(a,w,h) in enumerate(((-.95,.34,.55),(-.45,.42,.72),(.10,.46,.85),(.62,.40,.66),(1.05,.28,.44))): r=math.radians(mr); api(I,bx+a*bp*math.cos(r),by+a*bp*math.sin(r)-.02*bp,w*bp,h*bp*(1-.35*(1-q)),t,80+e,1.,d)
        cahaya(I,d,.10)
        if lp>0:
            for a,b,e in np.random.default_rng(5).random((46,3)): v=2.2+3.6*b; w=math.pi*(.08+.84*a); s=lp; bintik(I,bx+(a-.5)*2.2*bp+math.cos(w)*v*s*bp*.7,by-(math.sin(w)*v*s-4.4*s*s)*bp,2.2+2.5*e,(1.,.55,.14),1.6*math.exp(-s*2.4)*(1-e*.4))
    px,py,p=tk(x,yk); fs=(x+4.35)/1.02; bayang(I,px,py,.46*p,.55,1)
    if u<1.98: SA.lari(I,px,py,p,fs,'sk4_k_takut' if u<1.05 or u>1.6 else 'sk4_k_belakang',t,9)
    else:
        w=u-1.98; kj=math.exp(-w*5); kp='sk4_k_takut' if w<.75 else 'sk4_k_kedip' if kedip(w,.78,2.02) else 'sk4_k_belakang' if w<1.55 else 'sk4_k_depan'; SA.diri(I,px,py,p,kp,t,(-3 if .8<w<1.55 else 2)*float(ss(0,.3,w)),-13*kj+(-2.5 if w>.3 else 0),.22*math.exp(-w*4)*min(1,w*12)+.06,1.,-6*kj)
    c=[]; [api(I,a*W,H*1.05,w*W,h*H,t,90+i,.97,c) for i,(a,w,h) in enumerate(((-.01,.17,.36),(.10,.09,.17),(1.02,.19,.42),(.91,.08,.15)))]; cahaya(I,c,.16); bara(I,t,150,1.05,90,(x+3.5)*60); return I*A(1.05,.98,.96)
# ---------------- 3. Lereng gundul diguyur hujan: Mbah Karso
KR=Boneka(KK,1.66/1126,(600,1426),-1,(.62,.80,1.12),(.66,.77,1.02),.75); K3,K3Y=-1.86,7.35; RT=16.05
KIL3=((9.62,.75),(13.9,.55),(RT+.02,.95)); 
def aliran(S,i,t,a):   # air hujan mengalir menuruni lereng
    mx,my=S.peta(i); r=lambda q:cv2.remap(q,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); x,y,m=r(S.WX),r(S.WY),r(S.M); y=y+.22*np.sin(x*1.9+1)+.10*np.sin(x*4.7); n1=ambil(NA,x*15-t*46,y*88); n2=ambil(NB,x*11-t*60,y*60+90); n3=ambil(NC,x*26-t*110,y*70)
    w=(ss(.75,1.55,n1)*.75+ss(.9,1.9,n2)*.55)*(.62+.38*n3)*m*a*np.clip(1.25-y/34,0,1); return cv2.resize(np.maximum(w,0).astype(f32),(W,H),interpolation=cv2.INTER_LINEAR)[...,None]
def _kam3(S,t):
    u=t-C2; e=halus(u/6.4); r=float(ss(RT,RT+.35,t)); gr=min(1,max(0,t-RT+.45)); gy=goyang(t,3.5*gr+8*r*math.exp(-max(t-RT,0)*1.2),10); zm=1.02+.17*e-.05*r; bidik(S,(.35-1.05*e+.62*r,7.6,.62+.40*e-.10*r),zm,W/2+gy[0],H*.50+gy[1],(.30-.42*e,.30*e,0))
def lereng(t):
    S=tempat('lereng_a',1); _kam3(S,t); kl=kilat(t,KIL3); rk=t>RT-.05; B=tempat('lereng_b',1) if rk else None; 
    if rk: _kam3(B,t); yf=3.5+26*max(0,t-RT)**1.15   # retakan merambat ke atas lereng
    I=None
    for i in range(S.n):
        L=S.lapis(i,t,0); w=aliran(S,i,t,L[::2,::2,3].astype(f32)/255) if i>=2 else None
        if rk and i>=1:
            L2=B.lapis(i,t,0); mx,my=B.peta(i,4); wy=cv2.remap(B.WY,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); k=cv2.resize(ss(1.2,-.4,wy-yf+.45*ambil(NA,mx,my)).astype(f32),(W,H),interpolation=cv2.INTER_LINEAR)[...,None]; L=(L*(1-k)+L2*k+.5).astype(np.uint8)
        I=tumpuk(I,L)
        if w is not None: I+=w*A(.30,.38,.52)*(.55+.9*kl)
    percik(I,t,lambda a,b:(lambda x,y:S.titik(x,y,z_lereng(x,y)))(-6+12*a,4.6+9*b),60,1.)
    x,y,p=S.titik(K3,K3Y,z_lereng(K3,K3Y)+.02); kg=t>RT+.16; j=math.exp(-max(t-RT-.16,0)*6)*kg; gm=float(ss(RT+.2,RT+.5,t)); bayang(I,x,y,.55*p,.45,1); M=KR.di(x,y,p,1-.02*j,1+.03*j+.006*math.sin(t*1.9),-1.5+2.5*gm+.8*math.sin(t*31)*gm*.6)
    KR.pasang(I,'kr2_badan',M); KR.pasang(I,'kr2_lengan',M@putar(4*math.sin(t*1.1)-10+22*gm,460,815),kuat=0); an=2.6*math.sin(t*1.15)*(1-gm)+3*float(ss(12.4,13.4,t)*(1-ss(15.2,15.9,t))); KR.pasang(I,'kr4_depan_kaget' if kg else 'kr4_depan_kedip' if kedip(t,10.6,12.9,14.6,15.4) else 'kr4_depan',M@putar(an,600,830))
    if rk:   # debu dan kerikil di sepanjang retakan
        for a,b,e in np.random.default_rng(9).random((70,3)):
            wy=4.+22*a; s=t-RT-((wy-3.5)/26)**.87
            if s>0: wx=-1.05+.20*wy+.55*math.sin(wy*.55+.6)+.28*math.sin(wy*1.7); q=S.titik(wx+(b-.5)*1.2*s*2,wy,z_lereng(wx,wy)+.15+(2.2+2*e)*s-4.6*s*s); r=q[2]*(.010+.026*e*e); al=1
            if s>0 and q[1]<H+40: kerikil(I,q[0],q[1],r,tuple(float(v)*(.5+.5*e) for v in(.13,.115,.13)),a)
    I*=1+A(.95,1.10,1.45)*kl*.95; I+=A(.05,.06,.10)*kl; hujan(I,t,float(ss(C2-1.2,C2+1.,t))*.5+.5,terang=1+.6*kl); return I
# ---------------- 4. Gunungnya turun: tanah longsor
NL=114; ZL=1920/1344*1.07; FS=FL*1344/2120; WL4=Boneka(WG,1.65/1060,(600,1400),1,(.55,.72,1.05),(.07,.075,.11),.9); KIL4=((17.26,1.),(18.75,.7),(19.9,.8))
def _titik4(x,y,z,gx,gy): n=math.radians(5.5); d1,d2=y,z-1.75; dl=d1*math.cos(n)+d2*math.sin(n); at=-d1*math.sin(n)+d2*math.cos(n); return FS*x/dl*ZL+W/2+gx,-FS*at/dl*ZL+H/2+gy,FS/dl*ZL
LGT4=None
def longsor(t):
    global LGT4
    u=t-C3; n=min(NL-1,int(round(u*FPS))); d=np.load(SINI+f'/lapisan/lereng/{n:03d}.npz'); c,z=d['c'],d['z'].astype(f32); kl=kilat(t,KIL4); gx,gy,_=goyang(t,2.+10*halus(u/3.2),9.5); M=np.array([[ZL,0,W/2-672*ZL+gx],[0,ZL,H/2-378*ZL+gy]],f32)
    if LGT4 is None: v=np.linspace(0,1,H,dtype=f32)[:,None,None]; LGT4=((1-v)*A(.045,.065,.125)+v*A(.20,.25,.36))*np.ones((1,W,1),f32); nw=.5*ambil(NA,XX*.10,YY*.24)+.5*ambil(NB,XX*.12,YY*.28); LGT4=LGT4*(1+.22*nw[...,None])
    h,w=c.shape[:2]; zs=cv2.resize(z,(w//4,h//4),interpolation=cv2.INTER_AREA); kb=(1-np.exp(-np.maximum(z-9,0)/62))[...,None]; a=c[...,3:].astype(f32)/255; q=c[...,:3].astype(f32)/255; l=q.mean(2,keepdims=True); hg=ss(.10,.30,q[...,0]-q[...,2])[...,None]; r=(l*.42+q*.58)*A(.86,.97,1.22)*1.05*(1-hg)+q*hg; yf0=muka_longsor(0.,u); lm=ss(yf0-.5,yf0+2.5,z)[...,None]*(1-hg)*(z<200)[...,None]; r=r*(1+lm*(A(1.08,.80,.58)-1)); r=r*(1-kb)+a*kb*(A(.17,.21,.30)*(1-lm)+A(.215,.205,.235)*lm); L=cv2.warpAffine(np.dstack([r,a]).astype(f32),M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); L=np.clip(L,0,1.2); s=cv2.GaussianBlur(L[...,:3],(0,0),1.6); L[...,:3]=np.clip(L[...,:3]+.45*(L[...,:3]-s),0,1.2); I=LGT4*(1-L[...,3:])+L[...,:3]
    # debu di muka longsor
    yf=muka_longsor(0.,t-C3); Z=cv2.warpAffine(z,np.array([[ZL/8,0,M[0,2]/8],[0,ZL/8,M[1,2]/8]],f32),(W//8,H//8),flags=cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE); k=np.exp(-((Z-yf-3)/(5+.10*yf))**2); k=np.maximum(k,cv2.GaussianBlur(np.roll(k,-9,0),(0,0),6)); k=cv2.GaussianBlur(k,(0,0),3); asap(I,t,k,(.33,.30,.31),2,44,30,1.1,-.15,.80)
    for i,(j,x0,y0,vx,vy,h_) in enumerate((('pemuda',6.3,12.4,-3.3,-1.5,0.),('tani',2.7,10.6,-3.0,-1.1,.35),('ibu',4.9,9.6,-2.9,-.9,.6),('gendong',8.6,10.4,-3.2,-1.2,.2))):
        x,y=x0+vx*u,max(4.2,y0+vy*u); px,py,p=_titik4(x,y,z_longsor(x,y)+.03,gx,gy); warga(I,WL4,j,px,py,p,u*2.7+h_,-1,7)
    for i,(a,b,e) in enumerate(np.random.default_rng(8).random((34,3))):   # gumpal tanah beterbangan
        s=(u*1.15+a*1.3)%1.3; q=ss(.8,2.6,u); yy=max(5,yf-1-5*s*b); x=(b-.5)*yy*1.5; px,py,p=_titik4(x,yy,z_longsor(x,yy)+1.2+(3+3*e)*s-5.2*s*s,gx,gy); 
        if q>.05 and s>.02: kerikil(I,px,py,p*(.02+.07*e*e)*q,(.085,.07,.075),a)
    I*=1+A(.95,1.10,1.45)*kl*.80; I+=A(.04,.05,.09)*kl; hujan(I,t,1.,-.26,terang=.95+.6*kl); return I
# ---------------- 5. Pohon jati terakhir: Mbah Karso mengangkat Semeru
S5=Anak(-1,(.62,.80,1.12),(.70,.80,1.03),.75); X5,Y5=.70,8.55; TB1,NA1,NA2,RG,PJ=22.35,22.72,23.72,23.45,24.62   # tiba, mulai angkat, tangan lurus, meraih dahan, sudah memeluk dahan
KIL5=((21.15,.65),(23.7,.45),(25.9,.8)); ZT5=z_dahan(1.75,9.2); ZD=lambda x:ZT5-.3+8.6*4/11-.42+(1.95-x)*.045-.10*math.sin((1.95-x)/2.85*3.1)+.05*math.sin((1.95-x)/2.85*7)   # tinggi dahan di x
POHON5=((-6.2,14.5,21.3,1.15,-1),(4.9,17.5,22.9,.95,1),(-2.3,21.,23.9,1.1,-1),(7.6,15.,24.9,1.2,1),(-9.4,19.,25.3,1.,1),(2.4,24.,21.9,.9,-1))
def _roboh(I,S,t):   # pohon hangus di belakang tumbang satu per satu
    global PHN
    try: PHN
    except NameError: PHN=np.load(SINI+'/lapisan/pohon.npy')
    h,w=PHN.shape[:2]
    for x,y,t0,s,ar in sorted(POHON5,key=lambda q:-q[1]):
        px,py,p=S.titik(x,y,z_dahan(x,y)-.4); q=max(0,t-t0); an=ar*min(88,1.5*math.sin(t*9+x)*.2*(q==0)+34*q**2.3); k=p*16/FL*s; m=Tm(px,py)@Rm(math.radians(an))@Sm(k)@Tm(-w/2,-(h/2+FL*math.tan(math.atan2(5.6+1.,16)))); c=np.array([ke(m,a,b) for a,b in((0,0),(w,0),(0,h),(w,h))]); x0,y0=np.maximum(np.floor(c.min(0)).astype(int),0); x1,y1=np.ceil(c.max(0)).astype(int)+1; x1,y1=min(x1,W),min(y1,H)
        if x1>x0 and y1>y0: L=cv2.warpAffine(PHN,(Tm(-x0,-y0)@m)[:2].astype(f32),(x1-x0,y1-y0),flags=cv2.INTER_AREA if k<.6 else cv2.INTER_LINEAR).astype(f32)/255; a=L[...,3:]; kb=1-math.exp(-(y-9)/22); r=np.s_[y0:y1,x0:x1]; I[r]=I[r]*(1-a)+L[...,:3]*(1-kb)+a*kb*A(.20,.25,.35)
def _anak5(I,M,kepala,t,lengan,kaki,ang=0.,depan=0):   # badan satu tangan di buku, tangan lain meraih. lengan: sudut, kaki: ayunan
    for a,b in((40,kaki),(-40,-kaki*.7)): S5.pasang(I,'sk4_kaki',M@Tm(a,0)@putar(b,600,1080),kt=SL)
    S5.pasang(I,'sk4_angkat',M); S5.pasang(I,'sk4_lengan',M@putar(lengan,720,815),kuat=0); KP=M@putar(ang,600,745); S5.pasang(I,kepala,KP); S5.pasang(I,'sk4_topi',KP@putar(1.5*math.sin(t*5),600,500),kuat=.6)
def pohon(t):
    S=tempat('dahan'); u=t-C4; e=halus(u/3.2); kl=kilat(t,KIL5); gt=2.2+3.2*float(ss(21.3,21.5,t)*(1-ss(22.6,23.4,t))+ss(24.9,25.2,t)); gx,gy,_=goyang(t,gt,9); zm=1.20+.04*e+.12*halus((u-3.4)/2.7); bidik(S,(.30+.15*e,9.0,ZT5+1.58+.16*e),zm,W/2+gx,H*.50+gy,(-.25+.42*u/6.1,.2*e,0)); I=None
    I=tumpuk(I,S.lapis(0,t,1.)); asap(I,t,.9,(.15,.185,.26),4,10,40,2.,.5,.5); tumpuk(I,S.lapis(1,t,1.)); lumpur(I,S,t,13.2+26*(1-halus((t-21.2)/4.6))); _roboh(I,S,t); hy=YY[::8,::8]; _,yb,_=S.titik(0,14,z_dahan(0,14)); asap(I,t,np.exp(-((hy-yb+30)/150)**2)*ss(20.9,24.5,t),(.21,.225,.275),6,26,46,1.2,.1,.75)
    jl=1-float(ss(TB1-.35,TB1,t)); xk=X5-3.0*max(0,1-(t-C4+.35)/(TB1-C4+.35))**1.15 if t<TB1 else X5; x,y,p=S.titik(xk,Y5,z_dahan(xk,Y5)+.03+.07*halus((t-NA2)/.5)); l=t*10.5; na=abs(math.sin(l))*jl; a=halus((t-NA1)/(NA2-NA1)); dr=.05*math.sin(min(1,max(0,(t-NA1+.25)/.35))*math.pi); lp=float(ss(PJ,PJ+.5,t))
    MK=KR.di(x,y-na*.05*p,p,1+.5*dr,1-dr+.02*a,jl*(5+2*math.sin(l))+.35*math.sin(t*37)*a*(1-lp)); m=1.218/1090; mk=KR.m
    # Semeru: di punggung, diangkat, meraih dahan, lalu memeluknya
    zk=z_dahan(X5,Y5)+.03; tahan=zk+(1426-TGN[17][1])*mk-.12   # telapak kaki di atas tangan Mbah Karso
    xg,zg=xk-.40,z_dahan(xk,Y5)+.03+.50+na*.05; naik=halus((t-RG)/(PJ-RG)); xd=X5+.02; zpeluk=ZD(xd)-(1326-1062)*m
    X=xg+(xd-xg)*halus((t-NA1-.28)/.62); Zz=zg+(tahan-zg)*halus((t-NA1)/.8); Zz=Zz+(zpeluk-Zz)*naik; Yy=Y5+.35+(9.2-Y5-.35)*a; sx,sy,sp=S.titik(X,Yy,Zz); peluk=t>PJ-.10; MS=S5.di(sx,sy,sp,1,1,(-9*(1-a) if t<NA2 else 0)+(3.5*math.sin(t*3.1)*(1-naik) if t>NA2 else 0))
    kp='sk4_k_takut' if t<TB1 else 'sk4_k_kedip' if kedip(t,22.6,24.15,26.35) else 'sk4_k_depan' if t<NA1+.5 else 'sk4_k_takut' if t<PJ else 'sk4_k_bawah'
    def anak(J):
        if peluk: w=math.exp(-(t-PJ+.10)*5); N=MS@putar(3*w*math.sin(t*20),600,900); S5.pasang(J,'sk4_d_badan',N); K_=N@putar(1.5*math.sin(t*2.2),600,745); S5.pasang(J,kp,K_); S5.pasang(J,'sk4_topi',K_,kuat=.6)
        elif t<NA1: [S5.pasang(J,'sk4_kaki',MS@Tm(q,0)@putar(-24+8*math.sin(l+q),600,1080),kt=SL) for q in(40,-40)]; S5.atas(J,MS,kp,3*math.sin(l)*jl,2*math.sin(l+1)*jl)
        else: r=float(ss(NA2-.45,RG,t)); _anak5(J,MS,kp,t,20-108*r+6*math.sin(t*9)*(1-r)*a,10*math.sin(t*6.5)*(1-naik)+16*naik*math.sin(t*11),2*math.sin(t*2.4)-5*r)
    if t>=NA1: anak(I)
    tumpuk(I,S.lapis(2,t,1.)); percik(I,t,lambda a_,b_:(lambda q,w:S.titik(q,w,z_dahan(q,w)))(-3.5+7*a_,6.6+4*b_),40,.9); bayang(I,x,y,.55*p,.45,1)
    if t<NA1: anak(I)
    if peluk: S5.pasang(I,'sk4_d_tangan',MS,kuat=0)
    KR.pasang(I,'kr2_badan',MK); i=int(round(17*a)); kk='kr4_k_sedih' if t<TB1 else 'kr4_k_kedip' if kedip(t,22.55,24.3) else 'kr4_k_tatap' if t>PJ+.3 else 'kr4_k_sedih'
    KR.pasang(I,kk,MK@putar(-4*a+1.5*math.sin(t*2.1)+(2.5*math.sin(l) if t<TB1 else 0),600,840)); 
    if t<NA1:   # berlari sambil menggendong: tangan kiri menahan Semeru, tangan kanan mengayun
        an=-62+68*halus((t-NA1+.2)/.2); KR.pasang(I,'kr2_lengan',MK@putar(an+5*math.sin(l)*jl,460,815),kuat=0); KR.pasang(I,'kr2_lengan',MK@Tm(1200,0)@Sm(-1,1)@putar(an+4+16*math.sin(l+1)*jl,460,815),kuat=0)
    else: KR.pasang(I,f'kr4_tgn{i}',MK,kuat=0)
    I*=1+A(.95,1.10,1.45)*kl*.8; I+=A(.04,.05,.09)*kl; hujan(I,t,.9,-.24,(0,1,2),.85+.6*kl); return I
# ---------------- 6. Wajah Mbah Karso
KD=Boneka(KK,1.66/1126,(600,1426),-1,(.70,.88,1.18),(.76,.85,1.05),.85)
def wajah(t):
    S=tempat('dahan'); u=t-C5; gx,gy,_=goyang(t,1.6,8); e=halus(u/2.2); S.kamera(1,1,1); bidik(S,(-1.0,13.,ZT5+1.9),2.3+.08*e,W/2,H*.52,(0,0,0)); h=W//4,H//4
    if 'lt6' not in T: I=None; [None for i in range(2) if (lambda:0)()]; J=tumpuk(None,S.lapis(0,27.,0)); tumpuk(J,S.lapis(1,27.,0)); T['lt6']=cv2.GaussianBlur(cv2.resize(J,h,interpolation=cv2.INTER_AREA),(0,0),4.5)
    q=1.06+.05*e; M=np.array([[q*4,0,W/2*(1-q)+gx*.5],[0,q*4,H/2*(1-q)+gy*.5]],f32); I=cv2.warpAffine(T['lt6'],M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)*1.05; asap(I,t,.8,(.18,.22,.31),8,12,46,2.4,.4,.5); hujan(I,t,.9,-.22,(0,1),.8)
    p=790+60*e; bc=.5+.5*math.sin(t*15); bicara=1. if 27.42<t<28.75 else 0.; lt=float(ss(28.25,29.1,t)); M=KD.di(W/2+10+gx*.8,H*.62+(1426-640)*KD.m*p+gy*.8,p,1,1+.006*math.sin(t*2.3)); nk=float(ss(28.15,29.15,t)); mk=1.218/1090/KD.m   # telapak kaki Semeru terangkat dari tangan Mbah Karso
    for a_,b_ in((52,7),(-52,-6)): N=M@Tm(600+a_*mk,268-430*nk-10*math.sin(t*3+a_))@Sm(mk)@Rm(math.radians(b_*(1+nk)*math.sin(t*4.1+a_)+b_))@Tm(-600,-1326); p0=KD.ppm; KD.ppm=p0*mk; KD.pasang(I,'sk4_kaki',N,kt=SL); KD.ppm=p0
    KD.pasang(I,'kr2_badan',M); an=-6+1.6*math.sin(t*2.0)+bicara*1.1*math.sin(t*9.5)
    kk='kr4_k_senyum' if t>28.35 else 'kr4_k_tatap'; KP=M@putar(an,600,840)@Tm(600,840)@Sm(1-.008*bicara*bc,1+.014*bicara*bc)@Tm(-600,-840); KD.pasang(I,kk,KP); KD.pasang(I,f'kr4_tgn{int(round(17-3*lt))}',M@Tm(0,6*math.sin(t*3)),kuat=0)
    for a,b,e_ in np.random.default_rng(4).random((9,3)):   # air hujan menetes dari kopiah
        s=((t*(.8+.5*e_)+a*3)%1.4); q=ke(KP,360+480*a,452+20*b+430*max(0,s-.35)**2*3); r=max(2.,p*.0055*(1+e_)); cv2.ellipse(I,(int(q[0]),int(q[1])),(int(r),int(r*(1.3+2.2*max(0,s-.35)))),0,0,360,(.50,.61,.78),-1,cv2.LINE_AA)
    hujan(I,t+3,.8,-.22,(2,3),.8); return I
# ---------------- 7. Di dahan: jangan lihat ke bawah
S7=Anak(-1,(.70,.88,1.18),(.78,.86,1.05),.85); KIL7=((29.9,.4),)
def dahan(t):
    if 'dk' not in T: d=np.load(SINI+'/lapisan/dahan_dekat.npz'); T['dk']=(d['c'],d['g'])
    c,gd=T['dk']; u=t-C6; n=min(89,int(u*FPS)); d=np.load(SINI+f'/lapisan/bawah/{n:03d}.npz')['c'].astype(f32)/255; gx,gy,_=goyang(t,2.4,8.5); e=halus(u/2.8); l=d[...,:3].mean(2,keepdims=True); b=(l*.45+d[...,:3]*.55)*A(.72,.86,1.20)*.80+(1-d[...,3:])*A(.07,.09,.14); b=cv2.GaussianBlur(b,(0,0),1.7); b=np.clip((b-.13)*1.45+.10,0,1); q=1920/640*1.12; I=cv2.warpAffine(b,np.array([[q,0,W/2-320*q+gx*.4],[0,q,H/2-180*q+gy*.4]],f32),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); kl=kilat(t,KIL7); asap(I,t,.8,(.15,.18,.25),9,-14,34,2.2,.35,.45); hujan(I,t,.9,-.18,(0,1),.8)
    h,w=c.shape[:2]; zm=1.02+.10*e; xb,zb=.02,None; nk=math.radians(-4); by=9.2; bz=.62-.3+8.6*4/11-.42+(1.95-xb)*.045-.10*math.sin((1.95-xb)/2.85*3.1)+.05*math.sin((1.95-xb)/2.85*7)
    def tt(x,y,z): d0,d1,d2=x+.20,y-5.5,z-3.45; dl=d1*math.cos(nk)+d2*math.sin(nk); at=-d1*math.sin(nk)+d2*math.cos(nk); return w/2+FL*d0/dl,h/2-FL*at/dl,FL/dl
    uu,vv,p=tt(xb,by,bz); ay=2.2*math.sin(t*1.9); M=Tm(W/2+gx+10,H*.705+gy+ay)@Sm(zm)@Tm(-uu,-vv); m=1.218/1090; K_=Tm(*ke(M,uu,vv))@Sm(p*zm*m)@Tm(-600,-1062)@putar(1.2*math.sin(t*1.7),600,1062); S7.ppm=p*zm*m; gem=1.6*math.sin(t*49)
    S7.pasang(I,'sk4_d_badan',K_@Tm(gem,0)); mt=t>30.62; kp='sk4_k_rapat' if mt else 'sk4_k_kedip' if kedip(t,29.5,30.58) else 'sk4_k_depan' if t<29.62 else 'sk4_k_bawah'
    B=cv2.resize(gd,(w,h),interpolation=cv2.INTER_LINEAR) if 'gdb' not in T else T['gdb']; T['gdb']=B; G=np.array(np.linalg.inv(M),f32); mx=G[0,0]*XX+G[0,2]; my=G[1,1]*YY+G[1,2]; bb=cv2.remap(B,mx,my,cv2.INTER_LINEAR); mx=mx+bb*(7*np.sin(t*4.1+my*.012)+4*np.sin(t*7.3+mx*.02)); my=my+bb*4*np.sin(t*5.2+mx*.014); L=cv2.remap(c,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT); tumpuk(I,L)
    S7.pasang(I,'sk4_d_tangan',K_@Tm(gem,0),kuat=0); KP=K_@Tm(gem,14*float(ss(30.6,30.75,t)))@putar((3 if t>29.62 else 0)+1.5*math.sin(t*2.2)+5*float(ss(30.6,30.8,t)),600,745); S7.pasang(I,kp,KP); S7.pasang(I,'sk4_topi',KP@putar(2.*math.sin(t*4.6),600,500),kuat=.6)
    I*=1+A(.95,1.10,1.45)*kl*.6; hujan(I,t+3,.9,-.18,(2,3),.8); return I
def bingkai(n):
    T_=n/FPS; t=(n-round(GESER*FPS))/FPS; I=desa(T_-AWAL) if t<C1 else bakar(t) if t<C2 else lereng(t) if t<C3 else longsor(t) if t<C4 else pohon(t) if t<C5 else wajah(t) if t<C6 else dahan(t)
    I=f.akhir(np.clip(I,0,1.7).astype(f32))
    if T_<.6: I=I*ss(0,.6,T_)
    if t>31.05: I=I*(1-ss(31.05,31.9,t))
    return f.u8(I)
if __name__=='__main__':
    os.makedirs(SINI+'/hasil',exist_ok=True)
    if sys.argv[1]=='foto':
        for n in sys.argv[2:]: cv2.imwrite(SINI+f'/hasil/f_{float(n):05.2f}.jpg',bingkai(int(round(float(n)*FPS)))[...,::-1],[1,92])
    else:
        a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-g','60','-threads','1','tmp_'+o],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(bingkai(n).tobytes())
        p.stdin.close(); assert p.wait()==0; os.rename('tmp_'+o,o); print(o,'jadi',flush=True)
