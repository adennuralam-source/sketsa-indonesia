"""Adegan 7: Garis merah (32 detik).
Foto: KODE=... python3 adegan7.py foto 2 8 ... | Klip: python3 adegan7.py 0 240 v0.mp4 (jalankan cetak7.py dan siapkan7.py dulu)"""
import os,sys,math,json,subprocess,functools,ctypes; SINI=os.path.dirname(os.path.abspath(__file__)); KODE=os.path.abspath(os.environ.get('KODE',os.path.join(SINI,'../../kode'))); PWD0=os.getcwd()
sys.path.insert(0,KODE+'/adegan'); import numpy as np,cv2; from cepat import f,tambah,kali,campur; import panggung as g; g.FL=2355.   # f: film.py versi cepat. FL: jarak fokus tempat 'jalan' (54 derajat)
_s=open(KODE+'/adegan/film.py').read(); _s=_s[_s.index('def latar('):_s.index('YY,XX=np.mgrid')]; f.KILAU=[1.]   # latar() dengan sambungan riak yang rapi (dulu ada garis tegak di x sekitar 800) dan kilau matahari yang bisa diatur
_s=_s.replace("**.8+t*7)%1024;","**.8+t*7);").replace("+t*17)%1024","+t*17)").replace("cv2.remap(N1,u.astype(f32),v.astype(f32)","cv2.remap(N1,(u%1024).astype(f32),(v%1024).astype(f32)").replace("[1.,.74,.40],f32)*1.0","[1.,.74,.40],f32)*KILAU[0]").replace("[.42,.19,.09],f32)","DALAM[0],f32)").replace("np.array([1.,.86,.80],f32)","np.array(PANTUL[0],f32)").replace("tp*np.array([1,.72,.5],f32)","tp*np.array(TEPI[0],f32)"); assert 'DALAM' in _s and 'PANTUL' in _s and 'TEPI' in _s; f.DALAM,f.PANTUL,f.TEPI=[(.42,.19,.09)],[(1.,.86,.80)],[(1,.72,.5)]; exec(compile(_s,'latar7','exec'),f.__dict__)
from panggung import W,H,FPS,XX,YY,ss,A,f32,Tm,Sm,Rm,putar,ke,Tempat,tumpuk
from scipy.interpolate import PchipInterpolator
DUR=32.
T1,T2,T3=1.05,1.80,2.50                      # tahun-tahun lalu: siang, hujan, malam
C1,C2,C3,C4,C5,C6,C7,C8,C9=3.25,6.5,8.15,13.0,14.75,19.35,25.2,28.25,30.0   # potongan: kanvas dekat, muka, garis dekat, kaget, garis ke makam, menoleh, jalan, papan dekat, penutup
HENTI,NISAN=16.15,17.1                       # garis berhenti, nisan muncul di lukisan
BALIK=21.82                                  # membalik badan ke lereng
PS=KODE+'/tokoh/pose/'; INFO=json.load(open(PS+'adegan7.json')); MRH=A(.93,.07,.12)
def halus(x): x=float(np.clip(x,0,1)); return x*x*(3-2*x)
def ln(a,b,u): return a+(b-a)*u
def kunci(t,*k):   # nilai halus melewati titik (waktu, nilai...)
    k=np.array(k,float); return PchipInterpolator(k[:,0],k[:,1:])(np.clip(t,k[0,0],k[-1,0]))
def kedip(t,*w): return any(abs(t-q)<.075 for q in w)
def pantul(u,f_=11.,r=7.): return 0. if u<=0 else 1-math.exp(-r*u)*math.cos(f_*u)   # masuk cepat, lewat sedikit, lalu diam
# ---------------- tokoh: potongan pose7.py
SENJA=(1,(1.,.55,.18),(1.,.86,.80),(.80,.70,.86),.95); MERAH=(-1,(1.,.10,.12),(.97,.60,.61),(1.08,.70,.67),1.15); SIANG=(1,(1.,.95,.80),(1.02,1.,.97),(.90,.92,.98),.55); HUJAN=(1,(.62,.74,.90),(.66,.73,.86),(.55,.62,.78),.40); MALAM=(1,(.55,.72,1.),(.44,.54,.84),(.30,.37,.66),.85); KABUT=(1,(1.,.72,.52),(.96,.82,.80),(.84,.74,.80),.55)
def simpan(batas):   # seperti lru_cache, tapi dibatasi besarnya (MB), supaya 4 proses nggak kehabisan memori waktu kamera dekat
    def bungkus(fn):
        S={}; B=[0]
        def g_(*k):
            if k in S: v=S.pop(k); S[k]=v; return v
            v=fn(*k); b=sum(i.nbytes for i in (v if isinstance(v,tuple) else (v,)) if isinstance(i,np.ndarray))/1e6; S[k]=v; g_.n[k]=b; B[0]+=b
            while B[0]>batas and len(S)>1: q=next(iter(S)); S.pop(q); B[0]-=g_.n.pop(q)
            return v
        g_.n={}; return g_
    return bungkus
@simpan(300)
def potong(n,sk):   # gambar dipotong ke isinya dan diperkecil ke ukuran layar
    kt=INFO[n]['kotak']; a=cv2.imread(PS+n+'.png',-1); z=a.shape[1]/kt[2]; r=np.where(a[...,3].any(1))[0]; c=np.where(a[...,3].any(0))[0]; p=14; pk=90 if n[:4]=='s7_k' and n[4]=='_' else p; y0,y1,x0,x1=max(r[0]-pk,0),min(r[-1]+p,a.shape[0]),max(c[0]-pk,0),min(c[-1]+pk,a.shape[1]); a=a[y0:y1,x0:x1].astype(f32)/255; a=np.dstack([a[...,2::-1]*a[...,3:],a[...,3:]]); k=min(1.,sk/z)
    if k<1: a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
    return a,z*k,(kt[0]+x0/z,kt[1]+y0/z)
@simpan(480)
def terang(n,sk,arah,rim,kiri,kanan,kuat):   # warna cahaya dari kiri ke kanan badan, ditambah garis cahaya di pinggir
    a,k,o=potong(n,sk); al=a[...,3]; q=max(1.1,11*k); sh=cv2.GaussianBlur(cv2.warpAffine(al,A([1,0,q*arah],[0,1,q*.75]),(al.shape[1],al.shape[0])),(0,0),max(.6,q*.4)); rm=np.clip(al*(1-sh),0,1)[...,None]; X=np.linspace(o[0],o[0]+al.shape[1]/k,al.shape[1]); Y=np.linspace(o[1],o[1]+al.shape[0]/k,al.shape[0]); gx=np.clip((X-150)/900,0,1)[None,:,None]; gy=np.interp(Y,[90,1430],[1.04,.86])[:,None,None]; tt=A(*kiri)*(1-gx)+A(*kanan)*gx
    return np.dstack([np.clip(a[...,:3]*tt*gy+rm*A(*rim)*kuat,0,al[...,None]*1.15),al]).astype(f32)
