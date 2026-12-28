"""Mesin render cepat. Gambar dan setelan videonya sama dengan cara lama, yang diganti cuma cara menghitungnya.

Pakai (kode adegan nggak perlu diubah):
  python3 <folder kode>/adegan/cepat.py adegan6.py foto 2 8 30.2      foto cek ke hasil/, 4 foto sekaligus
  python3 <folder kode>/adegan/cepat.py adegan6.py video              render penuh jadi v0.mp4 sampai v3.mp4
  python3 <folder kode>/adegan/cepat.py adegan6.py ulang 4.7-9.5 ...  render ulang detik itu saja, sisanya dipakai lagi
Kalau video terhenti di tengah jalan, jalankan perintah yang sama lagi: potongan 2 detik yang sudah jadi dilewati.
Fungsi yang bisa diimpor adegan ada di bagian "alat untuk adegan". Penjelasan lengkap: CEPAT.md"""
import os,sys,ast,math,json,time,types,ctypes,hashlib,functools,inspect,subprocess,mmap,multiprocessing as mp
AKU=os.path.dirname(os.path.abspath(__file__)); SIMPAN=os.environ.get('CEPAT') or '/tmp/cepat-simpan'; os.makedirs(SIMPAN,exist_ok=True)
sys.modules.setdefault('cepat',sys.modules[__name__]); sys.path.insert(0,AKU) if AKU not in sys.path else None
_c=ctypes.CDLL(None); _c.mallopt(-4,0); _c.mallopt(-1,2**31-1); _c.mallopt(-2,256<<20)   # memori besar dipakai ulang, nggak diminta baru ke sistem tiap hitungan
import numpy as np,cv2
cv2.setNumThreads(1); f32=np.float32; W,H,FPS=1920,1080,30
def sidik(*b): h=hashlib.sha1(); [h.update(i if isinstance(i,bytes) else str(i).encode()) for i in b]; return h.hexdigest()[:16]
def isi_berkas(p):
    with open(p,'rb') as q: return q.read()
# ---------- hitungan piksel dalam C. Tanpa gcc, semuanya kembali ke cara lama
def _bangun():
    s=[os.path.join(AKU,n) for n in('cepat.c','pangkat.c')]; cpu=next((l for l in open('/proc/cpuinfo') if l.startswith('flags')),''); o=f'{SIMPAN}/cepat-{sidik(*map(isi_berkas,s),cpu)}.so'
    if not os.path.exists(o):
        t=f'{o}.{os.getpid()}'; g=['gcc','-O3','-march=native','-fPIC','-w']
        subprocess.run(g+['-ffp-contract=off','-fno-math-errno','-c',s[0],'-o',t+'1.o'],check=True); subprocess.run(g+['-ffast-math','-fopenmp-simd','-c',s[1],'-o',t+'2.o'],check=True); subprocess.run(['gcc','-shared',t+'1.o',t+'2.o','-o',t,'-lmvec','-lm'],check=True); os.replace(t,o); [os.remove(t+q) for q in('1.o','2.o')]
    return ctypes.CDLL(o)
