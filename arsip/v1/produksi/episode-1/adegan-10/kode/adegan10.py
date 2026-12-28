"""Adegan 10: Alis yang salah paham (32,5 detik).
Foto: KODE=... python3 adegan10.py foto 2 8 ... | Klip: python3 adegan10.py 0 240 v0.mp4 (jalankan siapkan10.py dulu)"""
import os,sys,math,json,functools,subprocess; SINI=os.path.dirname(os.path.abspath(__file__)); KODE=os.path.abspath(os.environ.get('KODE',os.path.join(SINI,'../../kode'))); PWD0=os.getcwd()
sys.path.insert(0,KODE+'/adegan'); os.chdir(KODE+'/adegan'); import numpy as np,cv2,film as f; os.chdir(PWD0); import panggung as g
from panggung import W,H,FPS,XX,YY,ss,A,f32,Tm,Sm,Rm,putar,ke,Tempat,tumpuk,bayang
SERI=json.load(open(g.PS+'seri10.json')); KT=json.load(open(g.PS+'kotak10.json')); DUR=32.5
C1,C2,C3,C4,C5,C6,C7,C8,C9,C10=3.90,5.75,8.50,10.30,12.80,14.92,18.45,22.0,25.35,27.72   # potongan: masuk, alis, kartu, beku, dompet, jam, gorengan, pesan nasi, centong, Bu Tum (nyambung), bon
BEKU,GIGIT=3.0,2.2; ZA=(3.90,4.45,5.0); KARTU=(5.92,6.80,7.72); DK=((11.05,12.05),(13.25,14.30),(15.52,16.65)); BEKAS=17.28; ANGKAT,OMONG,NASI=18.95,(19.86,21.50),20.78; TOK=24.12; BON,HARGA,CURI=28.15,29.75,30.45   # waktu gerak, sama dengan bunyi10.py
T={}
def tempat(n):
    if n not in T: T[n]=Tempat(SINI+f'/lapisan/{n}.npz')
    return T[n]
def hangat(I,k=.12): l=I.mean(2,keepdims=True); return I*(1-k)*A(1.04,.99,.92)+l*A(1.22,.90,.58)*k
def kedip(t,*w): return any(abs(t-q)<.07 for q in w)
def halus(x): x=float(np.clip(x,0,1)); return x*x*(3-2*x)
def S01(a,b,t): return float(ss(a,b,t))
def pegas(t,t0,a=1.,w=20,r=6): return a*math.exp(-(t-t0)*r)*math.sin((t-t0)*w) if t>t0 else 0.
def muncul(t,t0,w=17,r=7): return 0. if t<=t0 else max(0.,1-math.exp(-(t-t0)*r)*math.cos((t-t0)*w))   # membesar lalu memantul
# ---------------- potongan gambar, dipangkas ke isinya
@functools.lru_cache(maxsize=220)
def potong(n,sk,c):
    arah,rim,tint,kuat=c; z=KT[n]['z']; a=cv2.imread(g.PS+n+'.png',-1).astype(f32)/255; a=np.dstack([a[...,2::-1]*a[...,3:],a[...,3:]]); y,x=np.where(a[...,3]>.004); P=int(6*z)+2; a=cv2.copyMakeBorder(a[y.min():y.max()+1,x.min():x.max()+1],P,P,P,P,cv2.BORDER_CONSTANT); ox,oy=(x.min()-P)/z,(y.min()-P)/z; k=min(1.,sk/z)
    if k<1: w,h=max(2,round(a.shape[1]*k)),max(2,round(a.shape[0]*k)); kx,ky=w/a.shape[1],h/a.shape[0]; a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA)
    else: kx=ky=1.
    k*=z; al=a[...,3]; o=max(1.1,11*k)
    if kuat>0: sh=cv2.GaussianBlur(cv2.warpAffine(al,A([1,0,o*arah],[0,1,o*.75]),(al.shape[1],al.shape[0])),(0,0),max(.6,o*.4)); rm=np.clip(al*(1-sh),0,1)[...,None]
    else: rm=0
    gy=np.linspace(1.03,.93,a.shape[0])[:,None,None]; gx=np.linspace(0,1,a.shape[1])[None,:,None]; gx=gx if arah>0 else 1-gx; tt=A(*tint)*(1-gx)+A(*tint)*A(.92,.90,.94)*gx
    return np.dstack([np.clip(a[...,:3]*(tt*gy if kuat else A(*tint)*.965)+rm*A(*rim)*kuat,0,al[...,None]),al]).astype(f32),kx*z,ky*z,ox,oy
