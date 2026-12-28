"""Adegan 6: Pensil yang nggak bisa bohong (32 detik).
Foto: KODE=... python3 adegan6.py foto 2 8 ... | Klip: python3 adegan6.py 0 240 v0.mp4 (jalankan siapkan6.py dulu)"""
import os,sys,math,json,subprocess,functools; SINI=os.path.dirname(os.path.abspath(__file__)); KODE=os.path.abspath(os.environ.get('KODE',os.path.join(SINI,'../../kode'))); PWD0=os.getcwd()
sys.path.insert(0,KODE+'/adegan'); os.chdir(KODE+'/adegan'); import numpy as np,cv2,film as f,cairocffi as ca; os.chdir(PWD0); import panggung as g
from panggung import W,H,FPS,XX,YY,ss,A,f32,Tm,Sm,Rm,putar,ke,Tempat,tumpuk,bayang
DUR=32.; C1,C2,C3,C4,C5,C6,C7,C8,C9=1.9,4.75,7.6,10.7,13.2,17.3,18.6,23.9,29.2   # potongan: buku dan arang patah | dahan, ingatan | meraut | memasang ujung | penghapus | wajah di buku | wajah datar | kanvas | tumbuh | pulang
PATAH=.92; RAUT=(4.95,5.50,6.03,6.52,6.96); KLIK=9.52; DAUN=11.95   # arang patah; lima serutan; ujung arang terpasang; daun hinggap di penghapus
G1,G2,S1,S2=13.32,15.30,15.42,15.84; LEPAS,LURUS=15.88,16.14   # menggambar wajah, menggambar senyum; pensil diangkat, senyumnya lurus sendiri
SENTUH=21.45; DORONG,JATUH=24.18,24.66; T1,T2=24.86,26.56; PAS=27.74   # ujung pensil menyentuh kanvas; topi didorong lalu jatuh lagi; sebelas tahun lewat; memegang topi yang sudah pas
PS=KODE+'/tokoh/pose/'; INFO=json.load(open(PS+'adegan6.json')); T={}
def tempat(n):
    if n not in T: T[n]=Tempat(SINI+f'/lapisan/{n}.npz')
    return T[n]
def halus(x): x=float(np.clip(x,0,1)); return x*x*(3-2*x)
def ln(a,b,u): return a+(b-a)*u
def kedip(t,*w): return any(abs(t-q)<.075 for q in w)
def kelabu(I,k): l=I.mean(2,keepdims=True); return I*(1-k)+l*A(.965,1.,1.07)*k
# ---------------- tokoh: potongan pose06.py, digerakkan sendiri-sendiri
PAGI=(1,(1.,.82,.66),(.93,.94,.97),.50); CERAH=(1,(1.,.74,.44),(.985,.975,.955),.75); SIANG=(1,(1.,.86,.62),(1.,.985,.965),.70); SENJA=(1,(1.,.55,.18),(1.,.90,.84),.85)
POLOS=('s6_r_l','s6_r_p','s6_u_l','s6_u_r','s6_u_arang','s6_b_l','s6_b_r','s6_d_l_','s6_d_r','s6_serut','s6_arang')   # lengan dan benda kecil tanpa garis cahaya, jadi sambungan bahunya nggak kelihatan
LEBAR=('s6_uk','s6_topi','s6_m_','s6_dk','s6_l_kp')   # yang tertiup angin butuh pinggir lebih lebar
@functools.lru_cache(maxsize=64)
def potong(n,sk):   # gambar dipotong ke isinya dan diperkecil ke ukuran layar
    kt=INFO[n]['kotak']; a=cv2.imread(PS+n+'.png',-1); z=a.shape[1]/kt[2]; r=np.where(a[...,3].any(1))[0]; c=np.where(a[...,3].any(0))[0]; p=14; pk=110 if n.startswith(LEBAR) else p; y0,y1,x0,x1=max(r[0]-pk,0),min(r[-1]+p,a.shape[0]),max(c[0]-pk,0),min(c[-1]+pk,a.shape[1]); a=a[y0:y1,x0:x1].astype(f32)/255; a=np.dstack([a[...,2::-1]*a[...,3:],a[...,3:]]); k=min(1.,sk/z)
    if k<1: a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
    return a,z*k,(kt[0]+x0/z,kt[1]+y0/z)
@functools.lru_cache(maxsize=128)
def terang(n,sk,arah,rim,tint,kuat):
    a,k,o=potong(n,sk); al=a[...,3]; q=max(1.1,11*k); sh=cv2.GaussianBlur(cv2.warpAffine(al,A([1,0,q*arah],[0,1,q*.75]),(al.shape[1],al.shape[0])),(0,0),max(.6,q*.4)); rm=np.clip(al*(1-sh),0,1)[...,None]; X=np.linspace(o[0],o[0]+al.shape[1]/k,al.shape[1]); Y=np.linspace(o[1],o[1]+al.shape[0]/k,al.shape[0]); gx=np.clip((X-150)/900,0,1)[None,:,None]; gy=np.interp(Y,[270,1390],[1.04,.90])[:,None,None]; gx=gx if arah>0 else 1-gx; tt=A(*tint)*(1-gx)+A(*tint)*A(.90,.88,.92)*gx
    return np.dstack([np.clip(a[...,:3]*tt*gy+rm*A(*rim)*kuat,0,al[...,None]*1.15),al]).astype(f32)
@functools.lru_cache(maxsize=64)
def bobot_angin(n,sk,dy):   # bagian yang tertiup angin: ujung pita hijau, ujung rambut, ujung baju. dy: kepala digambar lebih rendah sebanyak ini
    a,k,o=potong(n,sk); h,w=a.shape[:2]; X=(np.arange(w,dtype=f32)/k+o[0])[None]; Y=(np.arange(h,dtype=f32)/k+o[1]-dy)[:,None]; c=np.clip; nol=np.zeros((h,w),f32); p=r=j=nol
    if n.startswith(('s6_uk','s6_topi')): p=c((X-846)/215,0,1.2)*ss(352,392,Y)*(1-ss(590,625,Y))
    if n.startswith(('s6_uk','s6_m_')): r=c((Y-742)/120,0,1.1)*c((np.abs(X-600)-128)/70,0,1)*(1-ss(872,892,Y))
    if n.startswith('s6_dk'): p=c((X-815)/190,0,1.2)*ss(200,240,Y)*(1-ss(465,500,Y)); r=c((Y-560)/130,0,1.1)*c((np.abs(X-590)-185)/90,0,1)*(1-ss(745,765,Y))
    if n.startswith('s6_l_kp'): p=c((385-X)/185,0,1.2)*ss(190,230,Y)*(1-ss(450,480,Y)); r=c((Y-590)/190,0,1.1)
    if n.startswith('s6_d_badan'): j=c((Y-1030)/250,0,1.1)*c((np.abs(X-600)-20)/120,0,1)
    if n.startswith('s6_l_badan'): j=c((Y-1070)/230,0,1.05)*(1-ss(1296,1326,Y))
    return p.astype(f32),r.astype(f32),j.astype(f32),np.broadcast_to(np.arange(w,dtype=f32),(h,w)),np.broadcast_to(np.arange(h,dtype=f32)[:,None],(h,w)),k