try: C=_bangun()
except Exception as e: C=None; print('cepat: gcc nggak bisa dipakai, hitungan memakai numpy biasa:',e,file=sys.stderr)
_F=ctypes.c_float; _N=ctypes.c_long
def _p(a): return a.ctypes.data_as(ctypes.c_void_p)   # ikut memegang gambarnya sampai hitungan selesai
def _s(a): return _N(a.strides[0]//a.itemsize)
def _ok(a,k,h=None,w=None,t=f32): return C is not None and isinstance(a,np.ndarray) and a.dtype==t and a.ndim==3 and a.shape[2]==k and a.strides[2]==a.itemsize and a.strides[1]==k*a.itemsize and a.strides[0]>0 and (h is None or a.shape[:2]==(h,w))
def _ok2(a,h,w): return C is not None and isinstance(a,np.ndarray) and a.dtype==f32 and a.shape==(h,w) and a.strides[1]==4 and a.strides[0]>0
def _w3(c): return (_F*3)(*[float(v) for v in np.broadcast_to(np.asarray(c,f32).reshape(-1),3)])
# ---------- film.py: hasil hitungan awalnya disimpan, jadi muatnya kurang dari sedetik
def _besar(v): return isinstance(v,np.ndarray) and v.size>4096
def _film():
    if 'film' in sys.modules: return sys.modules['film']
    p=os.path.join(AKU,'film.py'); src=isi_berkas(p); D=f'{SIMPAN}/film-{sidik(src,*[(n,os.path.getsize(os.path.join(AKU,n))) for n in sorted(os.listdir(AKU)) if n.endswith((".webp",".npz",".png"))])}'; pwd=os.getcwd(); os.chdir(AKU)
    try:
        if not os.path.exists(D+'/isi.json'):
            import film as m; t=f'{D}.{os.getpid()}'; os.makedirs(t,exist_ok=True); J={}
            for k,v in vars(m).items():
                if _besar(v): np.save(f'{t}/{k}.npy',np.ascontiguousarray(v)); J[k]=0
                elif isinstance(v,(list,tuple)) and v and all(_besar(q) for q in v): [np.save(f'{t}/{k}.{i}.npy',np.ascontiguousarray(q)) for i,q in enumerate(v)]; J[k]=len(v)
            json.dump(dict(besar=J,ada=[k for k in vars(m) if not k.startswith('__')]),open(t+'/isi.json','w'))
            try: os.rename(t,D)
            except OSError: pass
            return m
        J=json.load(open(D+'/isi.json')); ada=set(J['ada']); B=J['besar']; m=types.ModuleType('film'); m.__file__=p; baca=lambda n:np.load(f'{D}/{n}.npy',mmap_mode='c').view(np.ndarray)
        for k,n in B.items(): setattr(m,k,baca(k) if not n else [baca(f'{k}.{i}') for i in range(n)])
        sys.modules['film']=m
        for nd in ast.parse(src).body:
            if isinstance(nd,ast.Delete) or isinstance(nd,ast.If): continue
            if isinstance(nd,ast.Assign):
                T=[q.id for t in nd.targets for q in ast.walk(t) if isinstance(q,ast.Name)]
                if all(q in B or q not in ada for q in T): continue
            exec(compile(ast.Module([nd],[]),p,'exec'),m.__dict__)
        return m
    finally: os.chdir(pwd)
f=_film(); import panggung as g
XX,YY,ss,A,Tm,Sm,Rm,putar,ke,Z0=g.XX,g.YY,g.ss,g.A,g.Tm,g.Sm,g.Rm,g.putar,g.ke,g.Z0
LAMA=dict(ov=f.ov,akhir=f.akhir,u8=f.u8,latar=f.latar,rumput=f.rumput,lapis=g.Tempat.lapis,tumpuk=g.tumpuk,pasang=g.Boneka.pasang,lembar=g.lembar)
# ---------- pengganti fungsi film.py
class Pita(np.ndarray): pita=None   # lapisan yang isinya cuma di baris pita[0] sampai pita[1]
def ov(b,t):   # lapisan 4 kanal (pra-kali) di atas gambar
    if not(_ok(b,3) and _ok(t,4,*b.shape[:2])): return LAMA['ov'](b,t)
    o=np.empty(b.shape,f32); y0,y1=getattr(t,'pita',None) or (0,b.shape[0]); o[:y0]=b[:y0]; o[y1:]=b[y1:]
    if y1>y0: p,q,r=b[y0:y1],t[y0:y1],o[y0:y1]; C.timpa(_p(p),_s(p),_p(q),_s(q),_p(r),_s(r),_N(y1-y0),_N(b.shape[1]),_F(1))
    return o
def u8(a):
    if C is None or a.dtype!=f32 or not a.flags.c_contiguous: return LAMA['u8'](a)
    o=np.empty(a.shape,np.uint8); C.u8(_p(a),_p(o),_N(a.size)); return o
_VG=np.ascontiguousarray(f.VG[...,0]).astype(f32)
def akhir(I,kusam=0):
    if not(_ok(I,3,H,W) and I.flags.c_contiguous): return LAMA['akhir'](I,kusam)
    s=np.clip(cv2.resize(I,(W//4,H//4),interpolation=cv2.INTER_AREA)-.80,0,1.2); o=np.empty(I.shape,f32); kusam=float(kusam)
    b=cv2.resize(cv2.GaussianBlur(s,(0,0),16)+.6*cv2.GaussianBlur(s,(0,0),5),(W,H)) if s.any() else None   # pendar bagian terang
    C.akhir(_p(I),None if b is None else _p(b),_p(_VG),_p(o),_N(H),_N(W),int(kusam!=0),_F(1-.45*kusam),_F(kusam),_F(1-.12*kusam)); return o
f.ov,f.u8,f.akhir=ov,u8,akhir
# ---------- pengganti fungsi panggung.py
def _isi8(L):
    b=(ctypes.c_int*4)(); return tuple(b) if C.baris_isi(_p(L),_s(L),_N(L.shape[0]),_N(L.shape[1]),b) else None
def tumpuk(I,L):
    if I is None:
        if not _ok(L,4,t=np.uint8): return LAMA['tumpuk'](I,L)
        o=np.empty(L.shape[:2]+(3,),f32); C.dari8(_p(L),_s(L),_p(o),_s(o),_N(L.shape[0]),_N(L.shape[1])); return o
    if not(_ok(I,3) and _ok(L,4,*I.shape[:2],np.uint8)): return LAMA['tumpuk'](I,L)
    b=_isi8(L)
    if b: y0,y1,x0,x1=b; i,l=I[y0:y1,x0:x1],L[y0:y1,x0:x1]; C.timpa8(_p(i),_s(i),_p(l),_s(l),_N(y1-y0),_N(x1-x0))
    return I
g.tumpuk=tumpuk
_HX=(XX[0,::2]+.5-W/2).astype(f32); _HY=(YY[::2,0]+.5-H/2).astype(f32); PITA=72
def _peta_isi(S):   # tiap lapisan: peta kecil bagian yang ada gambarnya (satu titik = 8 piksel), dilebarkan sedikit
    o=[]
    for c,q,_ in S.L:
        h,w=c.shape[:2]; a=c[...,3]; hh,ww=-(-h//8),-(-w//8); b=np.zeros((hh*8,ww*8),np.uint8); b[:h,:w]=a; m=b.reshape(hh,8,ww,8).max((1,3)); m=np.pad(m,1,'edge'); o.append((cv2.dilate((m>0).astype(np.uint8),np.ones((3,3),np.uint8)),bool((a==255).all())))
    return o
def lapis(s,i,t,angin=1.):
    c,q,gg=s.L[i]
    if C is None or c.dtype!=np.uint8: return LAMA['lapis'](s,i,t,angin)
    if not hasattr(s,'_isi'): s._isi=_peta_isi(s)
    tx,tz,ty=s.t3; hx=_HX/s.zm+s.cx; hy=_HY/s.zm+s.cy; h2,w2=H//2,W//2; HXX,HYY=np.broadcast_to(hx/2,(h2,w2)),np.broadcast_to((hy/2)[:,None],(h2,w2)); Q=cv2.remap(q,np.ascontiguousarray(HXX),np.ascontiguousarray(HYY),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    mx=np.empty((h2,w2),f32); my=np.empty((h2,w2),f32); C.letak(_p(Q),_p(hx),_p(hy),_F(tz),_F(s.uc),_F(s.vc),_F(g.FL*tx),_F(g.FL*ty),_p(mx),_p(my),_N(h2),_N(w2)); pi,penuh=s._isi[i]
    if not penuh:   # hanya pita layar yang ada gambarnya yang dihitung
        k=np.s_[::4,::4]; u=np.clip((mx[k]/8).astype(np.int32)+1,0,pi.shape[1]-1); v=np.clip((my[k]/8).astype(np.int32)+1,0,pi.shape[0]-1); ada=cv2.dilate(pi,np.ones((5,5),np.uint8))[v,u]>0
    if angin:
        B=cv2.remap(gg,mx/2,my/2,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        if B.any(): o=(t*46)%800; M=cv2.remap(s.N[i%2],mx/2+o,my/2,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); am=B*np.clip(1.0+16*Q,1.,5.)*angin; dx=am*(np.sin(t*2.0+mx*.011+M*7)*.8+M*1.5); mx=mx+dx; my=my+am*.45*np.sin(t*2.6+my*.013+M*8)
    cara=cv2.INTER_CUBIC if s.zm>1.15 else cv2.INTER_LINEAR; O=np.empty((H,W,4),np.uint8) if penuh else np.zeros((H,W,4),np.uint8); n=PITA//8
    for b in range(0,H//8,n):
        if penuh: x0,x1=0,W
        else:
            r=np.where(ada[b:b+n].any(0))[0]
            if not len(r): continue
            x0,x1=max(int(r[0])*8-16,0),min(int(r[-1])*8+24,W)
        y0,y1=b*8,min(b*8+PITA,H); a0,a1=max(y0//2-2,0),min(y1//2+2,h2); b0,b1=max(x0//2-2,0),min(x1//2+2,w2); sz=((b1-b0)*2,(a1-a0)*2); e=np.s_[y0-2*a0:y1-2*a0,x0-2*b0:x1-2*b0]
        MX=cv2.resize(mx[a0:a1,b0:b1],sz,interpolation=cv2.INTER_LINEAR)[e]; MY=cv2.resize(my[a0:a1,b0:b1],sz,interpolation=cv2.INTER_LINEAR)[e]; O[y0:y1,x0:x1]=cv2.remap(c,MX,MY,cara,borderMode=cv2.BORDER_REPLICATE)
    return O
g.Tempat.lapis=lapis
# ---------- potongan tokoh
@functools.lru_cache(maxsize=24)
def _gambar(n):   # PNG pose jadi float pra-kali
    a=cv2.imread(g.PS+n+'.png',-1); o=np.empty(a.shape,f32); C.prakali(_p(a),_s(a),_p(o),_N(a.shape[0]),_N(a.shape[1])); return o
def cahayai(a,o,arah,rim,tint,kuat,gy=None,gx=None,batas=1.):   # garis cahaya dan warna, sama dengan panggung.lembar. o: geser bayangan (piksel)
    al=np.ascontiguousarray(a[...,3]); h,w=al.shape; s=None
    if kuat>0: s=cv2.GaussianBlur(cv2.warpAffine(al,A([1,0,o*arah],[0,1,o*.75]),(w,h)),(0,0),max(.6,o*.4))
    gy=np.linspace(1.04,.90,h) if gy is None else np.asarray(gy,float); gx=np.linspace(0,1,w)[:,None] if gx is None else np.asarray(gx,float).reshape(-1,1); gx=gx if arah>0 else 1-gx; tt=np.ascontiguousarray(A(*tint)*(1-gx)+A(*tint)*A(.90,.88,.92)*gx); O=np.empty(a.shape,f32); r=A(*rim)
    C.cahaya4(_p(a),_p(s) if s is not None else None,_p(np.ascontiguousarray(gy)),_p(tt),_p(r),_F(kuat),_p(O),_N(h),_N(w)); return O
@functools.lru_cache(maxsize=96)
def lembar(n,sk,arah,rim,tint,kuat):
    if C is None: return LAMA['lembar'](n,sk,arah,rim,tint,kuat)
    a=_gambar(n); k=min(1.,sk/Z0); a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA) if k<1 else a; k=k*Z0; return cahayai(a,max(1.1,11*k),arah,rim,tint,kuat),k
def pangkas4(a):   # buang tepi kosong. Hasil: potongan, kolom awal, baris awal
    b=(ctypes.c_int*4)()
    if not C.batas4(_p(a),_s(a),_N(a.shape[0]),_N(a.shape[1]),b): return a[:1,:1].copy(),0,0
    y0,y1,x0,x1=max(b[0]-2,0),min(b[1]+2,a.shape[0]),max(b[2]-2,0),min(b[3]+2,a.shape[1]); return a[y0:y1,x0:x1].copy(),x0,y0
@functools.lru_cache(maxsize=256)
def _pangkas(n,sk,arah,rim,tint,kuat): a,k=lembar.__wrapped__(n,sk,arah,rim,tint,kuat); b,x,y=pangkas4(a); return b,k,x,y,a.shape[:2]
def taruh(I,a,m,al=1.):   # pasang gambar 4 kanal pra-kali ke layar lewat matriks m (piksel gambar -> layar)
    h,w=a.shape[:2]; p=np.array([ke(m,x,y) for x,y in((0,0),(w,0),(0,h),(w,h))]); x0,y0=np.floor(p.min(0)).astype(int)-1; x1,y1=np.ceil(p.max(0)).astype(int)+2; x0,y0,x1,y1=max(x0,0),max(y0,0),min(x1,I.shape[1]),min(y1,I.shape[0])
    if x1<=x0 or y1<=y0: return I
    L=cv2.warpAffine(a,(Tm(-x0,-y0)@m)[:2].astype(f32),(x1-x0,y1-y0),flags=cv2.INTER_LINEAR); i=I[y0:y1,x0:x1]
    if C is not None and I.dtype==f32 and L.dtype==f32: C.timpa_diri(_p(i),_s(i),_p(L),_s(L),_N(y1-y0),_N(x1-x0),_F(al))
    else: L=L*al; I[y0:y1,x0:x1]=i*(1-L[...,3:])+L[...,:3]
    return I
def pasang(s,I,n,M,kuat=None,topeng=None,kt=None,al=1.):
    if C is None: return LAMA['pasang'](s,I,n,M,kuat,topeng,kt,al)
    c=s.c if kuat is None else s.c[:3]+(kuat,); sk=round(s.ppm*1.05*16)/16 if s.ppm>.12 else s.ppm*1.05; a,k,ox,oy,uk=_pangkas(n,max(sk,.05),*c); kt=kt or s.kt; m=M@Tm(kt[0],kt[1])@Sm(1/k)@Tm(ox,oy)
    if topeng is not None: a=a*topeng(k)[oy:oy+a.shape[0],ox:ox+a.shape[1],None]
    return taruh(I,a,m,al)
g.lembar=lembar; g.Boneka.pasang=pasang
# ---------- danau (film.latar) dan rumput: lapisan yang isinya cuma sebagian layar dihitung sebagian
def baris_isi(L):   # baris pertama dan terakhir lapisan yang ada gambarnya
    r=np.where((L[::4,::4,3]>0).any(1))[0]; return (max(int(r[0])*4-8,0),min(int(r[-1])*4+12,L.shape[0])) if len(r) else (0,0)
_BR={k:baris_isi(getattr(f,k)) for k in('AW','G','D','M_')} if C else {}
def warp_ke(I,L,z,F,pan,off=0,dx=0,br=None):   # sama dengan I=ov(I,warp(L,...)), langsung di I
    h,w=I.shape[:2]; s=z/f.K; ty=F[1]*(1-z)+pan[1]+off; r0,r1=br or baris_isi(L); y0,y1=max(int(math.floor(r0*s+ty))-2,0),min(int(math.ceil(r1*s+ty))+3,h)
    if y1<=y0: return I
    T=cv2.warpAffine(L,np.array([[s,0,F[0]*(1-z)+pan[0]-dx*s],[0,s,ty-y0]],f32),(w,y1-y0),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT); i=I[y0:y1]; C.timpa_diri(_p(i),_s(i),_p(T),_s(T),_N(y1-y0),_N(w),_F(1)); return I
def air(A_,t,wl,off,m,sxo):   # pantulan dan riak di bawah garis air wl
    hh=A_.shape[0]; n=H-wl; p=(np.arange(n,dtype=f32)+1)/(H*.45); q=p+.035; xs=np.arange(W,dtype=f32)-W/2; k1=.055/q**.8; v0=150*q**-.5; b_=[np.empty((n,W),f32) for _ in range(4)]
    C.air1(_p(xs),_p(k1.astype(f32)),_p(v0.astype(f32)),_F(t*7),_F(t*17),_F(t*21),_F(t*13),*map(_p,b_),_N(n),_N(W)); a=cv2.remap(f.N1,b_[0],b_[1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); b=cv2.remap(f.N2,b_[2],b_[3],cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    ka=np.clip(p*2.2,.06,1); mx,my,nn=b_[0],b_[1],b_[2]; C.air2(_p(a),_p(b),_p(ka),_p(xs),_F(hh-1),_p(mx),_p(my),_p(nn),_N(n),_N(W)); R=cv2.remap(A_,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); return R,nn,p,xs
def latar(t,z,F,pan,m,bur=None):
    if C is None: return LAMA['latar'](t,z,F,pan,m,bur)
    zz=lambda q:1+(z-1)*(.55+.45*q/.6); pp=lambda q:(pan[0]*(.35+.65*q/.6),pan[1]); zd=zz(.6); wl=int(round(zd*(f.WL-F[1])+F[1]+pan[1])); hh=max(wl,H-wl)+40; off=hh-wl
    I=f.warp(f.S0,zz(.0),F,pp(0),W,hh,off); warp_ke(I,f.AW,zz(.0),F,pp(0),off,f.MX-(t*7)*f.K,_BR['AW'])
    if bur:
        for x,y,s,fl in bur:
            for sg in(-1,1): cv2.polylines(I,[np.array([[x,y+off],[x+sg*s*.55,y+off-s*(.35+.45*fl)],[x+sg*s*1.25,y+off-s*.25*fl]]).round().astype(np.int32)],False,(.16,.12,.22),2,cv2.LINE_AA)
    warp_ke(I,f.G,zz(.3),F,(pp(.3)[0],pan[1]),off,0,_BR['G']); warp_ke(I,f.M_ if m else f.D,zd,F,pp(.6),off,0,_BR['M_' if m else 'D']); O=np.empty((H,W,3),f32); O[:wl]=I[off:off+wl] if wl>0 else 0
    if wl<H:
        R,nn,p,xs=air(I,t,wl,off,m,0); q=np.clip(p,0,1); fr=((.93-.30*q) if not m else (.88-.34*q)).astype(f32); wr=(1,1,1) if not m else (1.,.86,.80); dl=(.09,.20,.33) if not m else (.42,.19,.09); sxo=zz(0)*(f.SX-F[0])+F[0]+pp(0)[0]; o=O[wl:]; C.air3(_p(R),_p(nn),_p(fr),_w3(wr),_w3(dl),_p((50+330*q).astype(f32)),_F(W/2-sxo),_p(xs),_p(o),_N(H-wl),_N(W))
    y=np.arange(max(wl-90,0),min(wl+91,H)); tp=(np.exp(-np.abs(y-wl)/5.)[:,None,None]*.18).astype(f32); O[y[0]:y[-1]+1]=O[y[0]:y[-1]+1]*(1-tp)+tp*A(1,.72,.5); return O
def rumput(L,t,z,F,pan,amp):
    if C is None or L.dtype!=f32 or not L.flags.c_contiguous: return LAMA['rumput'](L,t,z,F,pan,amp)
    s=f.K/z; tx,ty=F[0]*(1-z)+pan[0],F[1]*(1-z)+pan[1]; r0,r1=baris_isi(L); y0,y1=max(int((r0-2)/s+ty)-2,0),min(int((r1+2)/s+ty+abs(amp)*.4)+3,H); O=np.zeros((H,W,4),f32).view(Pita); O.pita=(y0,max(y0,y1))
    if y1<=y0: return O
    o=int((t*55)%400); a0=max(y0//4-2,0); a1=min(-(-y1//4)+2,H//4); gg=cv2.resize(f.GS[0][a0:a1,o:o+W//4],(W,(a1-a0)*4))[y0-4*a0:y1-4*a0]; mx=np.empty((y1-y0,W),f32); my=np.empty((y1-y0,W),f32)
    C.rumput(_p(gg),_s(gg),_F(t*2.1),_F(t*3.7),_F(amp),_F(s),_F(tx),_F(ty),_N(y0),_p(mx),_p(my),_N(y1-y0),_N(W)); O[y0:y1]=cv2.remap(L,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT); return O
f.latar,f.rumput=latar,rumput
# ---------- alat untuk adegan: impor dari sini, jangan tulis ulang. Semuanya boleh dipakai di gambar penuh
def halus(x): x=min(1.,max(0.,float(x))); return x*x*(3-2*x)
def ln(a,b,u): return a+(b-a)*u
def kedip(t,*w): return any(abs(t-q)<.07 for q in w)
def besar(a): return cv2.resize(np.asarray(a,f32),(W,H),interpolation=cv2.INTER_LINEAR) if a.shape[:2]!=(H,W) else np.asarray(a,f32)   # peta kecil jadi seukuran layar
def campur(I,q,w):   # I*(1-q)+w*q. q: peta HxW (boleh kecil), w: warna
    q=besar(q)
    if not(_ok(I,3) and _ok2(q,*I.shape[:2])): q=q[...,None]; return I*(1-q)+A(*w)*q
    o=np.empty(I.shape,f32); C.campur(_p(I),_s(I),_p(q),_s(q),_w3(w),_p(o),_s(o),_N(I.shape[0]),_N(I.shape[1])); return o
def tambah(I,q,w,ku=1.):   # I+=q*w*ku, langsung di I
    q=besar(q)
    if _ok(I,3) and _ok2(q,*I.shape[:2]): C.tambah(_p(I),_s(I),_p(q),_s(q),_w3(w),_F(ku),_N(I.shape[0]),_N(I.shape[1]))
    else: I+=q[...,None]*A(*w)*ku
    return I
def kali(I,q):   # I*=q, langsung di I. q: peta HxW (boleh kecil)
    q=besar(q)
    if _ok(I,3) and _ok2(q,*I.shape[:2]): C.kali(_p(I),_s(I),_p(q),_s(q),_N(I.shape[0]),_N(I.shape[1]))
    else: I*=q[...,None]
    return I
def rona(I,k,m1,m2):   # I*(1-k)*m1 + terang(I)*m2*k
    if not _ok(I,3): l=I.mean(2,keepdims=True); return I*(1-k)*A(*m1)+l*A(*m2)*k
    o=np.empty(I.shape,f32); C.rona(_p(I),_s(I),_p(o),_s(o),_w3(m1),_w3(m2),_F(1-k),_F(k),_N(I.shape[0]),_N(I.shape[1])); return o
def hangat(I,k=.20): return rona(I,float(k),(1.05,.99,.90),(1.26,.88,.50))   # kenangan: sedikit lebih oranye
def kelabu(I,k): return rona(I,float(k),(1,1,1),(.965,1.,1.07))
def kabuti(I,k,w): return campur(I,np.clip(k,0,1).astype(f32),w)
def tempel(I,L,cahaya=1.,topeng=None):   # lapisan uint8 pra-kali seukuran layar. cahaya: angka, warna, atau peta HxWx3
    c=np.asarray(cahaya,f32); T=topeng
    if not(_ok(I,3) and _ok(L,4,*I.shape[:2],np.uint8) and (c.ndim<=1 or _ok(c,3,*I.shape[:2])) and (T is None or _ok2(T,*I.shape[:2]))): return _LMA['tempel'](I,L,cahaya,topeng)
    b=_isi8(L)
    if b: y0,y1,x0,x1=b; q=np.s_[y0:y1,x0:x1]; i,l=I[q],L[q]; t=None if T is None else T[q]; m=c[q] if c.ndim==3 else None; C.timpa8c(_p(i),_s(i),_p(l),_s(l),_p(t) if t is not None else None,_s(t) if t is not None else _N(0),_p(m) if m is not None else None,_s(m) if m is not None else _N(0),_w3(c if c.ndim<=1 else 1.),_N(y1-y0),_N(x1-x0))
    return I
def bayang_lembar(I,L,dx,dy,bl,ku):   # bayangan lembut dari lembar yang sama
    a=cv2.resize(L[...,3],(W//4,H//4),interpolation=cv2.INTER_AREA).astype(f32)/255; a=cv2.warpAffine(a,A([1,0,dx/4],[0,1,dy/4]),(W//4,H//4),borderMode=cv2.BORDER_REPLICATE); a=cv2.GaussianBlur(a,(0,0),max(.6,bl/4)); return kali(I,1-ku*cv2.resize(a,(W,H),interpolation=cv2.INTER_LINEAR))
def jepit(I,a=0.,b=1.6):   # np.clip(I,a,b).astype(f32)
    if C is None or I.dtype!=f32 or not I.flags.c_contiguous: return np.clip(I,a,b).astype(f32)
    o=np.empty(I.shape,f32); C.jepit(_p(I),_p(o),_N(I.size),_F(a),_F(b)); return o
@functools.lru_cache(maxsize=16)
def warnai(nama,*warna): return (getattr(f,nama)*A(*warna)).astype(f32)   # lapisan film.py yang diberi warna sekali saja, misalnya warnai('BK',.95,1.12,.92,1)
# fungsi yang disalin dari adegan 2 sampai 5 dikenali dari isinya, lalu diganti dengan yang di atas
_SALINAN={'hangat':(hangat,"def hangat(I,k=.20): l=I.mean(2,keepdims=True); return I*(1-k)*A(1.05,.99,.90)+l*A(1.26,.88,.50)*k"),
'kelabu':(kelabu,"def kelabu(I,k): l=I.mean(2,keepdims=True); return I*(1-k)+l*A(.965,1.,1.07)*k"),
'kabuti':(kabuti,"def kabuti(I,k,w): return I*(1-(q:=cv2.resize(np.clip(k,0,1).astype(f32),(W,H),interpolation=cv2.INTER_LINEAR)[...,None]))+A(*w)*q"),
'tempel':(tempel,"""def tempel(I,L,cahaya=1.,topeng=None):
    r=np.where(L[...,3].any(1))[0]
    if not len(r): return I
    q=np.s_[r[0]:r[-1]+1]; l=L[q].astype(f32)/255; l=l if topeng is None else l*topeng[q][...,None]; c=cahaya if np.isscalar(cahaya) or cahaya.ndim==1 else cahaya[q]; I[q]=I[q]*(1-l[...,3:])+l[...,:3]*c; return I"""),
'bayang_lembar':(bayang_lembar,"""def bayang_lembar(I,L,dx,dy,bl,ku):
    a=cv2.resize(L[...,3],(W//4,H//4),interpolation=cv2.INTER_AREA).astype(f32)/255; a=cv2.warpAffine(a,A([1,0,dx/4],[0,1,dy/4]),(W//4,H//4),borderMode=cv2.BORDER_REPLICATE); a=cv2.GaussianBlur(a,(0,0),max(.6,bl/4)); I*=1-ku*cv2.resize(a,(W,H),interpolation=cv2.INTER_LINEAR)[...,None]; return I""")}
_LMA={}
for _k,(_v,_q) in _SALINAN.items(): _d=dict(np=np,cv2=cv2,A=A,f32=f32,W=W,H=H); exec(_q,_d); _LMA[_k]=_d[_k]
def _pasang_salinan(M):
    n=[]
    for nd in ast.parse(isi_berkas(M.__file__)).body:
        if isinstance(nd,ast.FunctionDef) and nd.name in _SALINAN and ast.dump(nd)==ast.dump(ast.parse(_SALINAN[nd.name][1]).body[0]): setattr(M,nd.name,_SALINAN[nd.name][0]); n.append(nd.name)
    return n
# ---------- menjalankan adegan
INTI=int(os.environ.get('INTI',0)) or len(os.sched_getaffinity(0)); GOP=60; SLOT=64; KEL=8; BESAR=W*H*3
FF=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-g','60','-threads','1']
def muat(p):
    import importlib; p=os.path.abspath(p); sys.path.insert(0,os.path.dirname(p)); os.environ['KODE']=os.path.dirname(AKU); M=importlib.import_module(os.path.basename(p)[:-3]); _pasang_salinan(M); return M
def _sidik_adegan(M):
    d=os.path.dirname(M.__file__); B=sorted({m.__file__ for m in list(sys.modules.values()) if getattr(m,'__file__',None) and os.path.dirname(os.path.abspath(m.__file__)) in(d,AKU) and m.__file__.endswith('.py') and not m.__file__.endswith('cepat.py')}); D=[]
    for q in(d+'/lapisan',g.PS):
        for r,_,n in os.walk(q): D+=[(os.path.relpath(r,q),i,os.path.getsize(os.path.join(r,i))) for i in n if i[-4:]!='.jpg']
    return sidik(*map(isi_berkas,B),sorted(D))
def _kecil(r): return cv2.resize(r,(96,54),interpolation=cv2.INTER_AREA)
def _jalan(M,kerja,terima):   # hitung frame di semua inti, serahkan berurutan ke terima(n,gambar)
    c=mp.get_context('fork'); B=mmap.mmap(-1,SLOT*BESAR); ambil=c.Value('l',0); kunci=c.Lock(); bebas=c.Semaphore(SLOT); siap=[c.Semaphore(0) for _ in range(SLOT)]; wk=c.Array('d',max(len(kerja),1),lock=False)
    def pekerja():
        _c.prctl(1,9)   # ikut berhenti kalau proses induknya dihentikan
        try:
            while 1:
                with kunci:
                    a=ambil.value; b=min(a+KEL,len(kerja)); ambil.value=b
                    if a>=len(kerja): return
                    for _ in range(b-a): bebas.acquire()
                for j in range(a,b): s=time.time(); r=M.bingkai(kerja[j]); np.frombuffer(B,np.uint8,BESAR,(j%SLOT)*BESAR)[:]=np.ascontiguousarray(r).reshape(-1); wk[j]=time.time()-s; siap[j%SLOT].release()
        except BaseException: import traceback; traceback.print_exc(); sys.stderr.flush(); os._exit(1)
    P=[c.Process(target=pekerja,daemon=True) for _ in range(min(INTI,max(1,-(-len(kerja)//KEL))))]; [p.start() for p in P]
    try:
        for j,n in enumerate(kerja):
            while not siap[j%SLOT].acquire(timeout=5):
                if any(p.exitcode not in(None,0) for p in P): raise SystemExit(f'cepat: berhenti, ada kesalahan di sekitar detik {n/FPS:.2f}. Lihat pesan di atas.')
            terima(n,np.frombuffer(B,np.uint8,BESAR,(j%SLOT)*BESAR).reshape(H,W,3)); bebas.release()
        [p.join() for p in P]
    finally: [p.kill() for p in P if p.is_alive()]
    return list(wk)[:len(kerja)]
def foto(M,D):
    d=os.path.dirname(M.__file__)+'/hasil'; os.makedirs(d,exist_ok=True); N={}; [N.setdefault(int(round(float(q)*FPS)),q) for q in D]; global KEL; KEL=1; wk=_jalan(M,list(N),lambda n,r:cv2.imwrite(f'{d}/f_{N[n]}.jpg',r[...,::-1],[1,92])); print('foto:',', '.join(f'{d}/f_{q}.jpg' for q in N.values()),flush=True)
def video(M,ulang=None):
    d=os.path.dirname(M.__file__); pt=d+'/potongan'; os.makedirs(pt,exist_ok=True); N=int(round(M.DUR*FPS)); K=list(range(0,N,GOP)); sd=_sidik_adegan(M); fi=pt+'/isi.json'; J=json.load(open(fi)) if os.path.exists(fi) else {}; J=J if J.get('n')==N else dict(n=N,p={}); ada=lambda k:os.path.exists(f'{pt}/{k:05d}.mp4') and str(k) in J['p']; t0=time.time()
    if ulang:
        if not all(ada(k) or any(a*FPS<k+GOP and b*FPS>k for a,b in ulang) for k in K): raise SystemExit('cepat: potongan lamanya nggak lengkap, jalankan "video" dulu.')
        kerja=[k for k in K if any(a*FPS<k+GOP and b*FPS>k for a,b in ulang)]; sisa=[k for k in K if k not in kerja]; beda=[]
        def cocok(n,r):
            if np.abs(_kecil(r).astype(int)-np.load(f'{pt}/{n//GOP*GOP:05d}.npy').astype(int)).max()>6: beda.append(n)
        if sisa: _jalan(M,[k+min(GOP,N-k)//2 for k in sisa],cocok)
        if beda: print('PERINGATAN: gambar juga berubah di sekitar detik',', '.join(f'{n/FPS:.1f}' for n in beda),'- tambahkan ke perintah "ulang" atau jalankan "video".',flush=True)
        [J['p'].pop(str(k),None) for k in kerja]
        for k in sisa: J['p'][str(k)]=sd if not any(n//GOP*GOP==k for n in beda) else J['p'][str(k)]
    else: kerja=[k for k in K if not(ada(k) and J['p'][str(k)]==sd)]
    F=[n for k in kerja for n in range(k,min(k+GOP,N))]; p=[None]
    def terima(n,r):
        k=n//GOP*GOP; o=f'{pt}/{k:05d}'
        if n==k: p[0]=subprocess.Popen(FF+[f'{o}.sementara.mp4'],stdin=subprocess.PIPE)
        p[0].stdin.write(r.data)
        if n==k+min(GOP,N-k)//2: np.save(o+'.npy',_kecil(r))
        if n==min(k+GOP,N)-1:
            p[0].stdin.close()
            if p[0].wait(): raise SystemExit('cepat: ffmpeg gagal')
            os.replace(o+'.sementara.mp4',o+'.mp4'); J['p'][str(k)]=sd; json.dump(J,open(fi+'.t','w')); os.replace(fi+'.t',fi)
    wk=_jalan(M,F,terima) if F else []; per=-(-len(K)//4)
    for i in range(4):   # disusun jadi v0 sampai v3, supaya skrip sambungN.sh lama tetap jalan
        with open(pt+'/daftar.txt','w') as q: [q.write(f"file '{pt}/{k:05d}.mp4'\n") for k in K[i*per:i*per+per]]
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',pt+'/daftar.txt','-c','copy',f'{d}/v{i}.mp4'],check=True)
    print(f'video: {len(F)} dari {N} frame dirender, {time.time()-t0:.1f} detik'+(f', rata-rata {sum(wk)/len(wk)*1000:.0f} ms per frame per inti' if wk else ', semuanya sudah jadi')+'. Hasil: v0.mp4 sampai v3.mp4',flush=True)
def utama(a):
    if len(a)<2 or a[1] not in('foto','video','ulang'): raise SystemExit(__doc__)
    M=muat(a[0]); foto(M,a[2:]) if a[1]=='foto' else video(M) if a[1]=='video' else video(M,[tuple(float(v) for v in q.split('-')) for q in a[2:]])
if __name__=='__main__': import cepat; cepat.utama(sys.argv[1:])