@simpan(100)
def bobot_angin(n,sk):   # ujung pita topi dan ujung rambut
    a,k,o=potong(n,sk); h,w=a.shape[:2]; X=(np.arange(w,dtype=f32)/k+o[0])[None]; Y=(np.arange(h,dtype=f32)/k+o[1])[:,None]; p=np.clip((X-835)/220,0,1.2)*ss(180,215,Y)*(1-ss(380,420,Y)); r=np.clip((Y-590)/130,0,1.1)*np.clip((np.abs(X-600)-140)/70,0,1)*(1-ss(735,760,Y)); return p.astype(f32),r.astype(f32),np.broadcast_to(np.arange(w,dtype=f32),(h,w)),np.broadcast_to(np.arange(h,dtype=f32)[:,None],(h,w))
def pasang(I,n,M,cahaya,angin=None,al=1.,kabur=0.):
    sk=math.hypot(M[0,1],M[1,1]); q=max(.05,round(sk*1.04*16)/16); q=min(q,max(.25,round(sk*8/max(kabur,1))/16)) if kabur>5 else q; L=None; polos=n[:5] in('s7_l_','s7_ll','s7_lp','s7_lk')
    for b,c in cahaya:
        if polos: c=c[:4]+(0,)   # lengan tanpa garis cahaya, supaya sambungan bahu nggak kelihatan
        if b>.004: s=terang(n,q,*c); L=s*b if L is None else L+s*b
    a,k,o=potong(n,q)
    if angin:
        t,ku=angin; p,r,mx,my=bobot_angin(n,q); dx=(p*(13*math.sin(t*5.3)+6*np.sin(t*8.1-p*2.6)+9*(ku-1))+r*(6.*math.sin(t*4.2+1)+3.*math.sin(t*7.3)))*k*ku; dv=(p*(16*np.sin(t*6.1-p*2.2)-5*(ku-1)))*k*ku; L=cv2.remap(L,mx-dx,my-dv,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
    m=M@Tm(*o)@Sm(1/k); h,w=L.shape[:2]; e=int(3*kabur)+2; P=np.array([ke(m,x,y) for x,y in((0,0),(w,0),(0,h),(w,h))]); x0,y0=np.floor(P.min(0)).astype(int)-e; x1,y1=np.ceil(P.max(0)).astype(int)+e; x0,y0,x1,y1=max(x0,-e),max(y0,-e),min(x1,W+e),min(y1,H+e)
    if x1<=x0 or y1<=y0: return I
    L=cv2.warpAffine(L,(Tm(-x0,-y0)@m)[:2].astype(f32),(x1-x0,y1-y0),flags=cv2.INTER_LINEAR)*al
    if kabur>.4: L=cv2.GaussianBlur(L,(0,0),kabur)
    a0,b0,a1,b1=max(x0,0),max(y0,0),min(x1,W),min(y1,H)
    if a1<=a0 or b1<=b0: return I
    L=L[b0-y0:b1-y0,a0-x0:a1-x0]; s=np.s_[b0:b1,a0:a1]; I[s]=I[s]*(1-L[...,3:])+L[...,:3]; return I
KAKI=1418.; SMR=1.75/(KAKI-85)   # telapak kaki; meter per satuan gambar (tinggi Semeru 1,75 m, sama dengan adegan 1)
def napas(M,t): n=.5+.5*math.sin(t*2.1); return M@Tm(0,KAKI)@Sm(1-.003*n,1+.008*n)@Tm(0,-KAKI)
def semeru(I,M,t,gaya='depan',kepala='kanan',cahaya=((1,SENJA),),ang=0.,ku=1.,lk=0.,al=1.,laju=15.,kabur=0.):
    """gaya: 'lukis' (dua tangan memegang pensil), 'depan' (pensil di punggung; lk 0 santai sampai 1 kaget), 'belakang'"""
    B=napas(M,t); i=int(t*15*(.8+.2*ku))%24; P=lambda I,n,m=B,**k: pasang(I,n,m,cahaya,al=al,kabur=kabur,**k); K=B@putar(ang+.5*math.sin(t*1.3),600,770)
    if gaya=='lukis':
        j=int(t*laju)%24; I=P(I,'s7_kaki'); I=P(I,f's7_badan_{i}'); I=P(I,f's7_ll_{j}'); I=P(I,'s7_k_'+kepala,K,angin=(t,ku)); return P(I,f's7_lp_{j}')
    if gaya=='belakang':
        I=P(I,'s7_kaki'); I=P(I,f's7_blk_{i}'); I=P(I,'s7_blk_kepala',K); return P(I,'s7_blk_pensil',B@putar(.25*math.sin(t*1.3),600,820))
    I=P(I,'s7_punggung'); I=P(I,'s7_kaki_kaget' if lk>.5 else 's7_kaki'); I=P(I,f's7_badan{"kg" if lk>.5 else ""}_{i}'); I=P(I,f's7_lk_{int(np.clip(round(lk/1.18*14),0,14))}'); return P(I,'s7_k_'+kepala,K,angin=(t,ku))
# ---------------- kanvas: lukisan, garis merah, nisan. Satuan = satuan kanvas (760 x 760)
_kv=np.load(SINI+'/lapisan/kanvas.npz'); TX={}
for _n in('kosong','isi','sketsa'):
    TX[_n]=[_kv[_n]]
    for _ in range(3): _a=TX[_n][-1]; TX[_n].append(cv2.resize(_a,(_a.shape[1]//2,_a.shape[0]//2),interpolation=cv2.INTER_AREA))
JL=_kv['jalur']; PJ=float(np.hypot(*np.diff(JL[:,1:],axis=0).T).sum()); NSN=_kv['nisan'].astype(f32)/255; NSN=np.dstack([NSN[...,2::-1]*NSN[...,3:],NSN[...,3:]])
GX0,GY0,GX1,GY1=270,190,545,430; _g=_kv['garis'][GY0*4:GY1*4,GX0*4:GX1*4].astype(f32)/255; _u=_kv['urut'][GY0*4:GY1*4,GX0*4:GX1*4].astype(f32)/20000*PJ*4; _u[_u>PJ*4+90]=1e6
def _getar(s):   # tiga versi garis yang sedikit beda, dipakai bergantian supaya garisnya terasa hidup
    r=np.random.default_rng(s); h,w=_g.shape; d=[cv2.resize(r.normal(size=(h//44+3,w//44+3)).astype(f32),(w,h),interpolation=cv2.INTER_CUBIC)*2.6 for _ in(0,1)]; X,Y=np.meshgrid(np.arange(w,dtype=f32),np.arange(h,dtype=f32)); return cv2.remap(_g,X+d[0],Y+d[1],cv2.INTER_LINEAR),cv2.remap(_u,X+d[0],Y+d[1],cv2.INTER_NEAREST)
GRS=[_getar(s) for s in(1,2,3)]
def ujung(p): return float(np.interp(p,JL[:,0],JL[:,1])),float(np.interp(p,JL[:,0],JL[:,2]))
def pecahan(x,y): return float(JL[np.argmin(np.hypot(JL[:,1]-x,JL[:,2]-y)),0])
PT=[pecahan(*q) for q in((330,340),(372,330),(396,308),(388,284),(430,262),(470,250))]   # tepi danau, darat, kaki lereng, lereng
def maju(t): return float(kunci(t,(8.62,0),(8.95,.02),(10.2,PT[0]*.42),(11.5,PT[0]*.86),(12.0,PT[0]*.93),(12.75,PT[1]),(13.3,PT[1]+.015),(14.3,PT[3]),(14.75,PT[4]),(15.5,PT[5]),(HENTI,1.))[0]) if t>8.62 else 0.
def garis_layar(M,t,p):   # topeng garis di layar
    a,u=GRS[int(t*8)%3]; m=a*np.clip((p*PJ*4-u)*.5+.5,0,1) if p<1 else a; s=M[0,0]; lv=int(np.clip(math.floor(math.log2(4/s)+.25),0,3))
    for _ in range(lv): m=cv2.resize(m,(m.shape[1]//2,m.shape[0]//2),interpolation=cv2.INTER_AREA)
    return cv2.warpAffine(m,(M@Tm(GX0,GY0)@Sm(2**lv/4))[:2],(W,H),flags=cv2.INTER_LINEAR)
def tekstur(n,M):
    s=M[0,0]; lv=int(np.clip(math.floor(math.log2(4/s)+.25),0,3)); return cv2.warpAffine(TX[n][lv],(M@Sm(2**lv/4))[:2],(W,H),flags=cv2.INTER_LINEAR)
def kanvas(I,M,t,p=0.,gambar=1.,tint=(.98,.84,.80),gelap=0.,nisan=0.,denyut=1.,sketsa=None,warna=None):
    """p: panjang garis merah 0-1. gambar 0 kosong, 1 jadi. sketsa/warna: topeng layar untuk kanvas yang sedang dilukis"""
    L=tekstur('isi' if gambar else 'kosong',M).astype(f32)/255
    if sketsa is not None: L=L*(1-(k:=sketsa[...,None]))+tekstur('sketsa',M).astype(f32)/255*k
    if warna is not None: L=L*(1-(k:=warna[...,None]))+tekstur('isi',M).astype(f32)/255*k
    c=L[...,:3]*A(*tint)
    if gelap: l=c.mean(2,keepdims=True); c=(c*(1-.32*gelap)+l*.32*gelap)*(1-gelap*A(.44,.55,.50))
    if p>0:
        m=garis_layar(M,t,p); s=M[0,0]; m4=cv2.resize(m,(W//4,H//4),interpolation=cv2.INTER_AREA); al=L[...,3:]
        g1=cv2.GaussianBlur(m4,(0,0),max(1.,3.4*s/4)); g2=cv2.GaussianBlur(m4,(0,0),max(1.5,14*s/4)); gl=cv2.resize(g1*.55+g2*1.35*(1 if s>2 else .55),(W,H),interpolation=cv2.INTER_LINEAR)[...,None]*denyut
        c=c*(1-np.clip(gl*A(.25,.55,.55),0,.8))+gl*A(.95,.05,.08)*al*.95
        if nisan>0: c,al=taruh_nisan(c,al,M,t,nisan)
        x,y=ujung(p); X,Y=ke(M,x,y); d=np.hypot(XX[::4,::4]-X,YY[::4,::4]-Y)/s; h=cv2.resize(np.exp(-(d/7.5)**2),(W,H),interpolation=cv2.INTER_LINEAR)*(1. if p<1 else .55+.45*denyut)
        w=MRH*(1.05+.12*denyut)+h[...,None]*A(.45,.42,.30)*.8; c=c*(1-m[...,None])+w*m[...,None]
    I*=1-L[...,3:]; I+=c; return I
def taruh_nisan(c,al,M,t,u):   # tiga nisan muncul di lukisan, tepat di ujung garis
    h,w=NSN.shape[:2]; lb=64.; k=lb/w; s=M[0,0]*k; b=min(1,u*1.6); e=1+.16*math.exp(-u*6)*math.cos(u*14); a=cv2.resize(NSN,None,fx=min(1,s*1.02),fy=min(1,s*1.02),interpolation=cv2.INTER_AREA) if s<1 else NSN; q=w/a.shape[1]
    N=cv2.warpAffine(a,(M@Tm(520,228)@Sm(k*q*(2-e),k*q*e)@Tm(-a.shape[1]/2,-a.shape[0]))[:2],(W,H),flags=cv2.INTER_LINEAR)*halus(b); n4=cv2.resize(N[...,3],(W//4,H//4),interpolation=cv2.INTER_AREA); hl=cv2.resize(cv2.GaussianBlur(n4,(0,0),2.2*M[0,0]/4*2),(W,H),interpolation=cv2.INTER_LINEAR)[...,None]
    c=c+hl*A(.75,.06,.08)*.55*halus(b); return c*(1-N[...,3:])+N[...,:3]*A(.74,.58,.60),al
class Jalur:   # jalur ujung pensil, dan waktu munculnya tiap titik lukisan. Bagian yang muncul mengikuti pensil dengan pinggir seperti arsiran
    def __init__(s,P,batas):
        """P: (titik, mulai, selesai) untuk danau, rumah, gunung. batas: (y atas, y bawah, arah) tiap bagian"""
        s.B=[]; rg=np.random.default_rng(7); Y,X=np.mgrid[0:760,0:760].astype(f32); ar=cv2.resize(rg.normal(size=(110,110)).astype(f32),(1100,1100),interpolation=cv2.INTER_CUBIC); ar=cv2.remap(ar,X*.9+Y*.9,np.clip((X-Y)*.10+100,0,1099),cv2.INTER_LINEAR); gl=f.fbm(760,760,46,46,4,3)-.5; m=np.full((760,760),99.,f32)
        for (q,w0,w1),(y0,y1,ar_) in zip(P,batas):
            q=np.array(q,float); k=PchipInterpolator(np.arange(len(q)),q)(np.linspace(0,len(q)-1,len(q)*14)); d=np.r_[0,np.cumsum(np.hypot(*np.diff(k,axis=0).T))]; d=d/d[-1]*.5+np.linspace(0,1,len(k))*.5; s.B.append((w0+(w1-w0)*d,k)); u=(X-95)/580; u=u if ar_>0 else 1-u; yy=Y+gl*26; m=np.where((yy>=y0)&(yy<y1),np.clip(w0+(w1-w0)*(u*.96+ar*.030+gl*.20)+.02,w0,w1+.05),m)
        s.t=np.concatenate([b[0] for b in s.B]); s.P=np.concatenate([b[1] for b in s.B]); s.m=m.astype(f32)
    def ujung(s,t): return float(np.interp(t,s.t,s.P[:,0])),float(np.interp(t,s.t,s.P[:,1]))
    def topeng(s,t,M,lb): return cv2.warpAffine(np.clip((t-s.m)/lb,0,1),M[:2],(W,H),flags=cv2.INTER_LINEAR)
# ---------------- kabut dan cahaya
def _derau(seed,h=256,w=512,pk=1.55):
    r=np.random.default_rng(seed); F=np.fft.fft2(r.normal(size=(h,w))); R=np.hypot(np.fft.fftfreq(w)[None]*w,np.fft.fftfreq(h)[:,None]*h*1.6); R[0,0]=1; F=F/R**pk; F[0,0]=0; z=np.fft.ifft2(F).real; z=z/z.std(); return np.clip(.5+z*.21,0,1).astype(f32)
DR=[_derau(s) for s in(3,8,15)]; X4,Y4=XX[::4,::4],YY[::4,::4]
def uap(t,i,v,sk,cx=0.,cy=0.): return cv2.remap(DR[i],((X4+cx)*sk+t*v)%512,((Y4+cy)*sk*1.9+t*v*.13+i*60)%256,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
def kabuti(I,k,w): return I*(1-(q:=cv2.resize(np.clip(k,0,1).astype(f32),(W,H),interpolation=cv2.INTER_LINEAR)[...,None]))+A(*w)*q
def sinar(I,x,y,r,ku,w=(1.,.10,.12)): return tambah(I,np.exp(-((X4-x)**2+(Y4-y)**2)/(r*r)).astype(f32),w,ku)
def kabur(I,s):
    if s<.6: return I
    if s<4: return cv2.GaussianBlur(I,(0,0),s)
    a=cv2.resize(I,(W//4,H//4),interpolation=cv2.INTER_AREA); return cv2.resize(cv2.GaussianBlur(a,(0,0),s/4),(W,H),interpolation=cv2.INTER_CUBIC)
def debu(I,t,ku): f.debu(I,t,ku)
# ---------------- danau: tempat adegan 1, dengan suasana lain untuk tahun-tahun lalu
SUASANA={}; ASLI={k:getattr(f,k) for k in 'S0 AW G M_ BK RK RD'.split()}; AIRS={'senja':((.42,.19,.09),(1.,.86,.80),(1,.72,.5)),'siang':((.12,.25,.34),(.92,.98,1.),(.95,1.,1.)),'hujan':((.17,.21,.26),(.90,.96,1.),(.62,.68,.74)),'malam':((.012,.030,.075),(.90,.96,1.),(.30,.40,.62))}
def suasana(n):
    if n in SUASANA: return SUASANA[n]
    K0=list(ASLI); o=dict(ASLI); o['kilau']=1.
    if n!='senja':
        lum=lambda L:L[...,:3].mean(2,keepdims=True)
        if n=='malam': ns={'__file__':KODE+'/adegan/danau_malam.py','__name__':'malam'}; p=os.getcwd(); os.chdir(KODE+'/adegan'); exec(compile(open('danau_malam.py').read(),'danau_malam.py','exec'),ns); os.chdir(p); o={k:ns[k] for k in K0}; o['kilau']=.35
        else:
            st,gl,tr,gk,wk,rk,o_kl={'siang':([(0,(58,128,206)),(.5,(120,186,226)),(.85,(190,222,232)),(1.,(222,234,226)),(3,(222,234,226))],(.72,.80,.90),(1.06,1.04,1.),.55,(.74,.96,1.24),(.84,1.10,1.06),.25),'hujan':([(0,(74,86,108)),(.5,(98,112,132)),(1.,(140,152,164)),(3,(140,152,164))],(.30,.34,.42),(.50,.55,.63),.85,(.52,.66,.86),(.50,.64,.72),0.)}[n]
            Y0=np.arange(f.lh,dtype=f32)/(f.HOR*f.K); o['S0']=np.stack([np.interp(Y0,[a for a,_ in st],[c[k]/255 for _,c in st]) for k in range(3)],-1).astype(f32)[:,None].repeat(f.lw,1); a=o['AW'][...,3:]; l=lum(o['AW'])/np.maximum(a,.02); l=np.clip((l-.42)/.55,0,1); o['AW']=np.dstack([(A(*gl)*(1-l)+A(*tr)*l)*a*(1. if n=='siang' else 1.),a]).astype(f32)
            ub=lambda L,w,j:np.dstack([(L[...,:3]*(1-j)+lum(L)*j)*A(*w),L[...,3:]]).astype(f32); o['G']=ub(o['G'],wk,gk); o['M_']=ub(o['M_'],wk,.45); [o.__setitem__(k,ub(o[k],rk,.10 if n=='siang' else .35)) for k in('BK','RK','RD')]; o['kilau']=o_kl
    SUASANA[n]=o; return o
def pakai(n): o=suasana(n); [setattr(f,k,o[k]) for k in o if k!='kilau']; f.KILAU[0]=o['kilau']; f.DALAM[0],f.PANTUL[0],f.TEPI[0]=AIRS[n]
LRG=(703.,465.)   # titik lereng yang sama dengan ujung garis di lukisan
WKB={'senja':(.93,.68,.62),'siang':(.86,.92,.94),'hujan':(.60,.65,.71),'malam':(.13,.18,.32)}
def belakang(t,z,S,kb=.35,n='senja',tebal=0.,bur=None):
    """langit, gunung, tepi, air. z: besar, S: letak titik lereng di layar, kb: kabut tipis di kaki gunung, tebal: kabut yang menutup lereng"""
    zg=1+(z-1)*.775; F=((S[0]-zg*LRG[0])/(1-zg),(S[1]-zg*LRG[1])/(1-zg)); assert -2<=F[0]<=W+2 and -2<=F[1]<=H+2,(F,z,S)
    pakai(n); I=f.latar(t+9,z,F,(0,0),1,bur); wl=z*(f.WL-F[1])+F[1]; q=Y4-wl; w=WKB[n]
    if kb: d=np.where(q<0,np.exp(-((q+38*z)/(52*z))**2),np.exp(-((q)/(46*z))**2)*.62); k=kb*d*np.clip(.35+1.7*(uap(t,0,7.,.20/z)-.28),0,1.3); I=kabuti(I,k,w)
    if tebal:
        d=np.exp(-(((X4-S[0]-20*z)/(430*z))**2+((Y4-S[1]-25*z)/(150*z))**2)); u1,u2=uap(t,1,15.,.17/z),uap(t,2,-9.,.33/z); k=np.clip(d*1.9*tebal,0,1)*np.clip(.62*tebal**1.3+1.35*(u1-.5)+.75*(u2-.5),0,1)*np.where(q>0,np.exp(-(q/(34*z))**2),1); I=kabuti(I,k*.97,w)
        k=np.clip(tebal*np.exp(-((Y4-S[1]-95*z)/(75*z))**2),0,1)*np.clip(.5*tebal**1.3+1.6*(u1-.45),0,1)*np.where(q>0,np.exp(-(q/(60*z))**2),1); I=kabuti(I,k*.9,w)
    return I
ES=.74; SE=.613; KK=(1127.,452.); PK=(850.,992.)   # skala kanvas dan Semeru di layar pada z=1, letak kuda-kuda, letak kaki
class Kam:   # kamera latar depan: z, titik diam F, geser
    def __init__(s,z,F,pan=(0,0)): s.z,s.F,s.p=float(z),F,pan
    def __call__(s,x,y): return s.z*(x-s.F[0])+s.F[0]+s.p[0],s.z*(y-s.F[1])+s.F[1]+s.p[1]
    def kanvas(s): return Tm(*s(*KK))@Sm(ES*s.z)
    def orang(s,dx=0.,dy=0.,sx=1.,sy=1.,dari=PK): x,y=s(dari[0]+dx,dari[1]+dy); return Tm(x,y)@Sm(SE*s.z*sx,SE*s.z*sy)@Tm(-600,-KAKI)
    def rumput(s,I,L,t,amp,dy=0.,k=1.):
        z=1+(s.z-1)*k; return f.ov(I,f.rumput(L,t,z,s.F,(s.p[0]*k,s.p[1]*k+dy),amp))
def bayangan(I,x,y,r,ku=.55): I*=1-np.exp(-(((XX-x)/r)**2+((YY-y)/(r*.136))**2))[...,None]*ku; return I
def tutup(I,kusam=0.): return f.akhir(I,kusam)
# ---------------- potongan gambar
def lebar(t,n):   # Semeru di depan kanvas; sekarang atau tahun-tahun lalu
    a=t/C1; z=1.05+.07*a; K=Kam(z,(1150,600)); zb=1.30+.03*a; I=belakang(t,zb,(452-6*a,505),.42 if n!='siang' else .15,n,.55 if n=='senja' else (.35 if n=='hujan' else 0),f.burung(t,5,150,230,26) if n in('senja','siang') else None); c={'senja':SENJA,'siang':SIANG,'hujan':HUJAN,'malam':MALAM}[n]
    I=K.rumput(I,f.BK,t,5); tn={'senja':(.98,.84,.80),'siang':(1.,1.,.97),'hujan':(.66,.72,.80),'malam':(.40,.49,.72)}[n]; I=kanvas(I,K.kanvas(),t,0.,0 if n=='senja' else 1,tn); x,y=K(*PK); I=bayangan(I,x,y,250*z,.5)
    if n=='senja': I=semeru(I,K.orang(),t,'depan','kanan_kd' if kedip(t,.62) else 'kanan',((1,c),),ang=.6*math.sin(t*1.7))
    else: I=semeru(I,K.orang(),t,'lukis','lukis_kd' if kedip(t,2.15) else 'lukis',((1,c),),ang=1.2*math.sin(t*3.9),ku=1.35 if n=='hujan' else 1.,laju=19.)
    I=K.rumput(I,f.RK,t+.4,6,34,1.02); I=K.rumput(I,f.RD,t,8,46,1.6)
    if n=='hujan': import efek4; I=efek4.hujan(I,t,.85,-.16,terang=.75)
    if n in('senja','siang'): debu(I,t,.9 if n=='senja' else .4)
    return tutup(I)
def usap(P,Q,u):   # sapuan kuas dari kiri ke kanan
    mk=XX/W*.86+(f.BN-.5)*.34+(YY/H-.5)*.10; lo,hi=mk.min(),mk.max(); th=ln(lo-.03,hi+.03,u); o=ss(0,.018,th-mk)[...,None]; e=np.exp(-((mk-th)/.010)**2)[...,None]*.55; return P*(1-o)*(1-e)+Q*o*(1-e)+e*A(.16,.13,.14)
def buka_adegan(t):
    B=[(0,'senja'),(T1,'siang'),(T2,'hujan'),(T3,'malam')]; i=max(k for k,(w,_) in enumerate(B) if t>=w); u=(t-B[i][0])/.20
    if i and u<1: return usap(lebar(t,B[i-1][1]),lebar(t,B[i][1]),halus(u))
    return lebar(t,B[i][1])
_wv=lambda x0,x1,y0,y1,n:[(x0+(x1-x0)*i/n,y0 if i%2 else y1) for i in range(n+1)]
JP=Jalur([(_wv(104,668,356,418,8),3.42,4.22),(_wv(664,104,268,336,8),4.38,5.02),([(104,292),(180,262),(262,196),(330,160),(392,214),(452,128),(520,232),(590,130),(664,240)],5.18,6.02)],((342,999,1),(258,342,-1),(-99,258,1)))
def melukis(t):   # kanvas dari dekat: danau, rumah, gunung muncul mengikuti ucapan
    a=(t-C1)/(C2-C1); s=2.50+.13*a; cx,cy=kunci(t,(C1,376,300),(4.3,392,300),(5.1,380,284),(6.0,386,262),(C2,384,266)); M=Tm(W/2+3*math.sin(t*1.1),H/2+3*math.sin(t*1.5+1))@Sm(s)@Tm(-cx,-cy)
    I=kabur(belakang(t,1.6,(470,470),.4,'senja',.5),14.); b0=JP.topeng(t,M,.04); b1=JP.topeng(t-.12,M,.22); I=kanvas(I,M,t,0.,0,sketsa=b0,warna=b1,tint=(1.,.87,.82))
    # pensil besar masuk dari kiri bawah
    x,y=JP.ujung(t); gr=ss(3.30,3.42,t)*(1-ss(6.04,6.12,t)); angkat=1-gr; jd=0.
    for w0,w1 in((4.22,4.38),(5.02,5.18)): jd+=math.sin(math.pi*float(np.clip((t-w0)/(w1-w0),0,1)))*26 if w0<t<w1 else 0
    kl=1-halus((6.42-t)/.36) if t>6.05 else 0.; ms=1-halus((t-C1+.12)/.26); X,Y=ke(M,x,y); X+=(-jd*.5-angkat*18)*1.; Y+=jd+angkat*14; X-=1500*(kl+ms); Y+=1150*(kl+ms); th=-46+3.5*math.sin(t*9.)*gr+2*math.sin(t*2.2); r=s/ES*SE
    # th: arah pegangan dari ujung, ke kiri bawah
    P=Tm(X,Y)@Rm(math.radians(180+th))@Sm(r,r)@Tm(761,0); P2=Tm(26,34)@P; I=bayang_pensil(I,P2,.34*(gr*.6+.4)); I=pasang(I,'s7_pensil',P,((1,(1,(1.,.60,.25),(1.,.88,.80),(.92,.78,.80),.35)),))
    debu(I,t,.5); return tutup(I)
def bayang_pensil(I,M,ku):
    a,k,o=potong('s7_pensil',1.); L=cv2.warpAffine(a[...,3],(Sm(.25)@M@Tm(*o)@Sm(1/k))[:2],(W//4,H//4),flags=cv2.INTER_LINEAR); I*=1-ku*cv2.resize(cv2.GaussianBlur(L,(0,0),4.5),(W,H),interpolation=cv2.INTER_LINEAR)[...,None]; return I
def merah_naik(t): return halus((t-8.35)/2.6)
def denyut(t): return .86+.14*math.sin(t*5.2)+.05*math.sin(t*13.)
def muka(t):   # wajah dari dekat: pensil kembali ke punggung, lalu cahaya merah kena pipinya
    a=(t-C2)/(C3-C2); mr=halus((t-7.55)/.35)*(.55+.25*denyut(t)); z=2.02+.10*halus(a); K=Kam(z,(905,455),(-18+10*a,40)); I=belakang(t,1.72,(430,520),.45,'senja',.75); I=kabur(I,9.)
    lt=halus((t-7.68)/.10); th=7.10; kp='kanan' if t<7.70 else 'kaget_kn'; kp=('kanan_kd' if t<7.70 else 'kaget_kd') if kedip(t,7.18,7.70) else kp; dy=-10*math.exp(-((t-7.78)/.07)**2)
    tk=halus((t-6.60)/.30); G=((1-mr*.85,SENJA),(mr*.85,MERAH)); M=K.orang(0,dy); 
    if tk<1:   # pensil meluncur ke punggung
        q=1-tk; Mp=M@Tm(-420*q,-560*q)@putar(-30*q,600,700); I=pasang(I,'s7_punggung',Mp,G); I=semeru_tanpa_pensil(I,M,t,kp,G)
    else: j=math.exp(-(t-6.9)*16)*math.cos((t-6.9)*40)*5; I=semeru(I,M@Tm(0,j),t,'depan',kp,G,ang=-.8*mr+.6*j*.2,ku=.45 if t>6.95 else 1.)
    X,Y=ke(K.kanvas(),100,250); 
    I=kanvas_kabur(I,K.kanvas(),t,8.); I=sinar(I,X+330,Y+40,760,.42*mr); debu(I,t,.8*(1-.6*mr)); return tutup(I)
def semeru_tanpa_pensil(I,M,t,kp,G):
    B=napas(M,t); i=int(t*15)%24
    for n,m,w in(('s7_kaki',B,None),(f's7_badan_{i}',B,None),('s7_lk_0',B,None),('s7_k_'+kp,B@putar(.5*math.sin(t*1.3),600,770),(t,1.))): I=pasang(I,n,m,G,angin=w)
    return I
def kanvas_kabur(I,M,t,s,p=0.,**k):   # kanvas di depan, di luar fokus
    L=np.zeros((H,W,3),f32); B=np.ones((H,W,3),f32); a=kanvas(L,M,t,p,**k); b=kanvas(B,M,t,p,**k); al=1-np.clip(b-a,0,1); return I*(1-kabur(al,s))+kabur(a,s)
def dekat(t):   # garis merah tumbuh dari dasar danau, naik ke tepi
    p=maju(t); mr=merah_naik(t); x,y,s=kunci(t,(C3,306,362,5.0),(8.9,312,356,4.7),(10.6,320,350,4.5),(11.7,334,344,4.45),(12.5,352,334,4.3),(C4,366,326,4.25)); gt=.9; M=Tm(W/2+5*math.sin(t*1.3),H/2+4*math.sin(t*1.7+1))@Rm(math.radians(.5*math.sin(t*.7)))@Sm(s)@Tm(-x,-y)
    I=np.zeros((H,W,3),f32); I=kanvas(I,luruskan(M),t,p,1,tint=(1.,.86,.80),gelap=.12+.50*mr,denyut=denyut(t))
    if t<9.0:   # titik merah merembes keluar di dasar danau
        u=(t-8.27)/.35; X,Y=ke(luruskan(M),*ujung(0.))
        if u>0: r=4+15*pantul(u*1.1,9,4); m=ss(r+1.5,r-1.5,np.hypot(XX-X,YY-Y)+(f.BN-.5)*7)[...,None]; I=I*(1-m)+MRH*1.1*m
        if u>0: I=sinar(I,X,Y,150,.35*min(1,u)*(1-halus((t-8.7)/.3)))
    X,Y=ke(luruskan(M),*ujung(p)); I=percik_merah(I,t,X,Y,.8*halus((t-8.7)/.3)); debu(I,t,.35); I=I*pinggir(t,mr); return tutup(I)
def luruskan(M): m=M.copy(); s=math.hypot(M[0,0],M[1,0]); m[0,0]=m[1,1]=s; m[0,1]=m[1,0]=0; c=M@np.array([0,0,1.]); return m
def pinggir(t,mr): d=np.hypot((XX-W/2)/(W*.62),(YY-H/2)/(H*.66)); return 1-(.62*mr*ss(.35,1.15,d))[...,None]*A(.80,1.,1.)
PC=np.random.default_rng(9).random((46,5))
def percik_merah(I,t,X,Y,ku):   # serbuk kecil yang lepas dari ujung garis
    if ku<=0: return I
    for a,b,c,d,e in PC:
        hd=.55+.5*c; u=((t+a*hd)%hd)/hd; q=(b-.5)*3.6; r=(12+95*u*(.4+d)); x=X+math.cos(q-1.5)*r+9*math.sin(t*6+a*30); y=Y+math.sin(q-1.5)*r*.9-26*u; k=ku*(1-u)**1.5; rr=2.+3.4*e*(1-u)
        x0,y0=int(x),int(y)
        if 14<x0<W-14 and 14<y0<H-14: gg=np.exp(-((XX[y0-12:y0+13,x0-12:x0+13]-x)**2+(YY[y0-12:y0+13,x0-12:x0+13]-y)**2)/(rr*rr))[...,None]; I[y0-12:y0+13,x0-12:x0+13]=I[y0-12:y0+13,x0-12:x0+13]*(1-gg*k*.7)+gg*k*A(1.,.20,.16)
    return I
def kaget(t):   # Semeru mundur, garisnya terus naik di kanvas
    u=t-C4; p=maju(t); z=1.34+.05*halus(u/1.75); K=Kam(z,(1240,470),(-20,-6)); I=belakang(t,1.46,(315,505),.45,'senja',.7); I=kabur(I,2.); I=K.rumput(I,f.BK,t,5)
    mr=.60+.18*denyut(t); lm=np.clip((t-13.22)/.30,0,1); lk=float(np.clip(pantul(t-13.20,15,9),0,1.18)); hop=math.sin(math.pi*lm)*62 if 0<lm<1 else 0; dx=-78*halus((t-13.22)/.30)-10*halus((t-13.6)/.9); gp=math.exp(-((t-13.54)/.045)**2)*.05
    I=kanvas(I,K.kanvas(),t,p,1,gelap=.30,denyut=denyut(t)); x,y=K(PK[0]+dx,PK[1]); I=bayangan(I,x,y,250*z*(1-hop/400),.5*(1-hop/140)); kp='kaget_kd' if kedip(t,14.2) else 'kaget_kn' if t<13.22 or t>13.75 else 'kaget'
    G=((1-mr*.8,SENJA),(mr*.8,MERAH)); I=semeru(I,K.orang(dx,-hop,1+gp,1-gp),t,'depan',kp,G,ang=-3.2*halus((t-13.2)/.2)+1.6*halus((t-13.6)/.5),lk=lk,ku=.6)
    X,Y=ke(K.kanvas(),*ujung(p)); I=sinar(I,X,Y,520,.26*denyut(t)); I=K.rumput(I,f.RK,t+.4,6,34,1.02); I=K.rumput(I,f.RD,t,8,46,1.5); I=percik_merah(I,t,X,Y,.6); debu(I,t,.6); return tutup(I*pinggir(t,.45))
def makam(t):   # garis berhenti di satu titik, tiga nisan muncul di lukisan
    p=maju(t); x,y,s=kunci(t,(C5,462,268,4.1),(15.5,486,254,4.25),(HENTI,508,240,4.5),(16.9,514,234,4.7),(18.2,517,226,5.3),(C6,519,222,5.9)); b=math.exp(-max(0,t-HENTI)*9)*(t>=HENTI); X0=10*b*math.sin(t*85); Y0=9*b*math.cos(t*71); M=Tm(W/2+X0+4*math.sin(t*1.3),H/2+Y0+4*math.sin(t*1.7+1))@Sm(s*(1+.02*b))@Tm(-x,-y)
    dn=denyut(t) if t<HENTI else .82+.34*max(0,math.sin((t-HENTI)*2*math.pi*1.12))**4+.8*b; I=np.zeros((H,W,3),f32); I=kanvas(I,M,t,p,1,tint=(1.,.86,.80),gelap=.62,nisan=max(0,(t-NISAN)/.9),denyut=dn)
    X,Y=ke(M,*ujung(p))
    if t>=HENTI: u=t-HENTI; r=60+900*u; d=np.hypot(XX-X,YY-Y); I+=(np.exp(-((d-r)/(16+60*u))**2)*max(0,.40-.8*u))[...,None]*A(1.,.10,.12)
    I=percik_merah(I,t,X,Y,.8 if t<HENTI else max(0,.8-(t-HENTI)*1.5)); debu(I,t,.3); return tutup(I*pinggir(t,1.))
def menoleh(t):   # melihat ke kanvas, membalik badan, kamera naik melewati topinya ke lereng yang tertutup kabut
    a=halus((t-BALIK-.13)/2.15); a2=max(0,t-BALIK-1.2); aw=halus((t-C6)/2.3); mr=(.62+.16*denyut(t))*(1-.55*halus((t-BALIK)/.4)); z=ln(1.62+.06*aw,2.9,a**1.25); K=Kam(z,(1010,330),(ln(-10,260,a),70+1300*a**1.35)); S=(ln(420,960,a),ln(520,500,a)); zb=ln(1.38,2.0,a)+.045*a2
    I=belakang(t,zb,S,.5,'senja',ln(.95,1.42,a)); I=kabur(I,2.2*(1-a)); bl=0. if a<.05 else 13*halus((a-.05)/.5)
    if a<.93:
        if bl<.4: I=K.rumput(I,f.BK,t,5)
        I=kanvas(I,K.kanvas(),t,1.,1,gelap=.35,nisan=3.,denyut=denyut(t)) if bl<.4 else kanvas_kabur(I,K.kanvas(),t,bl,1.,gelap=.35,nisan=3.,denyut=denyut(t))
        w=(t-BALIK)/.13; lb=max(.06,abs(math.cos(math.pi/2*np.clip(w+1,0,2)))) if -1<w<1 else 1.; blk=t>=BALIK; G=((1-mr*.75,SENJA),(mr*.75,MERAH)); M=K.orang(0,0,lb,1+.02*(1-lb))
        if blk: I=semeru(I,M,t,'belakang',cahaya=G,ang=1.2*math.sin(t*1.6),kabur=bl)
        else: kp='kaget_kn' if t<20.9 else 'cemas'; kp='kaget_kd' if kedip(t,20.05,20.92) else kp; I=semeru(I,M,t,'depan',kp,G,ang=1.6*halus((t-19.8)/.5)-1.2*halus((t-21.2)/.4),ku=.7)
        X,Y=ke(K.kanvas(),520,226); I=sinar(I,X,Y,620*z/1.6,.22*denyut(t)*(1-a))
    k=.40*a*np.clip(.4+1.5*(uap(t,2,26.,.11)-.45),0,1)*ss(250,900,Y4); I=kabuti(I,k,(.90,.67,.62)); debu(I,t,.5*(1-a)+.15); return tutup(I*(1-.10*a))
# ---------------- jalan ke lereng
JLN=[]
def tempat():
    if not JLN: JLN.append(Tempat(SINI+'/lapisan/jalan.npz'))
    return JLN[0]
KBJ=(.885,.675,.640)
def _papan():
    a=cv2.imread(PS+'s7_papan.png',-1)[...,3]; kt=INFO['s7_papan']['kotak']; z=a.shape[1]/kt[2]; r=np.where(a.max(1)>25)[0]; c=np.where(a.max(0)>25)[0]; return kt[1]+r[0]/z,kt[1]+r[-1]/z,kt[0]+(c[0]+c[-1])/2/z
PY0,PY1,PXC=_papan(); PPN=(-2.5,7.4,.05); TP=1.55
def papan(I,S,t,kabur_=0.,kb=.10):   # papan larangan abu-abu, sedikit goyang kena angin
    x,y,p=S.titik(*PPN); k=TP/(PY1-PY0)*p; M=Tm(x,y)@Rm(math.radians(.5*math.sin(t*1.7)+.25*math.sin(t*3.9)))@Sm(k)@Tm(-PXC,-PY1); I=g.bayang(I,x,y,.62*p,.40,1); return pasang(I,'s7_papan',M,((1,(1,(1.,.72,.52),(.95-kb,.84,.84),(.84,.76,.80),.55)),),kabur=kabur_)
def jalan(t,cx,cy,zm,gs,orang=None,kbt=1.,kabur_=(0,0,0),angin=1.):
    """gs: geser kamera (kanan, maju, naik) dalam meter. orang: (x,y meter, cahaya) Semeru dari belakang"""
    S=tempat().kamera(cx,cy,zm,gs); I=None; hz=S.titik(0,400,0)[1]
    def kab(I,ku,i,v,dy,tb): d=np.exp(-((Y4-hz-dy*zm)/(tb*zm))**2); return kabuti(I,ku*kbt*d*np.clip(.34+1.9*(uap(t,i,v,.16/zm,cx*zm,0)-.36),0,1),KBJ)
    for i in range(S.n):
        if i==3: I=papan_atau(I,S,t,orang,kabur_)
        L=S.lapis(i,t,angin)
        if i>=3 and kabur_[2]: L=cv2.GaussianBlur(L,(0,0),kabur_[2])
        I=tumpuk(I,L)
        if i<3 and kabur_[0]: I=kabur(I,kabur_[0]) if i==2 else I
        if i==0: I=kab(I,.80,0,9.,-60,200)
        if i==1: I=kab(I,.95,1,15.,20,120)
        if i==2: I=kab(I,.62,2,24.,120,120)
    return I,S
def papan_atau(I,S,t,orang,kabur_): return papan(I,S,t,kabur_[1])
def jalan_lebar(t):   # dari kabut di ujung jalan, mundur sampai papan larangan kelihatan
    a=halus((t-C7+.25)/2.35); q=.012*(t-C7); I,S=jalan(t,ln(1330,1165,a),ln(745,704,a),ln(1.18,.850,a)+q,(ln(.55,0,a),ln(3.1,0.,a),ln(-.1,0,a)),kbt=1.15); I=depan(I,t,.30); debu(I,t,.35); return tutup(I*.97)
def depan(I,t,ku): k=ku*np.clip(.2+1.8*(uap(t,1,38.,.075)-.45),0,1)*ss(300,1000,Y4); return kabuti(I,k,KBJ)
def papan_dekat(t):   # tulisan papan terbaca, topi Semeru masuk dari kanan
    a=(t-C8)/(C9-C8); I,S=jalan(t,ln(588,560,halus(a)),ln(1000,992,a),ln(1.72,1.86,halus(a)),(0,ln(.2,.5,a),0),kbt=.9,kabur_=(2.6,0,2.0),angin=.45); I=depan(I,t,.22)
    b=pantul((t-28.95)*.9,5.,4.5); X=ln(2560,1640,min(b,1.1)); r=1.38; M=Tm(X,1420+8*math.sin(t*2.1))@Rm(math.radians(-3+2*b))@Sm(r)@Tm(-600,-760); I=pasang(I,'s7_blk_kepala',M,((1,KABUT),),kabur=9.) if t>28.95 else I
    debu(I,t,.3); return tutup(I*.97)
def penutup(t):   # Semeru berdiri di depan papan, jalannya hilang ditelan kabut
    a=(t-C9)/(DUR-C9); I,S=jalan_orang(t,ln(1165,1185,a),ln(714,712,a),ln(.865,.905,halus(a)),(0,ln(0,.2,a),0),1.15+.35*a); I=depan(I,t,.34+.2*a); debu(I,t,.3); return tutup(I*.95)
def jalan_orang(t,cx,cy,zm,gs,kbt):
    global papan_atau; asal=papan_atau
    def isi(I,S,t,o,k):
        I=papan(I,S,t); x,y,p=S.titik(.45,7.85,.02); I=g.bayang(I,x,y,.62*p,.42,1); M=Tm(x,y)@Sm(SMR*p)@Tm(-600,-KAKI); return semeru(I,M,t,'belakang',cahaya=((1,KABUT),),ang=1.0*math.sin(t*1.5)-2.*halus((t-30.5)/.6),ku=1.2)
    papan_atau=isi
    try: return jalan(t,cx,cy,zm,gs,kbt=kbt)
    finally: papan_atau=asal
def gambar(t): return (buka_adegan if t<C1 else melukis if t<C2 else muka if t<C3 else dekat if t<C4 else kaget if t<C5 else makam if t<C6 else menoleh if t<C7 else jalan_lebar if t<C8 else papan_dekat if t<C9 else penutup)(t)
_LC=ctypes.CDLL(None); _HIT=[0]
def bingkai(n):
    _HIT[0]+=1; _HIT[0]%3 or _LC.malloc_trim(0)   # memori bekas gambar besar dikembalikan ke mesin
    t=n/FPS; I=gambar(t)
    if C7<=t<C7+.40: k=halus((t-C7+.02)/.42); I=menoleh(t)*(1-k)+I*k; I=I*(1-(q:=.62*math.sin(math.pi*k)))+A(.86,.66,.62)*q   # kabut lereng menyatu dengan kabut di jalan
    if t<.45: I=I*ss(0,.45,t)
    if t>DUR-.75: I=I*(1-ss(DUR-.75,DUR-.05,t))
    return f.u8(I)
if __name__=='__main__':
    if sys.argv[1]=='foto':
        for n in sys.argv[2:]: cv2.imwrite(f'hasil/f_{float(n):05.2f}.jpg',bingkai(int(round(float(n)*FPS)))[...,::-1],[1,92])
    elif sys.argv[1]=='gerak': json.dump([round(maju(i/FPS),4) for i in range(int(DUR*FPS))],open('gerak.json','w'))   # panjang garis tiap frame, dipakai bunyi7.py
    else:
        a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-g','60','-threads','1','tmp_'+o],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(bingkai(n).tobytes())
        p.stdin.close(); assert p.wait()==0; os.rename('tmp_'+o,o); print(o,'jadi',flush=True)