CAH=(1,(1.,.72,.36),(1.,.95,.89),.55)
def tempel(I,n,M,sk,c=CAH,kuat=None,al=1.):   # M: satuan gambar -> layar. sk: piksel per satuan
    c=c if kuat is None else c[:3]+(kuat,); a,kx,ky,ox,oy=potong(n,max(.05,math.ceil(sk*1.05*12)/12),c); kt=KT[n]['kotak']; m=M@Tm(kt[0]+ox,kt[1]+oy)@Sm(1/kx,1/ky); h,w=a.shape[:2]
    p=np.array([ke(m,x,y) for x,y in((0,0),(w,0),(0,h),(w,h))]); x0,y0=np.floor(p.min(0)).astype(int)-1; x1,y1=np.ceil(p.max(0)).astype(int)+2; x0,y0,x1,y1=max(x0,0),max(y0,0),min(x1,W),min(y1,H)
    if x1<=x0 or y1<=y0: return I
    L=cv2.warpAffine(a,(Tm(-x0,-y0)@m)[:2].astype(f32),(x1-x0,y1-y0),flags=cv2.INTER_LINEAR)*al; q=np.s_[y0:y1,x0:x1]; I[q]=I[q]*(1-L[...,3:])+L[...,:3]; return I
def garis(I,p,warna,tebal,al=1.):
    p=np.asarray(p,f32); x0,y0=np.floor(p.min(0)-tebal-3).astype(int); x1,y1=np.ceil(p.max(0)+tebal+3).astype(int); x0,y0,x1,y1=max(x0,0),max(y0,0),min(x1,W),min(y1,H)
    if x1<=x0 or y1<=y0 or al<=0: return I
    m=np.zeros((y1-y0,x1-x0),np.uint8); cv2.polylines(m,[np.round((p-[x0,y0])*16).astype(np.int32)],False,255,max(1,int(round(tebal))),cv2.LINE_AA,4); a=(m.astype(f32)/255*al)[...,None]; q=np.s_[y0:y1,x0:x1]; I[q]=I[q]*(1-a)+A(*warna)*a; return I
def bidik(S,w,sx,sy,zm,geser=(0,0,0),goyang=(0,0)):   # titik dunia w jatuh di (sx,sy)
    S.kamera(0,0,1.,geser); x,y,_=S.titik(*w); S.kamera(x-W/2-(sx+goyang[0]-W/2)/zm,y-H/2-(sy+goyang[1]-H/2)/zm,zm,geser); return S
def guncang(t,t0,a,r=9): q=t-t0; return (a*math.exp(-q*r)*math.sin(q*58),a*math.exp(-q*r)*math.cos(q*47)) if q>=0 else (0.,0.)
def uap(I,S,x,y,z,t,ku=.30,sd=0,l=1.):   # uap dari panci
    X,Y,p=S.titik(x,y,z)
    for j in range(4): w_=((t*.38+j/4+sd*.13)%1); yy=np.linspace(0,1,16); garis(I,np.c_[X+(np.sin(yy*5+t*2+j*2+sd)*.035+(j-1.5)*.06)*p*l,Y-(w_*.42+yy*.17)*p*l],(1.,.95,.88),max(2,.036*p*l),ku*math.sin(math.pi*w_)*.62)
    return I
# ---------------- tokoh. m = meter per satuan gambar, dari SEMUA-TOKOH.png
D=1.70/1126; MS,MSP,MSY,MMM,MBT,MB=.869*D,1.*D,.95*D,.98*D,1.02*D,1.*D
class Tk:
    def __init__(s,I,S,x,y,m,kaki,z=0.,lebar=1.,tinggi=1.,miring=0.,byg=.34):
        X,Y,p=S.titik(x,y,0); s.p=p; s.sk=p*m; s.I=I
        if byg: bayang(I,X,Y,byg*p,.42,1)
        s.M=Tm(X,Y-z*p)@Rm(math.radians(miring))@Sm(s.sk*lebar,s.sk*tinggi)@Tm(-600,-kaki)
    def __call__(s,n,M=None,kuat=None,al=1.): s.I=tempel(s.I,n,s.M if M is None else M,s.sk,kuat=kuat,al=al); return s
    def lengan(s,nama,u,sudut=0.,kanan=None):
        n=len(SERI[nama]); i=int(round(np.clip(u,0,1)*(n-1))); kn=nama[-1]!='l' and 'pundak' not in nama if kanan is None else kanan; N=s.M@putar(sudut,735 if kn else 465,820); s(f'{nama}{i}',N,0); return ke(N,*SERI[nama][i])
def barang(I,n,x,y,p,r=0,b=1.): return tempel(I,'b10_'+n,Tm(x,y)@Rm(math.radians(r))@Sm(p*MB*b),p*MB*b,kuat=0)
TPK=(('dompet',.082,-6),('jam',.208,4),('gorengan',.314,-8))
def semeru(I,S,x,y,t,kep='datar',al=0.,ar=0.,jalan=None,isi=0,gepeng=0.,ptr=0.,ayun=None,lompat=(0,0,0),kr=0.,**k):
    b=Tk(I,S,x,y,MS,1418,**k); a_=.6*math.sin(t*2.1) if ayun is None else ayun; b('s10_pintu',b.M@putar(ptr+.35*a_,600,760)@Tm(0,-6*abs(a_)))
    b('s10_kaki' if jalan is None else f's10_jalan{int(jalan*12)%12}'); br=1+.006*math.sin(t*2.4); N=b.M@Tm(600,1060)@Sm(1,br)@Tm(-600,-1060); b(f's10_badan{int(round(np.clip(a_+2,0,4)))}',N)
    M0=b.M; b.M=N; K=N@putar(kr+.9*math.sin(t*1.7),600,750)@Tm(600,752)@Sm(1+.16*gepeng,1-.26*gepeng)@Tm(-600,-752)
    if ar<.45: b.lengan('s10_ar',ar,-1.5*a_)
    i=int(round(np.clip(al,0,1)*5)); h=ke(N,*SERI['s10_al'][i])
    for j in range(isi): n,z,r=TPK[j]; lj=lompat[j]; b.I=barang(b.I,n,h[0]+(.012*math.sin(t*2.3+j)*j-.01)*b.p,h[1]-(z+lj)*b.p,b.p,r+2.2*math.sin(t*2.6+j*1.3)*(j>0)+lj*60)
    b.lengan('s10_al',al,1.5*a_); b('s10_k_'+kep,K)
    if ar>=.45: b.lengan('s10_ar',ar,2.*math.sin(t*3.))
    b.M=M0; b.h=h; b.K=K; return b.I,b