def pasang(I,n,M,cahaya,angin=None,redup=None,al=1.,topeng=None,gelap=None):
    """cahaya: [(bobot, setelan)], angin: (waktu, kuat, geser gambar), redup: (kuat, batas atas) bayangan pinggir topi, topeng: fungsi (X,Y) satuan gambar -> 0..1, gelap: (kuat, warna) malam"""
    sk=math.hypot(M[0,0],M[1,0]); q=max(.05,round(sk*1.04*16)/16); L=None
    for b,c in cahaya:
        if n.startswith(POLOS): c=c[:3]+(0,)
        if b>0: s=terang(n,q,*c); L=s*b if L is None else L+s*b
    a,k,o=potong(n,q)
    if redup and redup[0]>.003: Y=(np.arange(L.shape[0],dtype=f32)/k+o[1])[:,None,None]; d=redup[0]*ss(redup[1],redup[1]+46,Y); L=np.dstack([L[...,:3]*(1-d*A(.66,.60,.48)),L[...,3]])
    if topeng is not None: X,Y=np.meshgrid(np.arange(L.shape[1],dtype=f32)/k+o[0],np.arange(L.shape[0],dtype=f32)/k+o[1]); L=L*topeng(X,Y)[...,None]
    if gelap: L=np.dstack([L[...,:3]*(1-gelap[0]+gelap[0]*A(*gelap[1])),L[...,3]])
    if angin:
        t,ku,dy=angin; p,r,j,mx,my,_=bobot_angin(n,q,round(dy)); dx=(p*(15*math.sin(t*5.3)+7*np.sin(t*8.1-p*2.6)+10*(ku-1))+r*(6.5*math.sin(t*4.2+1)+3.*math.sin(t*7.3))+j*(8.*np.sin(t*3.1+mx/k*.006)+3.5*math.sin(t*5.7+1)+5*(ku-1)))*k*ku; dv=(p*(17*np.sin(t*6.1-p*2.2)-5*(ku-1))-j*2.5*np.sin(t*3.1+mx/k*.012))*k*ku; L=cv2.remap(L,(mx-dx).astype(f32),(my-dv).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
    m=M@Tm(*o)@Sm(1/k); h,w=L.shape[:2]; P=np.array([ke(m,x,y) for x,y in((0,0),(w,0),(0,h),(w,h))]); x0,y0=np.floor(P.min(0)).astype(int)-1; x1,y1=np.ceil(P.max(0)).astype(int)+2; x0,y0,x1,y1=max(x0,0),max(y0,0),min(x1,W),min(y1,H)
    if x1<=x0 or y1<=y0: return I
    L=cv2.warpAffine(L.astype(f32),(Tm(-x0,-y0)@m)[:2].astype(f32),(x1-x0,y1-y0),flags=cv2.INTER_LINEAR)*al; s=np.s_[y0:y1,x0:x1]; I[s]=I[s]*(1-L[...,3:])+L[...,:3]; return I
SMR=1.218/1090; KAKI=1384.; SM9=1.218/1090/.74*.869; KAKI9=1440.   # meter per satuan gambar dan telapak kaki: Semeru Kecil, Semeru 19
def napas(M,t,kaki=KAKI): n=.5+.5*math.sin(t*1.9); return M@Tm(0,kaki)@Sm(1-.004*n,1+.010*n)@Tm(0,-kaki)
def diri(x,y,p,s=SMR,kaki=KAKI): return Tm(x,y)@Sm(p*s)@Tm(-600,-kaki)   # berdiri di titik layar x,y dengan p piksel per meter
BUAT={}; ARANG_=(.175,.160,.155)   # gambar buatan kode; warna arang
# ---------------- lembar datar: peta, maklumat, buku, tangan
@functools.lru_cache(maxsize=40)
def datar(n,lv):
    if not lv and n in BUAT: return BUAT[n]()
    if lv: a=datar(n,lv-1); return cv2.resize(a,(a.shape[1]//2,a.shape[0]//2),interpolation=cv2.INTER_AREA)
    a=cv2.imread(PS+n+'.png',-1).astype(np.uint16); return np.dstack([(a[...,2::-1]*a[...,3:]+127)//255,a[...,3:]]).astype(np.uint8)
def lapis(n,M):
    kt=INFO[n]['kotak']; sk=math.hypot(M[0,0],M[1,0]); a=datar(n,0); z=a.shape[1]/kt[2]; lv=max(0,int(math.floor(math.log2(max(z/sk,1e-3))+.25))); lv=min(lv,4); a=datar(n,lv); return cv2.warpAffine(a,(M@Tm(kt[0],kt[1])@Sm(kt[2]/a.shape[1],kt[3]/a.shape[0]))[:2],(W,H),flags=cv2.INTER_LINEAR)
def tempel(I,L,cahaya=1.,topeng=None):
    r=np.where(L[...,3].any(1))[0]
    if not len(r): return I
    q=np.s_[r[0]:r[-1]+1]; l=L[q].astype(f32)/255; l=l if topeng is None else l*topeng[q][...,None]; c=cahaya if np.isscalar(cahaya) or cahaya.ndim==1 else cahaya[q]; I[q]=I[q]*(1-l[...,3:])+l[...,:3]*c; return I
def bayang_lembar(I,L,dx,dy,bl,ku):   # bayangan lembut dari lembar yang sama
    a=cv2.resize(L[...,3],(W//4,H//4),interpolation=cv2.INTER_AREA).astype(f32)/255; a=cv2.warpAffine(a,A([1,0,dx/4],[0,1,dy/4]),(W//4,H//4),borderMode=cv2.BORDER_REPLICATE); a=cv2.GaussianBlur(a,(0,0),max(.6,bl/4)); I*=1-ku*cv2.resize(a,(W,H),interpolation=cv2.INTER_LINEAR)[...,None]; return I
class Jalur:   # jalur ujung tangan dan daerah yang sudah dilewati, 2 titik per satuan
    def __init__(s,P,lb,tb,angkat=0,sk=2.):
        T_=0.; Q=[]
        for q in P: q=np.array(q,float); d=np.r_[0,np.hypot(*np.diff(q,axis=0).T)]; c=(T_+angkat if Q else 0.)+np.cumsum(d); Q.append(np.c_[c,q]); T_=c[-1]
        s.P=np.concatenate(Q); s.P[:,0]/=T_; s.sk=sk; m=np.full((int(lb[1]*sk),int(lb[0]*sk)),9.,f32)
        for c,x,y in s.P[::-1]: cv2.circle(m,(int(x*sk),int(y*sk)),int(tb*sk),float(c),-1)
        s.m=m
    def ujung(s,p): return float(np.interp(p,s.P[:,0],s.P[:,1])),float(np.interp(p,s.P[:,0],s.P[:,2]))
    def topeng(s,p,M,bl=0.): a=((s.m<=p)&(p>0)).astype(f32); a=cv2.GaussianBlur(a,(0,0),bl) if bl else a; return cv2.warpAffine(a,(M@Sm(1/s.sk))[:2],(W,H),flags=cv2.INTER_LINEAR)
# ---------------- kabut, daun, bara
def _derau(seed,h=256,w=512,pk=1.55):
    r=np.random.default_rng(seed); F=np.fft.fft2(r.normal(size=(h,w))); R=np.hypot(np.fft.fftfreq(w)[None]*w,np.fft.fftfreq(h)[:,None]*h*1.6); R[0,0]=1; F=F/R**pk; F[0,0]=0; z=np.fft.ifft2(F).real; z=z/z.std(); return np.clip(.5+z*.21,0,1).astype(f32)
DR=[_derau(s) for s in(3,8,15)]; X4,Y4=XX[::4,::4][:,:],YY[::4,::4][:,:]
def uap(t,i,v,sk,cx=0.,cy=0.): return cv2.remap(DR[i],((X4+cx)*sk+t*v)%512,((Y4+cy)*sk*1.9+t*v*.13+i*60)%256,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
def kabuti(I,k,w): return I*(1-(q:=cv2.resize(np.clip(k,0,1).astype(f32),(W,H),interpolation=cv2.INTER_LINEAR)[...,None]))+A(*w)*q
RG=np.random.default_rng(12); DN=[(RG.uniform(-2.6,5.),RG.uniform(3.6,8.5),RG.uniform(13.,16.),RG.uniform(0,9),RG.uniform(.55,.95),RG.random()) for _ in range(15)]
def daun_layar(I,x,y,r,a,b,w,bl=0.):   # satu daun yang berputar
    u=np.linspace(0,2*np.pi,14); px=np.cos(u)*r; py=np.sin(u)*r*.46*b*(1-.35*np.cos(u)); c,s_=math.cos(a),math.sin(a); P=np.c_[x+px*c-py*s_,y+px*s_+py*c]; x0,y0=np.floor(P.min(0)-3-3*bl).astype(int); x1,y1=np.ceil(P.max(0)+4+3*bl).astype(int); x0,y0,x1,y1=max(x0,0),max(y0,0),min(x1,W),min(y1,H)
    if x1-x0<2 or y1-y0<2: return
    m=np.zeros((y1-y0,x1-x0),f32); cv2.fillPoly(m,[np.round((P-[x0,y0])*16).astype(np.int32)],1.,cv2.LINE_AA,4); m=np.clip(m,0,1); m=cv2.GaussianBlur(m,(0,0),bl) if bl else m; I[y0:y1,x0:x1]=I[y0:y1,x0:x1]*(1-m[...,None])+A(*w)*m[...,None]
def daun_jatuh(I,S,t,tebal=1.):
    for x,z,y,f0,v,c in DN:
        u=(t+f0)%9.; zz=z-v*u
        if zz<.35: continue
        sx,sy,p=S.titik(x-.32*u+.42*math.sin(u*1.7+f0),y,zz); w=(A(.42,.27,.13)*c+A(.36,.38,.17)*(1-c))*(1-.30)+A(.93,.86,.82)*.30; daun_layar(I,sx,sy,.12*p,u*2.1+f0,.35+.65*abs(math.sin(u*2.6+f0)),w*tebal)
def matahari(I,x,y,ku,r=420.):
    d=np.hypot(X4-x,(Y4-y)*1.1); I+=cv2.resize((np.exp(-d/r)*.55+np.exp(-(d/(r*.32))**2)*.65).astype(f32),(W,H),interpolation=cv2.INTER_LINEAR)[...,None]*A(1.,.78,.50)*ku; return I
SX,SY,SZ=-1.0,10.6,.283   # tempat Semeru Kecil duduk
def titik_langit(S,u,v): return (u-S.cx)*S.zm+W/2,(v-S.cy)*S.zm+H/2
def dunia_dari(S,u,v,y): n=math.radians(S.naik); r=(S.vc-v)/g.FL; z=(r*y*math.cos(n)+y*math.sin(n))/(math.cos(n)-r*math.sin(n)); return (u-S.uc)/g.FL*(y*math.cos(n)+z*math.sin(n))+S.p[0],y+S.p[1],z+S.p[2]
def kabur(I,bl):   # latar di luar fokus
    if bl<.4: return I
    k=2 if bl<8 else 4; return cv2.resize(cv2.GaussianBlur(cv2.resize(I,(W//k,H//k),interpolation=cv2.INTER_AREA),(0,0),bl/k),(W,H),interpolation=cv2.INTER_CUBIC)
def geser(I,z,dx=0.,dy=0.): return cv2.warpAffine(I,A([z,0,W/2*(1-z)+dx],[0,z,H/2*(1-z)+dy]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
@functools.lru_cache(maxsize=4)
def latar_kabur(n,cx,cy,zm,bl):
    S=tempat(n); S.kamera(cx,cy,zm); I=S.lapis(0,0,0)[...,:3].astype(f32)/255
    for i in range(1,S.n-1): I=tumpuk(I,S.lapis(i,0,0))
    return kabur(I,bl)
def serpih(I,x,y,v,n,seed,s=1.,w=ARANG_,jauh=(8,62)):   # butiran arang yang terlempar lalu diam, v: detik sejak mulai
    if v<0: return I
    r=np.random.default_rng(seed)
    for _ in range(n):
        an=r.uniform(0,6.28); d=r.uniform(*jauh)*(1-math.exp(-v*9))*s; b=max(1.,r.uniform(1.4,4.6)*s); xx,yy=x+math.cos(an)*d*1.25,y+math.sin(an)*d; q=((np.array([[-1,-.5],[.3,-1],[1,.1],[.1,.9]])*b@np.array([[math.cos(an),math.sin(an)],[-math.sin(an),math.cos(an)]])+[xx,yy])*16).round().astype(np.int32); cv2.fillPoly(I,[q],w,cv2.LINE_AA,4)
    return I
def kepul(I,x,y,v,lama,w,ku,n=9,lb=40.,naik=30.,seed=1):   # kepulan debu lembut
    if not 0<v<lama: return I
    r=np.random.default_rng(seed); K=np.zeros(X4.shape,f32); u=v/lama
    for i in range(n): an=r.uniform(0,6.28); d=lb*r.uniform(.3,1.5)*(1-math.exp(-v*5)); R=lb*(.35+.8*u)*r.uniform(.6,1.2); K+=np.exp(-(((X4-x-math.cos(an)*d)/R)**2+((Y4-y-math.sin(an)*d*.6+naik*u)/(R*.8))**2))
    return kabuti(I,np.clip(K*ku*(1-u)**1.5,0,.8),w)
# ---------------- 1. Jembatan dari adegan 5: gambar keluarganya selesai, arangnya patah
@functools.lru_cache(maxsize=1)
def tanah_(): a=cv2.imread(SINI+'/lapisan/tanah.png')[...,::-1].copy(); return cv2.GaussianBlur(a,(0,0),1.4)
def halaman_buku(t,K,z=.92):
    I=cv2.warpAffine(tanah_(),(K@Tm(750,480)@Sm(z)@Tm(-1120,-630))[:2],(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(f32)/255; L=.97+.05*np.exp(-(((XX-420)/900)**2+((YY-180)/620)**2)); L=(L[...,None]*A(.96,.935,.90)).astype(f32); P=lapis('s6_buku',K); bayang_lembar(I,P,16,20,15,.55); return tempel(I,P,L),L
def _garis(P,s=2.): P=np.array(P,float); n=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; q=np.arange(0,n[-1],s); return np.c_[np.interp(q,n,P[:,0]),np.interp(q,n,P[:,1])]
_x=np.linspace(842,1262,40); TANAH_B=_garis(np.c_[_x,792+5*np.sin(_x*.021)+2*np.sin(_x*.07)])   # garis tanah di bawah kaki keempat orang, nggak pernah selesai
def coret(I,K,P,tebal,al=.95):
    if len(P)<2: return I
    q=np.array([ke(K,x,y) for x,y in P]); m=np.zeros((H,W),np.uint8); cv2.polylines(m,[(q*16).round().astype(np.int32)],False,255,max(1,int(round(tebal*math.hypot(K[0,0],K[1,0])))),cv2.LINE_AA,4); m=m[...,None].astype(f32)/255*al; return I*(1-m)+A(*ARANG_)*m
def arang_patah(t):
    a=t/C1; e=halus(a); s=1.62+.10*e; K=Tm(W/2,H/2)@Rm(math.radians(-2.6+.8*a))@Sm(s)@Tm(-(1000+14*e),-(640+8*e)); I,L=halaman_buku(t,K); I=tempel(I,lapis('s6_lukisan_lama',K),L*.98)
    p=float(np.clip((t-.10)/(PATAH-.10),0,1)); n=int(len(TANAH_B)*.62*p); I=coret(I,K,TANAH_B[:n],13); x,y=TANAH_B[max(n-1,0)]; x,y=ke(K,x,y); v=t-PATAH; go=0<p<1
    if v>=0:   # patah: tiga pecahan dan butirannya tinggal di kertas
        hr=1-math.exp(-v*8); I=serpih(I,x,y,v,26,4,1.35)
        for i,(dx,dy,r) in enumerate(((-74,-30,80),(52,-58,-120),(86,34,200))): P=lapis(f's6_arang_p{i}',Tm(x+dx*hr*1.2,y+dy*hr*1.2-90*max(0,v*(.30-v))*4)@Rm(math.radians(r*hr))@Sm(1.7)); bayang_lembar(I,P,5,7,5,.35); I=tempel(I,P,L)
    sk=0 if v<0 else math.exp(-v*11)*math.sin(v*46); kl=float(ss(PATAH+.42,PATAH+.95,t)); M=Tm(x+10*sk+150*kl,y+16*(v>=0)*(1-math.exp(-max(v,0)*14))+9*sk+110*kl)@Rm(math.radians(-6+2.2*math.sin(t*9)*go))@Sm(1.36*(1+.05*kl)); P=lapis('s6_tangan',M); bayang_lembar(I,P,18+22*kl,26+30*kl,14,.42)
    if v<0: Q=lapis('s6_arang',M); bayang_lembar(I,Q,8,12,6,.35); I=tempel(I,Q,L)
    I=tempel(I,P,L); I=kepul(I,x,y,v,.8,(.40,.37,.36),.40,8,46,10); f.debu(I,t,.35); return kelabu(I,.08)
# ---------------- 2. Dahan tempat dia dulu berpegangan, lalu Semeru Kecil di bawahnya
def bingkai_lebar(S,gs,zm,e,A0,layar,q=None):   # e 0: titik A0 di tengah, 1: Semeru di titik layar yang diminta
    S.kamera(0,0,1.,gs); u,v,_=S.titik(SX,SY,SZ); u-=W/2; v-=H/2; q=e if q is None else q; cx,cy=ln(A0[0],u-(layar[0]-W/2)/zm,q),ln(A0[1],v-(layar[1]-H/2)/zm,e); S.kamera(cx,min(max(cy,H/2/zm+2),S.h-H/2/zm-2),zm,gs)
@functools.lru_cache(maxsize=1)
def ingat_():   # ingatan digambar sebagai garis arang, bukan tokoh berwarna
    a=cv2.imread(PS+'s6_ingat.png',-1).astype(f32)/255; g_=a[...,:3].mean(2); al=a[...,3]*(1-ss(.20,.42,g_)); o=np.dstack([np.full(al.shape+(3,),1.,f32)*A(*ARANG_)*al[...,None],al]).astype(f32); return cv2.resize(o,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
def ingatan(I,M,masuk,pergi,t):
    if masuk<=0 or pergi>=1: return I
    L=ingat_(); h,w=L.shape[:2]; kt=INFO['s6_ingat']['kotak']; Y,X=np.mgrid[0:h,0:w].astype(f32); n=cv2.resize(DR[0],(w,h),interpolation=cv2.INTER_CUBIC); m=ss(0,.10,masuk*1.35-(1-Y/h)*.95-(n-.5)*.35+.0)
    if pergi>0: th=pergi*1.35-(X/w)*.55-(1-Y/h)*.25-(n-.5)*.5; m=m*(1-ss(0,.22,th)); d=np.clip(th+.16,0,1)*130; L=cv2.remap(L,(X-d*(1+.6*n)).astype(f32),(Y+d*.45*n*2).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
    L=L*m[...,None]*.86; P=cv2.warpAffine(L,(M@Tm(kt[0],kt[1])@Sm(kt[2]/w,kt[3]/h))[:2],(W,H),flags=cv2.INTER_LINEAR); return I*(1-P[...,3:])+P[...,:3]
DHN=(1452,842)   # titik di dahan paling bawah, dalam piksel gambar 'lebar'
def dahan(t):
    S=tempat('lebar'); u=t-C1; a=u/(C2-C1); e=halus((t-3.42)/(C2+.32-3.42)); zm=math.exp(ln(math.log(1.92+.05*u),math.log(1.56),e)); gs=(.10*a+.20*e,.45*e,-.02*e); bingkai_lebar(S,gs,zm,e,(1470,812),(860,800)); w=(.93,.87,.84)
    I=S.lapis(0,t,.8)[...,:3].astype(f32)/255; I=matahari(I,*titik_langit(S,925,985),.30,520.); I=kabuti(I,np.clip(uap(t,0,6,.10,S.cx*.2)*1.4-.45,0,1)*.40,w); I=tumpuk(I,S.lapis(1,t,1.1)); xb,yb,pb=S.titik(*dunia_dari(S,DHN[0],DHN[1],15.5)); M=Tm(xb,yb+5*math.sin(t*1.7))@Rm(math.radians(-9+1.2*math.sin(t*1.4)))@Sm(pb*SMR*1.10)@Tm(-600,-985); I=ingatan(I,M,(t-2.08)/.75,(t-3.35)/1.0,t)
    _,yk,pk=S.titik(1.6,15.5,.2); lb=np.exp(-np.clip((yk-Y4)/(1.5*pk),0,9)**1.4); I=kabuti(I,lb*np.clip(uap(t,1,9,.13,S.cx*.4)*1.5-.50,0,1)*.45,w); daun_jatuh(I,S,t+3,1.05)
    for f0,dx in((0.,0.),(.55,150.)):   # daun dari dahan itu, kamera mengikutinya turun
        v=t-3.0-f0
        if v>0: X_,Y_,Z_=dunia_dari(S,DHN[0]-90+dx,DHN[1]+30,15.0); sx,sy,p=S.titik(X_-.35*v+.35*math.sin(v*3.2),Y_-.9*v,Z_-1.25*v-.35*v*v); daun_layar(I,sx,sy,.17*p,v*2.6,.35+.65*abs(math.sin(v*3.4)),(.55,.36,.16))
    I=tumpuk(I,S.lapis(2,t)); x,y,p=S.titik(SX,SY,SZ); I=raut(I,diri(x,y,p),t,0.,0.,((1,PAGI),),.5); I=tumpuk(I,S.lapis(3,t)); f.debu(I,t,.5); return kelabu(I,.14)
# ---------------- 3. Meraut: tiap serutan membuka kayu di balik kulitnya
def _log(X,Y): c,s=math.cos(math.radians(-7)),math.sin(math.radians(-7)); x,y=X-520,Y-1190; return (x*c+y*s)/1.12,(-x*s+y*c)/1.12
def raut(I,M,t,p,u,cahaya,ku=1.,kepala='s6_uk_bawah',ayun=0.):
    """p 0..1: bagian yang sudah halus dari kanan ke kiri, u 0..1: gerak pisau"""
    x,y=ke(M,600,KAKI); sk=M[0,0]; bayang(I,x-20*sk,y,560*sk,.42,1); B=napas(M,t)@putar(ayun,600,KAKI); I=pasang(I,'s6_r_badan',B,cahaya); bt=760-1560*p
    def buka(X,Y): lx,ly=_log(X,Y); return ss(-9,9,lx-(bt+16*np.sin(ly*.19)+11*np.sin(ly*.43+p*40)))
    Q=B@putar(.5*ayun,520,1190)
    if p<1: I=pasang(I,'s6_r_kulit',Q,cahaya,topeng=(lambda X,Y:1-buka(X,Y)) if p>0 else None)
    if p>0: I=pasang(I,'s6_r_jadi',Q,cahaya,topeng=buka)
    I=pasang(I,'s6_r_l',B,cahaya); I=pasang(I,f's6_r_p_{int(round(u*10))}',B,cahaya); return pasang(I,kepala,B@Tm(0,175)@putar(1.5*ayun+.5*math.sin(t*1.3),600,740),cahaya,(t,ku,0),(.10,700))
def gerak_raut(t):   # maju pisau 0..1 dan bagian yang sudah halus
    u=p=0.
    for i,r in enumerate(RAUT):
        v=t-r; mj=halus(v/.24); mn=halus((v-.27)/.22); u=max(u,mj*(1-mn)); p+=mj/len(RAUT)
    return u,p
TATAL=[(r+.10+.05*j,i*7+j) for i,r in enumerate(RAUT) for j in range(4)]
def meraut(t):
    S=tempat('dekat'); u=t-C2; a=u/(C3-C2); zm=1.14+.12*halus(a); gs=(.05+.16*a,.12*a,0); S.kamera(0,0,1.,gs); x,y,_=S.titik(SX,SY,SZ); S.kamera(x-W/2-(990-W/2)/zm,min(y-H/2-(936-H/2)/zm,S.h-H/2/zm-2),zm,gs); w=(.93,.87,.84); c=((.30,PAGI),(.70,CERAH))
    I=S.lapis(0,t,.8)[...,:3].astype(f32)/255; I=matahari(I,*titik_langit(S,684,675),.28,480.); I=kabuti(I,np.clip(uap(t,0,7,.09)*1.4-.45,0,1)*.42,w); I=tumpuk(I,S.lapis(1,t)); I=kabuti(I,np.clip(uap(t,1,13,.10)*1.5-.52,0,1)*.38*np.exp(-((Y4-560)/260)**2),w); I=tumpuk(I,S.lapis(2,t)); x,y,p=S.titik(SX,SY,SZ); I=kelabu(I,.13); M=diri(x,y,p); q,h=gerak_raut(t); sk=M[0,0]
    r=np.random.default_rng(6); belakang=[]; depan=[]
    for t0,s in TATAL:   # tatal kayu melengkung, terbang lalu tinggal di tanah
        rx,ry,rp,rr=r.uniform(-1,1),r.uniform(0,1),r.uniform(.8,1.25),r.uniform(-260,260); v=t-t0
        if v<0: continue
        jt=.62+.16*ry; vv=min(v,jt); X0=910+(210+200*rx)*vv/jt; Y0=1110-(470+130*ry)*vv+((1384+34*ry-60-1110+(470+130*ry)*jt)/jt**2)*vv*vv; (depan if ry>.35 else belakang).append((s%3,Tm(*ke(M,X0,Y0))@Rm(math.radians(rr*vv/jt))@Sm(sk*1.05*rp)))
    for s,Q in belakang: I=pasang(I,f's6_serut_{s}',Q,c)
    I=raut(I,M,t,h,q,c,1.05,'s6_uk_bawah_kedip' if kedip(t,5.32,7.28) else 's6_uk_bawah',1.6*q)
    for s,Q in depan: I=pasang(I,f's6_serut_{s}',Q,c)
    I=tumpuk(I,S.lapis(3,t)); daun_layar(I,1830-300*u,150+210*u+36*math.sin(u*4),19,u*4,.4+.6*abs(math.sin(u*3)),(.42,.31,.17),1.2); f.debu(I,t,.6); return I
# ---------------- 4. Arang hutannya jadi ujung pensil
def ujung_arang(t):
    S=tempat('dekat'); u=t-C3; a=u/(C4-C3); e=halus(a*.8+.1); zm=1.42+.34*e; gs=(.16+.10*a,.16+.10*a,0); S.kamera(0,0,1.,gs); x,y,_=S.titik(SX,SY,SZ); S.kamera(x-W/2-(ln(860,730,e)-W/2)/zm,min(y-H/2-(ln(1085,1240,e)-H/2)/zm,S.h-H/2/zm-2),zm,gs); w=(.93,.87,.84); c=((.25,PAGI),(.75,CERAH)); cx,cy=S.cx,S.cy
    I=S.lapis(0,t,.8)[...,:3].astype(f32)/255; I=matahari(I,*titik_langit(S,684,675),.30,520.); I=tumpuk(I,S.lapis(1,t)); I=kabur(I,2.6+1.6*e); I=kabuti(I,np.clip(uap(t,1,13,.09)*1.5-.50,0,1)*.42*np.exp(-((Y4-600)/320)**2),w); I=tumpuk(I,kabur(S.lapis(2,t),1.6)); I=kelabu(I,.10); X_,_,_=S.titik(SX,SY,SZ); y=ln(1085,1240,e); p=g.FL/4.3*zm*1.0; M=diri(X_,y,p); sk=M[0,0]; bayang(I,X_,y,.52*p,.45,1)
    m=halus((t-8.62)/(KLIK-8.62))**1.4; v=t-KLIK; gt=math.exp(-max(v,0)*13)*math.sin(max(v,0)*52)*(v>0); i=int(round(16*m)) if v<.18 else 16+int(round(8*halus((v-.18)/.40))); kp='s6_uk_kedip' if kedip(t,8.05) else 's6_uk_lihat' if t<KLIK+.24 else 's6_uk_senyum_kedip' if kedip(t,10.32) else 's6_uk_senyum'
    B=napas(M,t)@putar(.8*gt-.7*(1-m),600,KAKI); Q=B@putar(1.1*gt+.35*math.sin(t*1.6)*(v<0),760,690); I=pasang(I,'s6_u_batang',Q,c); I=pasang(I,'s6_u_badan',B,c); I=pasang(I,'s6_u_l',B,c); kep=B@putar(.6*math.sin(t*1.3)-1.2*(1-m)+1.6*gt,600,760)
    hd=1-min(i/16,1); ay=putar(3.*math.sin(t*2.1)*(1-m)*(v<0),720,820)   # tangannya bergoyang sedikit waktu menimbang arang
    I=pasang(I,kp,kep,c,(t,1.05,0),(.08,700)); I=pasang(I,'s6_u_arang',Q@ay@Tm(84*hd,136*hd)@putar(28*hd,1070,522),c); I=pasang(I,f's6_u_r_{i}',Q@ay,c); tx,ty=ke(Q,1040,538); I=serpih(I,tx,ty+30*max(v,0)**2*sk,v,14 if v<.9 else 0,8,sk*1.2,ARANG_,(20,120)); I=kepul(I,tx,ty,v,.9,(.42,.39,.38),.55,9,58*sk,26)
    if 0<v<.42:   # kilat kecil di sambungan
        L_=np.zeros((H,W),np.uint8)
        for i in range(7): an=math.radians(-160+i*34); r0,r1=(70+230*halus(v/.42))*sk,(120+330*halus(v/.30))*sk; cv2.line(L_,(int(tx+math.cos(an)*r0),int(ty+math.sin(an)*r0)),(int(tx+math.cos(an)*r1),int(ty+math.sin(an)*r1)),255,max(2,int(9*sk*(1-v/.42))+1),cv2.LINE_AA)
        q=L_[...,None].astype(f32)/255*(1-v/.42); I=I*(1-q)+A(1.,.95,.82)*q
    f.debu(I,t,.6); return I
# ---------------- 5. Menyusuri pensil sampai penghapusnya yang masih bersih
def penghapus(t):
    u=t-C4; a=u/(C5-C4); e=halus(u/1.05); s=2.05+.16*e+.05*a; cx=ln(330,2330,e)+26*a; I=geser(latar_kabur('dekat',1250,520,1.5,26.),1.12+.02*a,90-180*e-30*a,20).copy(); I=matahari(I,420,240,.22); I=kabuti(I,np.clip(uap(t,0,16,.07)*1.5-.45,0,1)*.45,(.94,.88,.84)); I=kelabu(I,.08)
    K=Tm(W/2,H/2+34+4*math.sin(t*1.5))@Rm(math.radians(-6+1.6*a))@Sm(s)@Tm(-cx,-102); laju=abs(halus((u+.03)/1.05)-halus((u-.03)/1.05))*2000*s*.5   # jejak gerak
    P=lapis('s6_pensil_dekat',K)
    if laju>14: n=13; P=(sum(lapis('s6_pensil_dekat',Tm(laju*(i/(n-1)-.5)*.62,0)@K).astype(f32) for i in range(n))/n+.5).astype(np.uint8)
    bl=lapis_y(K); I=tempel(I,P,bl)
    x,y=ke(K,2462,80); kl=math.exp(-((t-11.62)/.16)**2)   # kilau
    if kl>.02:
        d=np.hypot((X4-x),(Y4-y)); q=np.exp(-(d/90)**2)*.5+np.exp(-np.abs(X4-x)/70-np.abs(Y4-y)/5)*.9+np.exp(-np.abs(Y4-y)/70-np.abs(X4-x)/5)*.9; I+=cv2.resize((q*kl).astype(f32),(W,H),interpolation=cv2.INTER_LINEAR)[...,None]*A(1.,.95,.85)
    v=t-(DAUN-.95); 
    if v>0:   # daun hinggap di penghapus, lalu diam
        q=min(v/.95,1); xx,yy=ke(K,2440,2); h=(1-q); X_=xx-330*h+120*math.sin(q*9)*h; Y_=yy-620*h**1.25; ang=-.10+3.4*h+.05*math.sin(t*4)*(q>=1); b=ln(.80,.35,abs(math.sin(q*8))*h) if q<1 else .80; daun_layar(I,X_+5,Y_+9,86,ang,b,(.16,.09,.05)); daun_layar(I,X_,Y_,82,ang,b,(.62,.40,.17)); cv2.line(I,tuple(int(k) for k in(X_-62*math.cos(ang),Y_-62*math.sin(ang))),tuple(int(k) for k in(X_+104*math.cos(ang),Y_+104*math.sin(ang))),(.20,.11,.06),4,cv2.LINE_AA)
    f.debu(I,t,.7); return I
def lapis_y(K):   # cahaya di batang bulat: atas terang, bawah gelap
    M=np.linalg.inv(K); v=(M[1,0]*XX+M[1,1]*YY+M[1,2]); return (1.0+.12*np.exp(-((v-58)/34)**2)-.26*ss(104,190,v))[...,None]*A(1.,.965,.92)
# ---------------- 6. Dia menggambar dirinya tersenyum. Pensilnya nggak setuju
MK=Jalur([_garis(q,3.) for q in INFO['goresan']],(1500,960),10,46); MX,MY=1096,566; _q=np.linspace(0,1,30); SY_=_garis(np.c_[(1-_q)**2*(MX-50)+2*_q*(1-_q)*MX+_q**2*(MX+50),(1-_q)**2*(MY+82)+2*_q*(1-_q)*(MY+126)+_q**2*(MY+82)]); SJ=Jalur([SY_],(1500,960),16)
def muka_buku(t):
    u=t-C5; a=u/(C6-C5); e=halus((t-15.9)/1.1); s=1.42+.05*a+.62*e; q=ln(np.array([1010.,500.]),np.array([1090.,585.]),e); K=Tm(W/2,H/2)@Rm(math.radians(2.4-1.8*a))@Sm(s)@Tm(-q[0],-q[1]); I,L=halaman_buku(t,K)
    p=float(np.clip((t-G1)/(G2-G1),0,1)); I=tempel(I,lapis('s6_muka_garis',K),L,MK.topeng(p,K)*.95) if p<1 else tempel(I,lapis('s6_muka_garis',K),L)
    m=float(np.clip((t-S1)/(S2-S1),0,1)); v=t-LURUS; i=0
    if v>0: z=1-math.exp(-v*8.)*math.cos(v*21.); i=int(np.clip(round(z*12),0,15))   # turun, kebablasan sedikit, lalu datar
    gt=(math.exp(-max(v,0)*9)*math.sin(max(v,0)*55)*5 if v>0 else 1.6*math.sin(t*70)*ss(LURUS-.22,LURUS,t)); Q=K@Tm(gt,0)
    if m>0: I=tempel(I,lapis(f's6_sy_{i}',Q),L,SJ.topeng(m,K)*.95) if m<1 else tempel(I,lapis(f's6_sy_{i}',Q),L)
    if v>0: x,y=ke(K,MX,MY+88); I=serpih(I,x,y+30,v,16,12,1.5,ARANG_,(40,120))
    ms=float(ss(C5-.25,G1,t)); n=float(ss(G2,S1,t)); kl=halus((t-LEPAS)/.62); x0,y0=MK.ujung(p); x1,y1=SJ.ujung(m); x,y=(x0,y0) if t<G2 else (ln(x0,x1,n),ln(y0,y1,n)-26*math.sin(math.pi*n)) if t<S1 else (x1,y1); gr=(G1<t<G2)or(S1<t<S2); x,y=ke(K,x,y); x+=300*(1-ms)+900*kl; y+=200*(1-ms)+560*kl; tg=(1-ms)*.05+kl*.10
    if kl<1: P=lapis('s6_pensil_gores',Tm(x,y)@Rm(math.radians(1.5*math.sin(t*17)*gr+4*kl))@Sm(.92*(1+tg))); bayang_lembar(I,P,20+tg*500,30+tg*700,16+tg*120,.42); I=tempel(I,P,np.clip(L*1.02,0,1.05))
    f.debu(I,t,.35); return kelabu(I,.05)
# ---------------- 7. Muka datar yang sama
def muka_datar(t):
    u=t-C6; a=u/(C7-C6); I=geser(latar_kabur('dekat',1330,640,1.35,15.),1.06+.03*a,-10-16*a).copy(); I=matahari(I,330,330,.14); I=kabuti(I,np.clip(uap(t,0,14,.075)*1.5-.42,0,1)*.50,(.93,.88,.85)); I=kelabu(I,.10); s=1.20+.05*a; n=halus((t-17.86)/.20)*(1-halus((t-18.34)/.16)); kd=kedip(t,17.62); kp='s6_uk_bawah' if .3<n else 's6_uk_depan_kedip' if kd else 's6_uk_depan'; c=((.4,PAGI),(.6,CERAH)); M=Tm(960,652+10*math.sin(math.pi*n)*.5)@Sm(s)@Tm(-600,-742)
    B=napas(M,t*1.0); I=pasang(I,'s6_u_badan',B,c); I=pasang(I,'s6_pensil',B@Tm(922,-100),c); I=pasang(I,'s6_b_r',B,c); I=pasang(I,'s6_b_l_0',B,c); I=pasang(I,kp,B@putar(2.4*n+.5*math.sin(t*1.3),600,915),c,(t,1.1,0),(.07,700))
    f.debu(I,t,.5); return I
# ---------------- 8. Kanvas kosong. Ada yang bergerak di balik kertasnya
def _kuda4():   # kuda-kuda dan kanvas dari film.py kuda(), dicetak 5 kali lebih besar supaya tajam dari dekat
    z=5; r=np.random.default_rng(3); s=ca.ImageSurface(ca.FORMAT_ARGB32,760*z,760*z); c=ca.Context(s); c.scale(z,z); c.set_line_join(ca.LINE_JOIN_ROUND); c.set_line_cap(ca.LINE_CAP_ROUND); ink=(.10,.095,.09)
    def pl(p,k,lw=9):
        o=[]
        for (a,b),(d,e) in zip(p,p[1:]+p[:1]): m=max(2,int(math.hypot(d-a,e-b)/14)); o+=[(a+(d-a)*i/m+r.normal(0,.9),b+(e-b)*i/m+r.normal(0,.9)) for i in range(m)]
        c.move_to(*o[0]); [c.line_to(*i) for i in o]; c.close_path(); c.set_source_rgb(*k); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    kay=(.55,.31,.17); pl([(362,20),(392,20),(398,600),(368,600)],(.42,.23,.13)); pl([(150,380),(182,384),(110,742),(76,738)],kay); pl([(580,384),(612,380),(690,738),(656,742)],kay); pl([(60,70),(700,58),(708,452),(66,466)],(.80,.45,.20),11); pl([(88,98),(673,87),(680,426),(94,438)],(.99,.96,.89),7); pl([(84,452),(690,440),(696,474),(88,488)],kay); pl([(335,34),(428,32),(430,84),(338,86)],(.30,.17,.52),8)
    a=np.frombuffer(bytes(s.get_data()),np.uint8).reshape(760*z,760*z,4); return np.dstack([a[...,2],a[...,1],a[...,0],a[...,3]]).copy()
INFO['kuda']=dict(kotak=[0,0,760,760]); BUAT['kuda']=_kuda4; KDM=2.05e-3   # meter per satuan kuda-kuda: kanvas setinggi 1.5 m
_r=np.linspace(0,1,90); RAHASIA=_garis(np.c_[372+215*_r+10*np.sin(_r*9),300-26*np.sin(_r*4.2)-92*_r**1.6+7*np.sin(_r*17)],1.)
def timbul(I,K,q,ku):   # garis yang tersembunyi di balik kertas: cuma timbul, belum berwarna
    if q<=0: return I
    n=max(2,int(len(RAHASIA)*q)); P=np.array([ke(K,x,y) for x,y in RAHASIA[:n]]); s=math.hypot(K[0,0],K[1,0]); m=np.zeros((H//2,W//2),np.uint8); lb=7.5*s/2; cv2.polylines(m,[(P*8).round().astype(np.int32)],False,255,max(1,int(lb)),cv2.LINE_AA,4); h=cv2.GaussianBlur(m.astype(f32)/255,(0,0),max(1.,lb*.42)); gx=cv2.Sobel(h,-1,1,0,ksize=3); gy=cv2.Sobel(h,-1,0,1,ksize=3); d=(gx*.55+gy*.83)*lb*.36; b=np.clip(d,-1,1)*ku; b=cv2.resize(b,(W,H),interpolation=cv2.INTER_LINEAR)[...,None]; I*=1+np.maximum(b,0)*.10+np.minimum(b,0)*.34; return I
def kanvas(t):
    S=tempat('dekat'); u=t-C7; a=u/(C8-C7); e=halus((t-19.25)/(22.75-19.25)); e=.86*e+.14*ss(0,1,a); zm=math.exp(ln(math.log(1.08),math.log(2.30),e)+.13*max(0,t-22.3)/1.6); tz=1.55*e; gs=(.10+.28*e,tz,.08*e); KX,KY,KZ=-.42,9.9,.283; S.kamera(0,0,1.,gs); x,y,p=S.titik(KX,KY,KZ); sk=p*zm*KDM; w=(.93,.88,.85)
    # titik tengah kanvas (384,262) dibawa ke tengah layar
    cu,cv_=x+(384-384)*p*KDM,y+(262-740)*p*KDM; tx,ty=ln(1235,950,min(1,e*1.15)),ln(500,520,e); S.kamera(cu-W/2-(tx-W/2)/zm,min(cv_-H/2-(ty-H/2)/zm,S.h-H/2/zm-3),zm,gs); bl=9*ss(.35,1.,e)
    I=S.lapis(0,t,.8)[...,:3].astype(f32)/255; I=matahari(I,*titik_langit(S,684,675),.26*(1-.5*e),480.); I=kabuti(I,np.clip(uap(t,0,9,.09)*1.4-.40,0,1)*.50,w); I=tumpuk(I,S.lapis(1,t)); tb=ss(18.6,21.2,t); I=kabuti(I,np.clip(uap(t,1,22,.085)*1.7-.42,0,1)*(.45+.45*tb)*np.exp(-((Y4-560*1.)/330)**2),w); I=tumpuk(I,S.lapis(2,t)); I=kabuti(I,np.clip(uap(t,2,30,.07)*1.6-.55,0,1)*(.25+.40*tb),w); I=kabur(I,bl); I=kelabu(I,.10+.62*ss(20.2,22.6,t))
    x,y,p=S.titik(KX,KY,KZ); bayang(I,x,y,.75*p,.40,1); K=Tm(x,y)@Sm(p*KDM)@Tm(-384,-740); redup=1-.10*ss(20.6,22.8,t); P=lapis('kuda',K); I=tempel(I,P,A(1.,.98,.955)*redup); I=np.minimum(I,1.)*(1-cv2.resize((.085*ss(21.4,22.6,t)*np.clip(uap(t,1,34,.055)*1.9-.55,0,1)).astype(f32),(W,H),interpolation=cv2.INTER_LINEAR)[...,None])   # bayangan awan lewat pelan di kertas
    xs,ys,ps=S.titik(-1.90,9.75,KZ); c=((.35,PAGI),(.65,CERAH))   # Semeru Kecil di samping kanvasnya
    if xs>-900:
        bayang(I,xs,ys,.52*ps,.42,1); B=napas(diri(xs,ys,ps),t); I=pasang(I,'s6_u_badan',B,c); I=pasang(I,'s6_pensil',B@Tm(922,-100),c); I=pasang(I,'s6_b_r',B,c); I=pasang(I,'s6_b_l_0',B,c); kp=B@putar(1.6+.5*math.sin(t*1.3),600,915); I=pasang(I,'s6_m_tutup' if kedip(t,19.35) else 's6_m_biasa',kp,c,(t,1.,0)); I=pasang(I,'s6_topi',kp,c,(t,1.1,0))
    v=t-SENTUH; q=0 if v<.12 else float(np.clip((v-.12)/2.15,0,1)); q=.55*q+.45*halus(q); I=timbul(I,K,q,1.0*ss(0,.3,v)); sk=p*KDM
    if t>SENTUH-.62 and v<1.35:   # ujung pensil besar masuk, menyentuh, lalu mundur
        m=halus((v+.62)/.58); n=halus((v-.55)/.75); xx,yy=ke(K,*RAHASIA[0]); xx+=-(760*(1-m)+980*n); yy+=520*(1-m)+640*n; P=lapis('s6_pensil_dekat',Tm(xx,yy)@Rm(math.radians(146+5*n))@Sm(1.35*(1+.06*(1-m)+.06*n))@Tm(-8,-108)); bayang_lembar(I,P,26+70*((1-m)+n),36+100*((1-m)+n),18+30*((1-m)+n),.36); I=tempel(I,P,A(1.,.965,.92)*redup)
        if 0<v<.5: r=.5*(1-v/.5); d=np.hypot(X4-xx,Y4-yy); I*=1-cv2.resize((np.exp(-((d-20-420*v)/(10+40*v))**2)*.10*r*2).astype(f32),(W,H),interpolation=cv2.INTER_LINEAR)[...,None]*A(1.5,1.2,.75)   # riak halus di kertas
    I=kelabu(I,.55*ss(21.6,23.0,t)); f.debu(I,t,.5*(1-e)); k=float(ss(C8-.34,C8-.02,t)); return I*(1-k)+A(1.,.985,.95)*k
# ---------------- 9. Sebelas tahun dalam satu gerakan kamera
def hari(t):   # 1 siang, 0 malam: dua malam lewat, lembut
    if t<T1 or t>T2: return 1.
    return float(.5+.5*math.cos(4*math.pi*(t-T1)/(T2-T1)))
MLM1,MLM2=T1+(T2-T1)*.25,T1+(T2-T1)*.75
BNT=np.random.default_rng(9).random((90,3))
def sapu(kiri,kanan,x,lb):   # batang pohon lewat dari kanan ke kiri: di kanannya sudah gambar yang baru
    if x>W+lb: return kiri()
    if x<-lb: return kanan()
    k=int(np.clip(x,0,W)); I=kiri(); I[:,k:]=kanan()[:,k:]; return I
def tumbuh(t):
    u=t-C8; a=u/(C9-C8); lw=float(np.clip((t-T1)/(T2-T1),0,1)); s=hari(t); mlm=1-s; e=halus((t-T1+.25)/(T2+.35-T1)); P=ln(560,626,e)+14*ss(T2,C9,t); sK=P*SMR
    # topi: menutupi mata, didorong, jatuh lagi, lalu kepalanya yang membesar sampai pas
    dr=halus((t-DORONG)/.22); jt=np.clip((t-JATUH)/.13,0,1)**2; v=t-JATUH-.13; pt=(math.exp(-v*11)*abs(math.cos(v*24))*22 if v>0 else 0.); dy=120*(1-dr) if t<JATUH else 112*jt-pt*(v>0); gb=1+.17*halus((t-T1+.05)/(MLM2-T1)); dy=ln(dy,2.,halus((t-T1-.05)/(MLM2-.12-T1)))
    hx=ln(980,960,e)+3*math.sin(t*.9); g0=(.10,.10,0.); zd=1.262; D_=tempat('dekat'); D_.kamera(0,0,1.,g0); x0,y0,_=D_.titik(SX,SY,SZ); c0=(x0-W/2-(980-W/2)/zd,min(y0-H/2-(948-H/2)/zd,D_.h-H/2/zd-3)); D_.kamera(*c0,zd,g0); kakiY=D_.titik(SX,SY,SZ)[1]
    hatA=kakiY-(KAKI-494-dy)*sK; TA=kakiY-(KAKI-494-100)*560*SMR; hy=hatA if t<T1 else ln(TA,430,e); x9=[W*.5-(t-q)*7200 for q in(MLM1,MLM2)]   # letak batang pohon yang lewat; di belakangnya tempat dan umurnya berganti
    def tmp(jl):
        if jl: S=tempat('jalan'); q=t-MLM1; S.kamera(1120+26*q,612-16*q+52*(1-halus(q/1.3)),1.17+.016*q,(-.62+.80*(1-math.exp(-max(q,0)*1.35))+.05*q,.10*q,.10)); return S,(332,560)
        q=max(t-T1+.25,0); D_.kamera(c0[0],c0[1]-50*halus(q/.7),zd,(g0[0]+.75*q*q,g0[1],g0[2])); return D_,(684,675)
    def latar_(jl):
        S,sun=tmp(jl); I=S.lapis(0,t,.8)[...,:3].astype(f32)/255; gl=(lw*2+.0)%1. if 0<lw<1 else None
        if gl is None: I=matahari(I,*titik_langit(S,*sun),.24 if jl else .20,480.)
        else:
            fr=((lw*2+.25)%1.)*2-.5   # -.5..0 terbenam.. ; siang 0..1, malam 1..1.5
            sx=W*(.02+.96*np.clip(fr*1.0,-.2,1.2)); sy=560-430*math.sin(math.pi*np.clip(fr,-.1,1.1)); I=matahari(I,sx,sy,.55*s**.7,360.)
        n_=np.clip(uap(t,0,6+0*lw,.10)*1.4-.42,0,1)*.34; I=kabuti(I,n_*np.exp(-((Y4-500)/300)**2),(.95,.90,.85) if not jl else (.98,.92,.84))
        if 0<lw<1: I=I*(1+.16*(cv2.resize(cv2.remap(DR[2],(X4*.22+lw*900)%512,(Y4*.35)%256,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP),(W,H))-.5)[...,None]*s)   # awan berlari
        I=tumpuk(I,S.lapis(1,t,1.)); I=tumpuk(I,S.lapis(2,t,1.2))
        if S.n>3 and not jl: I=tumpuk(I,S.lapis(3,t))
        if jl: I=tumpuk(I,S.lapis(3,t,1.3))
        I=kabur(I,ln(1.2,3.0,e)); I=kelabu(I,.08*(1-e))
        if mlm>.01: I=I*(1-mlm*(1-A(.17,.22,.40)))+A(.010,.016,.040)*mlm; I=bintang(I,mlm,t)
        return I
    I=sapu(lambda:latar_(False),lambda:latar_(True),x9[0],430)
    ge=(mlm*.96,(.13,.15,.27)); c=((1-e,CERAH),(e,SIANG)); an=1.1+.9*math.sin(math.pi*lw)
    def kecil(J):   # badannya membesar di bawah topi yang tetap
        bayang(J,hx,hy+(KAKI-494-dy)*sK*gb,.52*P,.42,1); Ts=Tm(hx,hy)@Sm(sK)@Tm(-600,-494); B=Tm(hx,hy)@Sm(sK*gb)@Tm(-600,-(494+dy)); kerja=t<T1+.2; dl=halus((t-DORONG+.42)/.26)*(1-halus((t-JATUH+.10)/.20)); an_t=-17*dr*(1-halus((t-JATUH+.10)/.20)); kp='s6_m_tutup' if kedip(t,T1-.02) else 's6_m_atas' if JATUH-.26<t<JATUH+.02 else 's6_m_biasa'; B=napas(B,t); gy=1.5*math.sin(t*1.3)*.4
        J=pasang(J,'s6_u_badan',B,c,gelap=ge); J=pasang(J,'s6_pensil',B@Tm(922,-100),c,gelap=ge); J=pasang(J,'s6_b_r',B,c,gelap=ge); J=pasang(J,kp,B,c,(t,an,0),(.05,700),gelap=ge); J=pasang(J,'s6_topi',Ts@putar(gy,600,494),c,(t,an,0),gelap=ge); J=pasang(J,f's6_b_l_{int(round(dl*10))}',B@putar(-an_t*.9,480,820),c,gelap=ge); return J
    def besar(K_):
        M=Tm(hx,hy)@Sm(P*SM9)@Tm(-590,-432); B=napas(M,t,KAKI9); pg=halus((t-PAS)/.42)*(1-halus((t-C9+.10)/.5)*0); i=int(round(pg*12)); tk=halus((t-PAS-.36)/.20); kp='s6_dk_senyum' if t>PAS+.34 else 's6_dk_kedip' if kedip(t,27.02) else 's6_dk_biasa'; tr=1.6*pg+.5*math.sin(t*1.2); c9=((1,SIANG),)
        K_=pasang(K_,'s6_d_kaki',M,c9,gelap=ge); K_=pasang(K_,'s6_d_badan',B,c9,(t,1.05,0),gelap=ge); K_=pasang(K_,'s6_pensil',M@Tm(874,-60),c9,gelap=ge)
        if i<4: K_=pasang(K_,f's6_d_l_{i}',B,c9,gelap=ge)
        K_=pasang(K_,'s6_d_r',B,c9,gelap=ge); K_=pasang(K_,kp,B@putar(-tr*.6,590,760)@Tm(0,5*math.sin(math.pi*tk)),c9,(t,an,0),gelap=ge)
        if i>=4: K_=pasang(K_,f's6_d_l_{i}',B,c9,gelap=ge)
        return K_
    I=sapu(lambda:kecil(I.copy()),lambda:besar(I.copy()),x9[1],460)
    for x,lb in zip(x9,(430,460)):   # batang pohon di depan kamera, lewat cepat
        if -lb*2<x<W+lb*2: q=(ss(x-lb*.62,x-lb*.30,XX[:1])*(1-ss(x+lb*.30,x+lb*.62,XX[:1])))[...,None]*1.; I=I*(1-q)+A(.055,.050,.065)*q
    f.debu(I,t,.7*s); k=1-float(ss(C8,C8+.30,t)); return I*(1-k)+A(1.,.985,.95)*k
def bintang(I,ku,t):
    for a,b,c in BNT:
        x,y=int(a*W),int(b*b*520)+6
        if 4<x<W-4: I[y-1:y+2,x-1:x+2]+=(np.array([[.15,.45,.15],[.45,1.,.45],[.15,.45,.15]],f32)*ku*(.25+.6*c))[...,None]*A(.85,.92,1.)
    return I
# ---------------- 10. Telaga Bening, senja. Dia pulang lagi
def pulang(t):
    u=t-C9; a=u/(DUR-C9); jl=float(np.clip(u/1.55,0,1)); jl=1-(1-jl)**1.7; z=1.16-.07*halus(a); F=(760,600); pan=(30-46*a,6); I=f.latar(t,z,F,pan,1,f.burung(t-24.,5,980,215,26)); I=f.ov(I,f.rumput(f.BK,t,z,F,pan,5)); zR=1.04; x=830+52*jl; y=ln(1062,1000,jl); p=ln(500,424,jl); lk=(1-ss(1.35,1.6,u)); ay=math.sin(u*2*math.pi*1.55)*lk; nk=abs(math.sin(u*2*math.pi*1.55))*lk; M=Tm(x+7*ay,y-9*nk)@Rm(math.radians(1.3*ay))@Sm(p*SM9)@Tm(-600,-KAKI9); bayang(I,x,y+4,.50*p,.55,1); c=((1,(1,(1.,.60,.24),(.90,.80,.82),.95)),); B=napas(M,t,KAKI9)
    I=pasang(I,'s6_l_badan',B,c,(t,1.25,0)); I=pasang(I,'s6_l_kp',B@putar(-.7*ay+.5*math.sin(t*1.2),600,780),c,(t,1.35,0)); I=pasang(I,'s6_l_pensil',B@putar(.8*ay,600,820),c)
    I=f.ov(I,f.rumput(f.RK,t+.4,1.05,F,(pan[0]*1.2,pan[1]+72),6)); I=f.ov(I,f.rumput(f.RD,t,1.10,(900,900),(pan[0]*2,64-12*a),8)); f.debu(I,t,1.); return I
def bingkai(n):
    t=n/FPS; I=arang_patah(t) if t<C1 else dahan(t) if t<C2 else meraut(t) if t<C3 else ujung_arang(t) if t<C4 else penghapus(t) if t<C5 else muka_buku(t) if t<C6 else muka_datar(t) if t<C7 else kanvas(t) if t<C8 else tumbuh(t) if t<C9 else pulang(t); I=f.akhir(np.clip(I,0,1.6).astype(f32))
    if t<.35: I=I*ss(0,.35,t)
    if t>DUR-.75: I=I*(1-ss(DUR-.75,DUR-.05,t))
    return f.u8(I)
if __name__=='__main__':
    os.makedirs(SINI+'/hasil',exist_ok=True)
    if sys.argv[1]=='foto':
        for n in sys.argv[2:]: cv2.imwrite(SINI+f'/hasil/f_{n}.jpg',bingkai(int(round(float(n)*FPS)))[...,::-1],[1,92])
    else:
        a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-g','60','-threads','1','tmp_'+o],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(bingkai(n).tobytes())
        p.stdin.close(); assert p.wait()==0; os.rename('tmp_'+o,o); print(o,'jadi',flush=True)