PL=dict(sp=(MSP,1426),sy=(MSY,1426),mm=(MMM,1426))
def pelanggan(I,S,q,x,y,t,kep,ar=0.,al=0.,gmt=0.,bw=None,kr=0.,kb=(0,0),bwa=None,ar_n='ar',**k):   # q: sp, sy, mm. gmt: gemetar 0..1. bw: barang di tangan kanan, bwa: di tangan kiri (nama,dx,dy,putar)
    m,kk=PL[q]; sd=dict(sp=0,sy=2.1,mm=4.2)[q]; gx=gmt*.006*math.sin(t*41+sd); b=Tk(I,S,x+gx,y,m,kk,**k); b(q+'10_badan'); br=.8*math.sin(t*2.2+sd)
    def bar(h,w): n,dx,dy,r=w; b.I=barang(b.I,n,h[0]+dx*b.sk,h[1]+dy*b.sk,b.p,r+gmt*3*math.sin(t*37+sd))
    s_=br+gmt*2.2*math.sin(t*39+sd); K=b.M@Tm(kb[0]+gmt*3*math.sin(t*45+sd),kb[1])@putar(kr+br,600,760); depan=ar_n=='ar' and q!='mm' or ar>.3 or ar_n!='ar'
    def kanan():
        n=q+'10_'+ar_n; i=int(round(np.clip(ar,0,1)*(len(SERI[n])-1))); h=ke(b.M@putar(s_,735,820),*SERI[n][i])
        if bw: bar(h,bw)
        b.lengan(n,ar,s_); return h
    def kiri():
        n=q+'10_al'; i=int(round(np.clip(al,0,1)*3)); h=ke(b.M@putar(-s_,465,820),*SERI[n][i])
        if bwa: bar(h,bwa)
        b.lengan(n,al,-s_); return h
    if al<.6: kiri()
    if depan: b(q+'10_k_'+kep,K); b.h=kanan()
    else: b.h=kanan() if ar>.3 else None; b(q+'10_k_'+kep,K); b.h=b.h or kanan()
    if al>=.6: kiri()
    b.K=K; return b.I,b
def keringat(I,b,t,t0,sisi=-1,n=2):   # tetes keringat jatuh dari pelipis
    for j in range(n):
        q=((t-t0)*1.05+j/n)%1
        if t>t0+j*.25: x,y=ke(b.K,600+sisi*(262+30*q),520+150*q*q+30*j); I=tempel(I,'b10_keringat',Tm(x,y)@Sm(b.sk*(.55+.35*q)),b.sk,kuat=0,al=min(1,q*8)*(1-S01(.75,1,q)))
    return I
def intip(I,S,t,x0,siapa):   # kepala mengintip dari balik meja masak, digambar sebelum lapisan mejanya
    for j,(q,dx) in enumerate(siapa):
        m,kk=PL[q]; x=x0+dx; nk=.5+.5*math.sin(t*1.5+j*2.1); b=Tk(I,S,x+.004*math.sin(t*40+x),6.12,m,kk,z=-.17+.06*nk,byg=0); I=b(q+'10_k_'+('bekuk' if (t*.42+j*.37)%1<.055 else 'beku'),b.M@putar(2*math.sin(t*1.9+x),600,760)).I
    return I
# ---------------- 1. Semeru masuk, tiga pelanggan membeku
def langkah(t,x0,v=.67): return x0-v*t,(t%1.),.045*abs(math.sin(2*math.pi*t))
def hentak(t,a=7.):   # tiap telapak kaki mendarat (tiap setengah detik) truknya bergoyang
    q=t%.5; return (a*.35*math.exp(-q*13)*math.sin(q*70),a*math.exp(-q*11)*math.cos(q*52)) if t<BEKU+.1 else (0.,0.)
def masuk(t):
    S=tempat('lebar'); e=halus((t-.95)/1.45); m=S01(BEKU,BEKU+.16,t); zm=1.46+.05*t/1.5+.16*m+.03*max(0,t-BEKU); gy=hentak(t,8-3*e); bidik(S,(2.45-4.42*e,4.6,1.02),960,560,zm,(-.10+.20*halus(t/3.9),0,0),gy); I=None
    I=tumpuk(I,S.lapis(0,t,0)); I=tumpuk(I,S.lapis(1,t,0)); uap(I,S,-2.2,5.7,1.24,t); bk=t>=BEKU; lj=.05*math.sin(math.pi*np.clip((t-BEKU)/.20,0,1)); gmt=S01(BEKU+.2,BEKU+.4,t)
    if e>.15:
        ob=0 if bk else 1; tw=abs(math.sin(t*7))*.012*ob; yg=0 if bk else 3*math.sin(t*5)
        I,b=pelanggan(I,S,'mm',-3.05,4.6,t,'beku' if bk else 'gigit' if t>GIGIT-.12 else 'santai',ar=0.,al=0,gmt=gmt,bw=(('gorengan_utuh' if t<GIGIT else 'gorengan'),6,-46,-8),kr=0 if bk else 2+2*math.sin(t*6),z=tw+lj)
        if GIGIT<t<GIGIT+.5:
            for i in range(6): q=t-GIGIT; X,Y=b.h[0]+(math.cos(i*1.9)*.16*q*2)*b.p,b.h[1]+(-.05-.10*math.sin(i*2.3)*q*3+1.7*q*q)*b.p-46*b.sk; garis(I,[(X,Y),(X+3,Y+3)],(.78,.50,.16),.016*b.p,1-S01(.3,.5,q))
        I,_=pelanggan(I,S,'sy',-2.22,4.62,t,'beku' if bk else 'tawa' if t<2.4 else 'santai',ar=.0,al=.0 if bk else .3+.35*math.sin(t*6),gmt=gmt,kr=yg,z=tw*.6+lj)
        mn=S01(1.9,2.3,t)*(1-S01(2.75,2.95,t)) if not bk else .15; I,_=pelanggan(I,S,'sp',-1.28,4.55,t,'beku' if bk else 'kedips' if mn>.8 else 'santai',ar=0,al=.55+.45*mn,gmt=gmt,bwa=('gelas',4,-54,10*mn),kr=-3*mn,z=lj)
    if t<2.2:
        x,j,lo=langkah(t,3.62); I,_=semeru(I,S,x,4.72,t,'kiri_kedip' if kedip(t,.8) else 'kiri',jalan=j,z=lo,ptr=3.2*math.sin(2*math.pi*t*2+.6),ayun=1.4*math.sin(2*math.pi*t),miring=-1.2)
    I=tumpuk(I,S.lapis(2,t,0)); sh=S01(BEKU-.25,C1,t)   # bayangan besar Semeru jatuh ke tiga pelanggan
    if sh>0: x=XX[::8,::8]/W; I*=(1-.46*cv2.resize(ss(1.35-1.25*sh,1.75-1.25*sh,x+.12*np.sin(YY[::8,::8]/H*2.2)).astype(f32),(W,H)))[...,None]*A(1.,1.,1.)
    f.debu(I,t,.5); return hangat(I)
# ---------------- 2. Alisnya
def lat_alis(t,ku):
    x,y=(XX[::4,::4]-W/2)/W,(YY[::4,::4]-H*.47)/W; r=np.hypot(x,y); an=np.arctan2(y,x); s=np.maximum(0,np.sin(an*23+3*np.sin(an*5)+t*1.3))**6*ss(.20,.46,r); I=np.clip(1-r*1.35,0,1)[...,None]*A(.42,.25,.55)+A(.07,.045,.14); I=I*(1-.60*s[...,None])*ku; return cv2.resize(I.astype(f32),(W,H),interpolation=cv2.INTER_LINEAR)
def alis(t):
    i=sum(t>=q for q in ZA)-1; u=t-ZA[max(i,0)]; z=(1.55,2.05,2.95)[i]*(1-.20*math.exp(-u*24))*(1+.022*u); gx,gy=guncang(t,ZA[max(i,0)],14,10); cy=(610,600,592)[i]; I=lat_alis(t,1.); M=Tm(960+gx,(560,548,520)[i]+gy)@Rm(math.radians((-2,2.2,0)[i]))@Sm(z)@Tm(-600,-cy)
    c=(1,(1.,.60,.30),(.97,.90,.93),.35); I=tempel(I,'s10_dekat_kedip' if kedip(t,5.40,5.56) else 's10_dekat',M,z,c); b=1+.16*math.exp(-u*7)*math.cos(u*24); I=tempel(I,'s10_dekat_alis',M@Tm(598.5,586)@Sm(b,b*1.02)@Tm(-598.5,-586-7*(b-1)*10),z,c,0)
    y=YY[::8,::8]/H; x=XX[::8,::8]/W; I*=(cv2.resize((1-.62*ss(.36,.02,y+.10*(x-.5)**2))*(1-.40*ss(.74,1.05,y)),(W,H)))[...,None]   # bayangan pinggiran topi, sorot di alis dan mata
    return I
# ---------------- 3. Dari lahir memang begitu
@functools.lru_cache(maxsize=1)
def papan():
    n=f.fbm(H//2,W//2,300,300,5,7); m=f.fbm(H//2,W//2,9,9,3,8); a=(.90+.10*n+.05*(m-.5))[...,None]*A(.97,.88,.70); a=cv2.resize(a.astype(f32),(W,H)); r=np.random.default_rng(4)
    for _ in range(26): x,y=r.uniform(0,W),r.uniform(0,H); an=r.uniform(-.5,.5); L=r.uniform(40,130); p=[(x+q*L*math.cos(an)+3*math.sin(q*9),y+q*L*math.sin(an)+5*math.sin(q*7+x)) for q in np.linspace(0,1,12)]; a=garis(a,p,(.42,.36,.32),4,.16)
    return a
def kartu(t):
    I=papan().copy(); u=t-C2; z=1.0+.03*u; L=(('k10_besar',1500,KARTU[0],3.2,SEK),('k10_kecil',960,KARTU[1],-2.4,KCL),('k10_bayi',420,KARTU[2],-4.0,BYI))
    for n,x,t0,r,ya in L:
        if t<t0-.16: continue
        q=t-t0; jt=S01(t0-.16,t0,t); b=1+pegas(t,t0,.055,26,8); y=560-760*(1-jt)**1.5; rr=r+(1-jt)*14+pegas(t,t0,3.5,17,5)+.8*math.sin(t*1.9+x); X,Y=(x-960)*z+960,(y-540)*z+540
        sh=np.zeros((H//8,W//8),f32); cv2.fillPoly(sh,[np.round(np.array([ke(Tm(X+14,Y+24)@Rm(math.radians(rr))@Sm(.92*z),*p) for p in((-285,-355),(285,-355),(285,405),(-285,405))])/8).astype(np.int32)],1.); I*=(1-.38*jt*cv2.resize(cv2.GaussianBlur(sh,(0,0),2.2),(W,H)))[...,None]
        M=Tm(X,Y)@Rm(math.radians(rr))@Sm(.92*z*b); I=tempel(I,n,M,.92*z,kuat=0); p=1+.34*math.exp(-max(0,q-.10)*6)*math.cos(max(0,q-.10)*20)*(q>.10)+.035*math.sin(t*7+x); 
        if q>.06: I=tempel(I,n+'_alis',M@Tm(*ya)@Sm(p)@Tm(-ya[0],-ya[1]),.92*z,kuat=0)
        if .10<q<.60:   # garis penanda di samping alis
            for sg in(-1,1):
                for k in(-1,0,1): a0=ke(M,sg*(150+34*S01(.1,.3,q)),ya[1]-10+k*26); a1=ke(M,sg*(150+70*S01(.1,.3,q)+20),ya[1]-10+k*46); garis(I,[a0,a1],(.10,.09,.09),8,1-S01(.40,.60,q))
    return I
BYI,KCL,SEK=(0,-76),(0,-39),(-1,-37)
# ---------------- 4. Tapi mereka nggak tahu
def bayang_semeru(I,ku): x=XX[::8,::8]/W; I*=(1-ku*cv2.resize(ss(.25,1.15,x).astype(f32),(W,H)))[...,None]; return I
TOLEH=9.42
def beku(t):
    S=tempat('meja'); u=t-C3; e=halus(u/2.2); bidik(S,(-2.20+.05*e,4.6,1.10),960,560,1.16+.10*e,(-.04+.08*e,.12*e,0)); I=tumpuk(tumpuk(None,S.lapis(0,t,0)),S.lapis(1,t,0)); uap(I,S,-2.2,5.7,1.24,t)
    th=TOLEH<t<TOLEH+.42; gl=lambda a:-14*math.sin(math.pi*np.clip((t-a)/.30,0,1)); g_=.75+.25*math.sin(t*3)
    I,b=pelanggan(I,S,'mm',-3.05,4.6,t,'bekuk' if kedip(t,9.05) else 'telan' if abs(t-9.30)<.22 else 'beku',gmt=g_,bw=('gorengan',6,-46,-8),kb=(0,-gl(9.15))); I=keringat(I,b,t,C3-.6)
    I,b=pelanggan(I,S,'sy',-2.22,4.62,t,'bekuk' if kedip(t,9.15,10.1) else 'toleh' if TOLEH+.10<t<TOLEH+.42 else 'beku',ar=0,al=.0,gmt=g_,kr=-4*(TOLEH+.10<t<TOLEH+.42)); I=keringat(I,b,t,C3-.4)
    am=S01(9.95,10.25,t); I,b=pelanggan(I,S,'sp',-1.28,4.55,t,'bekuk' if kedip(t,8.9) else 'toleh' if th else 'beku',ar=.15*am,al=.62,gmt=g_,bwa=('gelas',4,-54,0),kr=-5*th,kb=(0,8*am)); I=keringat(I,b,t,C3-.8)
    I=tumpuk(I,S.lapis(2,t,0)); bayang_semeru(I,.40); f.debu(I,t,.4); return hangat(I)
# ---------------- 5. Dompet, jam, gorengan
def serah(t,i):
    S=tempat('meja'); q,x,xs,n=(('sp',-1.36,-.02,'dompet'),('sy',-2.26,-.94,'jam'),('mm',-2.26,-.97,'gorengan'))[i]; t0,tj=DK[i]; a,b_=((C4,C5),(C5,C6),(C6,C7))[i]; u=(t-a)/(b_-a); e=halus(u)
    zb=S01(17.0,17.4,t) if i==2 else 0; cx=(x+xs)/2+(-.03+.06*e)*(1-zb)+.10*zb; bidik(S,(cx,4.5,1.13-.10*zb),960,548,1.50+.05*e+.52*zb,(-.05+.10*e,.05*e,0)); I=tumpuk(None,S.lapis(0,t,0))
    if i>0: I=intip(I,S,t,-1.42 if i==2 else -1.55,(('sp',0.),) if i==1 else (('sy',-.05),('sp',.62)))
    I=tumpuk(I,S.lapis(1,t,0)); uap(I,S,-2.2,5.7,1.24,t)
    if i==1: I,b=pelanggan(I,S,'mm',-3.12,4.66,t,'bekuk' if kedip(t,13.6,14.7) else 'beku',gmt=1,bw=('gorengan',6,-46,-8)); I=keringat(I,b,t,C5-1)
    ul=S01(t0,t0+.42,t); mb=S01(tj+.28,tj+.62,t); jt=float(np.clip((t-tj)/.17,0,1)); ada=t<tj; al=S01(t0+.22,t0+.58,t) if i==0 else 1.
    # barang di pelanggan
    off=dict(dompet=(20,-50,8),jam=(6,-66,0),gorengan=(10,-56,-8))[n]; kp='bekuk' if kedip(t,tj+.42) else 'gigi' if i==2 and t>tj-.1 else 'telan' if tj<t<tj+.25 else 'beku'
    xp=x-.34*mb*(i<2)-.05*mb; lk=.05*math.sin(math.pi*np.clip((t-tj-.28)/.18,0,1)); tk=(2.5*math.sin(t*16) if i==2 and t>BEKAS else 0)
    I,b=pelanggan(I,S,q,xp,4.6 if i else 4.52,t,kp,ar=ul*(1-.75*mb),al=(1. if i==0 else .0),gmt=1-.3*mb,bw=(n,*off) if ada else None,kr=-4*ul*(1-mb)-5*mb+tk,miring=-3.5*ul+1.5*mb,z=lk); I=keringat(I,b,t,a-1,-1)
    if ada: asal=(b.h[0]+off[0]*b.sk,b.h[1]+off[1]*b.sk); serah.a=asal
    kd=kedip(t,tj+.55,tj+.70 if i else 0) or (i==0 and kedip(t,10.9)); lh=i==2 and t>tj+.1
    kep='bawah' if (lh and t<BEKAS+.80) or (tj+.02<t<tj+.42) else 'kiri_kedip' if kd else 'kiri'; tg_=pegas(t,tj+.17,1,24,9); lp=tuple(.0+(abs(pegas(t,tj+.17,.05+.02*j,19,9)) if j<i else 0) for j in range(3))
    I2,s_=semeru(I,S,xs,4.45,t,kep,al=al,isi=i+(jt>=1),lompat=lp,kr=(3*(kep=='bawah'))); I=I2
    if jt<1 and t>=tj:
        _,z,r=TPK[i]; hx,hy=s_.h[0]-.01*s_.p,s_.h[1]-z*s_.p; bb=b.h[0]+off[0]*b.sk,b.h[1]+off[1]*b.sk; X=bb[0]+(hx-bb[0])*jt; Y=bb[1]+(hy-bb[1])*jt**1.6-.10*s_.p*math.sin(math.pi*jt); I=barang(I,n,X,Y,s_.p,r+40*(1-jt))
    if i==2 and BEKAS<t<BEKAS+1.2:   # tanda di bekas gigitan
        hx,hy=s_.h[0]+.035*s_.p,s_.h[1]-(TPK[2][1]+.045)*s_.p; w=t-BEKAS
        for k in range(5): an=-1.95+k*.42; r0,r1=(.062+.022*S01(0,.2,w))*s_.p,(.062+.080*S01(0,.2,w))*s_.p; pl=.5+.5*math.sin(t*14+k*.0); garis(I,[(hx+math.cos(an)*r0,hy+math.sin(an)*r0),(hx+math.cos(an)*r1,hy+math.sin(an)*r1)],(.10,.09,.09),.026*s_.p,(1-S01(1.0,1.2,w))*(.55+.45*pl)); garis(I,[(hx+math.cos(an)*(r0+2),hy+math.sin(an)*(r0+2)),(hx+math.cos(an)*(r1-2),hy+math.sin(an)*(r1-2))],(1.,.86,.36),.012*s_.p,(1-S01(1.0,1.2,w))*(.55+.45*pl))
    I=tumpuk(I,S.lapis(2,t,0)); f.debu(I,t,.5); return hangat(I)
# ---------------- 6. Saya cuma mau pesan nasi
INTIP=(('sp',0.),('sy',.46),('mm',.94))
def pesan(t):
    S=tempat('depan'); u=t-C7; e=halus(u/3.6); bidik(S,(1.02,3.7,1.10+.02*e),960,556,1.16+.07*e,(-.05+.10*e,.06*e,0)); I=tumpuk(None,S.lapis(0,t,0)); I=intip(I,S,t,-.62,INTIP); I=tumpuk(tumpuk(I,S.lapis(1,t,0)),S.lapis(2,t,0)); uap(I,S,-2.2,5.7,1.24,t)
    ar=S01(ANGKAT,ANGKAT+.32,t); om=OMONG[0]<t<OMONG[1]; q=int(t*9)%4; kep=('omong_o' if q==1 else 'omong' if q!=3 else 'omong_d') if om else 'kedip' if kedip(t,18.80,21.72) else 'omong_d' if ar>.5 else 'datar'
    I,b=semeru(I,S,.78,3.7,t,kep,al=1.,ar=ar,isi=3,kr=(1.6*math.sin(t*9) if om else 0)); s=muncul(t,NASI)
    if s>0: X,Y,p=S.titik(1.70,3.7,1.50+.012*math.sin(t*2.6)); I=tempel(I,'b10_balon',Tm(X,Y)@Rm(math.radians(1.6*math.sin(t*2.1)))@Sm(p*.00130*s),p*.00130*max(s,.2),kuat=0); uap(I,S,1.66,3.7,1.60,t,.55,1,.40)
    f.debu(I,t,.6); return hangat(I)
# ---------------- 7 dan 8. Centong mendarat, lalu kamera menyusuri lengannya ke Bu Tum
XB,XS=-.31,.86
def centong(t):
    S=tempat('depan'); pn=halus((t-C9-.02)/1.05); u=t-C8; gx,gy=guncang(t,TOK,24,7); z0=1.36+.05*halus(u/3.2)+.06*S01(TOK,TOK+.12,t); zm=z0*(1-pn)+(1.20+.05*halus((t-C9)/2.3))*pn; bidik(S,(1.28-1.55*pn,3.7,1.21-.07*pn),960,540,zm,(.05-.10*halus((t-C8)/5.5),.05*pn,0),(gx,gy)); I=tumpuk(None,S.lapis(0,t,0)); I=intip(I,S,t,-.95,INTIP); I=tumpuk(tumpuk(I,S.lapis(1,t,0)),S.lapis(2,t,0)); uap(I,S,-2.2,5.7,1.24,t)
    q=t-TOK; an=S01(22.55,23.15,t); tr=S01(TOK-.42,TOK-.16,t); py=1. if q>=0 else max(.40*an*(1-.85*tr),S01(TOK-.10,TOK,t)**2); br=t-C9
    B=Tk(I,S,XB,3.78,MBT,1426,z=.0,byg=.40); B('bt10_badan'); B.lengan('bt10_al',0) if 'bt10_al' in SERI else B('bt10_al',None,0)
    kb='galak_kedip' if kedip(t,26.35,27.25) else 'tagih' if t>26.8 else 'galak'; B('bt10_k_'+kb,B.M@putar(4+1.2*math.sin(t*2)-3*S01(26.75,26.95,t),600,760)); I=B.I
    gp=(math.exp(-q*3.2)*(.55+.45*math.cos(q*21))+.10) if q>=0 else 0; gp=max(0,gp-.10*S01(1.0,1.5,q)) if q>=0 else 0; lp=tuple(max(0.,(.16+.07*j)*4*w*(1-w)) if q>0 and (w:=q/(.34+.10*j))<1 else abs(pegas(q,.34+.10*j,.03,22,9)) for j in range(3))
    kep='kena' if 0<=q<.80 else 'kiri_kedip' if kedip(t,TOK+1.02,TOK+1.2) else 'kiri' if q>.80 else 'atas' if t>23.55 else 'datar' if not kedip(t,22.6) else 'kedip'
    I,b=semeru(I,S,XS,3.7,t,kep,al=1.,ar=0.,isi=3,gepeng=gp,ptr=pegas(t,TOK,7,15,3),lompat=lp,kr=pegas(t,TOK,5,17,4),tinggi=1-.05*gp)
    # lengan dan centong, di depan topi
    ku=S01(TOK-.10,TOK,t)**2 if q<0 else 1.; h_i=int(round(np.clip(py,0,1)*5)); sd=(1-an)*(-62)+(-3-3*math.sin(t*5)-9*tr)*(1-ku)*an+pegas(t,TOK+.02,4,18,7); N=B.M@putar(sd,779,820); hx,hy=ke(N,*SERI['bt10_ar'][h_i]); rc=(14+7*math.sin(t*6)-50*tr)*(1-ku)+58*ku+sd*.5+pegas(t,TOK+.02,6,19,7); B.I=I; Mc=Tm(hx,hy)@Rm(math.radians(rc))@Sm(B.sk*1.12); I=tempel(I,'b10_centong',Mc,B.sk*1.12,kuat=0); B.I=I; B(f'bt10_ar{h_i}',N,0); I=B.I
    if q>=0:
        cx,cy=ke(Mc,0,-190)
        if q<.95: s=muncul(t,TOK,24,11)*(1-S01(.75,.95,q)); I=tempel(I,'k10_tok',Tm(cx+1.0*b.p,cy+.02*b.p-.10*b.p*S01(0,.9,q))@Rm(math.radians(7+pegas(t,TOK,8,30,6)))@Sm(b.p*.00126*max(s,.01))@Tm(-450,-280),b.p*.00126*max(s,.2),kuat=0)
        if .25<q<2.0:   # bintang berputar di atas topi
            x0,y0=ke(b.K,600,120)
            for k in range(4): a=q*5.2+k*math.pi/2; s=S01(.25,.45,q)*(1-S01(1.6,2.0,q)); I=tempel(I,'b10_bintang',Tm(x0+.34*b.p*math.cos(a),y0-.02*b.p+.085*b.p*math.sin(a))@Rm(a*.6)@Sm(b.sk*(.62+.16*math.sin(a))*max(s,.02)),b.sk*.7,kuat=0) if s>.14 else I
    f.debu(I,t,.6); return hangat(I)
# ---------------- 9. Pintu itu tiga puluh lima ribu
def bon(t):
    S=tempat('depan'); u=t-C10; e=halus(u/3.4); hg=S01(HARGA-.06,HARGA+.14,t); bidik(S,(.30+.05*e,3.7,1.10),960,556,1.17+.05*e,(-.05+.10*e,.05*e,0),guncang(t,HARGA+.08,7,9)); I=tumpuk(None,S.lapis(0,t,0)); I=intip(I,S,t,-1.02,INTIP[:2]); I=tumpuk(tumpuk(I,S.lapis(1,t,0)),S.lapis(2,t,0)); uap(I,S,-2.2,5.7,1.24,t)
    xb,xs=-.50,1.02; ub=S01(BON,BON+.30,t); om=27.9<t<28.6 or 28.95<t<30.9; q=int(t*8)%3
    B=Tk(I,S,xb,3.78,MBT,1426,byg=.40,z=.02*abs(math.sin(t*8))*om); B('bt10_badan'); ct=-16+3*math.sin(t*3)+10*pegas(t,27.95,1,16,5); h=ke(B.M,*SERI['bt10_pundak'][1]); B.I=barang(B.I,'centong',h[0],h[1],B.p*1.02,ct); B('bt10_pundak1',None,0); B('bt10_k_'+(('tagih_o' if q==1 else 'tagih') if om else 'tagih_kedip' if kedip(t,28.75,31.4) else 'tagih'),B.M@putar(2+1.6*math.sin(t*(7 if om else 2)),600,760)); I=B.I
    am=S01(CURI+.30,CURI+.52,t); pg=CURI+.52; hl=t>pg; kep='bawah' if BON+.15<t<BON+.75 or HARGA+.2<t<HARGA+.7 else 'kiri_kedip' if kedip(t,30.35,31.5) else 'kiri'
    I,b=semeru(I,S,xs,3.7,t,kep,al=1.,isi=2 if hl else 3,ptr=pegas(t,BON+.25,3,16,4))
    if hl: pass
    i=int(round(ub*5)); N=B.M@putar(1.5*math.sin(t*3),735,820); h=ke(N,*SERI['bt10_bon'][i]); B.I=I
    if ub>.05: s=(.62*ub)*(1+1.05*hg*1+pegas(t,HARGA+.08,.10,22,7)); X,Y=h[0]+(.02+.03*hg)*B.p,h[1]-(.14+.19*hg)*B.p; B.I=tempel(B.I,'b10_bon',Tm(X,Y)@Rm(math.radians(3*math.sin(t*4)*(1-.6*hg)))@Sm(B.sk*s),B.sk*s,kuat=0)
    B(f'bt10_bon{i}',N,0); I=B.I
    if t>CURI:   # Mas Motor diam-diam mengambil gorengannya lagi
        nk=S01(CURI,CURI+.26,t)*(1-S01(pg+.35,pg+.85,t)); X,Y,p=S.titik(xs,3.7,0); m=Tk(I,S,xs-.965,3.56,MMM,1426,z=-1.10+.565*nk,byg=0); K=m.M@putar(4*math.sin(t*6)*(1-am)+3,600,760)
        m('mm10_badan'); m('mm10_k_'+('lega' if t>pg+.10 else 'lirik'),K); v=am*(1-.60*S01(pg+.05,pg+.35,t)); j=int(round(v*5)); hh=ke(m.M,*SERI['mm10_ambil'][j]); I=m.I
        if hl: I=barang(I,'gorengan',hh[0]+4*m.sk,hh[1]-58*m.sk,m.p,-8)
        m.I=I; m(f'mm10_ambil{j}',None,0); I=m.I
    f.debu(I,t,.6); return hangat(I)
def gambar(t):
    if t<C1: return masuk(t)
    if t<C2: return alis(t)
    if t<C3: return kartu(t)
    if t<C4: return beku(t)
    if t<C7: return serah(t,0 if t<C5 else 1 if t<C6 else 2)
    if t<C8: return pesan(t)
    if t<C10: return centong(t)
    return bon(t)
def bingkai(n):
    t=n/FPS; I=f.akhir(np.clip(gambar(t),0,1.6).astype(f32))
    if t<.5: I=I*ss(0,.5,t)
    if t>DUR-.66: I=I*(1-ss(DUR-.66,DUR-.05,t))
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
