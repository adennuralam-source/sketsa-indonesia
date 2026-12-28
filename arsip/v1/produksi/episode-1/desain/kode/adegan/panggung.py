"""Mesin adegan dengan tempat 3D dan tokoh potongan. Dipakai mulai adegan 2.
Tempat: gambar 3D dibelah jadi beberapa lapisan menurut jarak, jadi kamera bisa bergeser dan maju dengan kedalaman yang benar.
Boneka: potongan badan (badan, lengan, kepala) digerakkan sendiri-sendiri. Satuan titik = satuan gambar pose.py."""
import os,sys,math,json,functools; import numpy as np,cv2
cv2.setNumThreads(1); f32=np.float32; W,H,FPS=1920,1080,30; YY,XX=np.mgrid[0:H,0:W].astype(f32); FL=1884.
ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
A=lambda *c:np.array(c,f32)
def isi(c,v):   # isi bagian kosong dari warna di sekitarnya
    b3=lambda a:a if a.ndim==3 else a[...,None]; C,V=[b3(c)*v[...,None]],[v]
    while min(V[-1].shape)>4: C.append(b3(cv2.pyrDown(C[-1]))); V.append(cv2.pyrDown(V[-1]))
    o=C[-1]/np.maximum(V[-1],1e-4)[...,None]
    for a,b in zip(C[-2::-1],V[-2::-1]):
        u=b3(cv2.resize(o,(b.shape[1],b.shape[0]),interpolation=cv2.INTER_LINEAR)); k=np.clip(b,0,1)[...,None]; o=a+u*(1-k)
    return o
def belah(I,z,batas,goyang=1.):
    """I: gambar jadi (0..1), z: jarak, batas: jarak pemisah dari jauh ke dekat. Hasil: daftar (warna uint8 HxWx4 pra-kali, 1/jarak setengah ukuran, bobot goyang daun)"""
    z=cv2.erode(z,np.ones((3,3),np.uint8)); h,w=z.shape; b=[1e9]+list(batas)+[0]; o=[]; G=((I[...,1]>I[...,0]*.93)&(I[...,1]>I[...,2]*1.12)).astype(f32)
    for i in range(len(b)-1):
        at,bw=b[i],b[i+1]; sah=(z>=bw).astype(f32); ada=(z<at).astype(f32) if i else np.ones_like(z)
        if bw>0: sah=cv2.erode(sah,np.ones((3,3),np.uint8))
        c=np.dstack([I*ada[...,None],ada]); q=1/np.clip(z,.3,1e5)
        if bw>0: c=isi(c,sah)
        q=isi(q,((z>=bw)&(z<at)).astype(f32))
        if i: a=cv2.GaussianBlur(c[...,3],(0,0),.6); a=np.clip((a-.12)/.80,0,1)*(c[...,3]>.02); r=a/np.maximum(c[...,3],.02); c=np.dstack([c[...,:3]*r[...,None],a])
        g=cv2.GaussianBlur(G*sah*ada,(0,0),3); o.append((np.clip(c*255+.5,0,255).astype(np.uint8),cv2.resize(q.squeeze().astype(f32),(w//2,h//2),interpolation=cv2.INTER_AREA),cv2.resize(g,(w//2,h//2),interpolation=cv2.INTER_AREA)*goyang))
    return o
class Tempat:
    def __init__(s,f):   # berkas .npz buatan siapkan2.py
        d=np.load(f); s.n=int(d['n']); s.L=[(d[f'c{i}'],d[f'q{i}'],d[f'g{i}']) for i in range(s.n)]; s.h,s.w=s.L[0][0].shape[:2]; s.p=d['p']; s.naik=float(d['naik']); s.vc=s.h/2+float(d['geser'])*s.w; s.uc=s.w/2; s.vc=float(s.vc)
        n=np.random.default_rng(5).random((40,60)).astype(f32); s.N=[cv2.resize(np.roll(n,k*7,0),(s.w//2+800,s.h//2),interpolation=cv2.INTER_CUBIC)-.5 for k in(0,1)]
    def kamera(s,cx,cy,zm,geser=(0,0,0)): s.cx,s.cy,s.zm,s.t3=float(cx),float(cy),float(zm),tuple(float(v) for v in geser); return s   # cx,cy: titik tengah dalam piksel gambar tempat, geser: kanan, maju, naik (meter)
    def titik(s,x,y,z):   # titik dunia (meter) -> layar, dan piksel per meter
        tx,tz,ty=s.t3; d=np.array([x-s.p[0]-tx,y-s.p[1]-tz,z-s.p[2]-ty]); n=math.radians(s.naik); dl=d[1]*math.cos(n)+d[2]*math.sin(n); at=-d[1]*math.sin(n)+d[2]*math.cos(n); u,v=s.uc+FL*d[0]/dl,s.vc-FL*at/dl
        return (u-s.cx)*s.zm+W/2,(v-s.cy)*s.zm+H/2,FL/dl*s.zm
    def lapis(s,i,t,angin=1.):
        c,q,g=s.L[i]; tx,tz,ty=s.t3; hx=(XX[::2,::2]+.5-W/2)/s.zm+s.cx; hy=(YY[::2,::2]+.5-H/2)/s.zm+s.cy
        Q=cv2.remap(q,hx/2,hy/2,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); k=Q/np.maximum(1-tz*Q,.2); mx=hx-((hx-s.uc)*tz-FL*tx)*k; my=hy-((hy-s.vc)*tz+FL*ty)*k
        if angin: B=cv2.remap(g,mx/2,my/2,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); o=(t*46)%800; M=cv2.remap(s.N[i%2],mx/2+o,my/2,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); am=B*np.clip(1.0+16*Q,1.,5.)*angin; dx=am*(np.sin(t*2.0+mx*.011+M*7)*.8+M*1.5); mx=mx+dx; my=my+am*.45*np.sin(t*2.6+my*.013+M*8)
        mx=cv2.resize(mx.astype(f32),(W,H),interpolation=cv2.INTER_LINEAR); my=cv2.resize(my.astype(f32),(W,H),interpolation=cv2.INTER_LINEAR)
        return cv2.remap(c,mx,my,cv2.INTER_CUBIC if s.zm>1.15 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def tumpuk(I,L):   # lapisan uint8 di atas gambar float
    if I is None: return L[...,:3].astype(f32)/255
    a=L[...,3]; r=np.where(a.any(1))[0]
    if not len(r): return I
    q=np.s_[r[0]:r[-1]+1]; l=L[q].astype(f32)/255; I[q]=I[q]*(1-l[...,3:])+l[...,:3]; return I
# ---------- boneka
PS=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../tokoh/pose/'); Z0=1300/1500
Tm=lambda x,y:np.array([[1,0,x],[0,1,y],[0,0,1]],float); Sm=lambda a,b=None:np.diag([a,a if b is None else b,1.]).astype(float)
def Rm(d): c,s=math.cos(d),math.sin(d); return np.array([[c,-s,0],[s,c,0],[0,0,1]],float)
def putar(d,x,y): return Tm(x,y)@Rm(math.radians(d))@Tm(-x,-y)
def ke(M,x,y): v=M@np.array([x,y,1.]); return v[0],v[1]
@functools.lru_cache(maxsize=96)
def lembar(n,sk,arah,rim,tint,kuat):   # potongan yang sudah diperkecil ke ukuran layar dan diberi cahaya. sk = piksel per satuan
    a=cv2.imread(PS+n+'.png',-1).astype(f32)/255; a=np.dstack([a[...,2::-1]*a[...,3:],a[...,3:]]); k=min(1.,sk/Z0); a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA) if k<1 else a; k=k*Z0; al=a[...,3]; o=max(1.1,11*k)
    if kuat>0: sh=cv2.GaussianBlur(cv2.warpAffine(al,A([1,0,o*arah],[0,1,o*.75]),(al.shape[1],al.shape[0])),(0,0),max(.6,o*.4)); rm=np.clip(al*(1-sh),0,1)[...,None]
    else: rm=0
    gy=np.linspace(1.04,.90,a.shape[0])[:,None,None]; gx=np.linspace(0,1,a.shape[1])[None,:,None]; gx=gx if arah>0 else 1-gx; tt=A(*tint)*(1-gx)+A(*tint)*A(.90,.88,.92)*gx
    return np.dstack([np.clip(a[...,:3]*tt*gy+rm*A(*rim)*kuat,0,al[...,None]),al]).astype(f32),k
class Boneka:
    def __init__(s,kotak,skala_m,kaki,arah=1,rim=(1.,.55,.18),tint=(1,.92,.86),kuat=.8): s.kt,s.m,s.kaki,s.c=kotak,skala_m,kaki,(arah,rim,tint,kuat)
    def di(s,x,y,ppm,lebar=1.,tinggi=1.,miring=0.): s.ppm=ppm*s.m; return Tm(x,y)@Rm(math.radians(miring))@Sm(s.ppm*lebar,s.ppm*tinggi)@Tm(-s.kaki[0],-s.kaki[1])   # satuan gambar -> layar
    def pasang(s,I,n,M,kuat=None,topeng=None,kt=None,al=1.):
        c=s.c if kuat is None else s.c[:3]+(kuat,); sk=round(s.ppm*1.05*16)/16 if s.ppm>.12 else s.ppm*1.05; a,k=lembar(n,max(sk,.05),*c); kt=kt or s.kt; m=(M@Tm(kt[0],kt[1])@Sm(1/k)); h,w=a.shape[:2]
        p=np.array([ke(m,x,y) for x,y in((0,0),(w,0),(0,h),(w,h))]); x0,y0=np.floor(p.min(0)).astype(int)-1; x1,y1=np.ceil(p.max(0)).astype(int)+2; x0,y0,x1,y1=max(x0,0),max(y0,0),min(x1,W),min(y1,H)
        if x1<=x0 or y1<=y0: return I
        if topeng is not None: a=a*topeng(k)[...,None]
        L=cv2.warpAffine(a,(Tm(-x0,-y0)@m)[:2].astype(f32),(x1-x0,y1-y0),flags=cv2.INTER_LINEAR)*al; q=np.s_[y0:y1,x0:x1]; I[q]=I[q]*(1-L[...,3:])+L[...,:3]; return I
def bayang(I,x,y,lb,ku=.5,arah=1):
    r=int(lb*1.6)+4; h=int(max(4,lb*.16)*3)+3; x0,x1,y0,y1=max(int(x)-r,0),min(int(x)+r,W),max(int(y)-h,0),min(int(y)+h,H)
    if x1>x0 and y1>y0: e=np.exp(-(((XX[y0:y1,x0:x1]-x-arah*lb*.18)/(lb*.62))**2+((YY[y0:y1,x0:x1]-y)/max(3,lb*.11))**2))*ku; I[y0:y1,x0:x1]*=1-e[...,None]
    return I
GR=json.load(open(PS+'goresan.json')) if os.path.exists(PS+'goresan.json') else {}
class Goresan:   # coretan arang yang muncul mengikuti ujung tangan
    def __init__(s,n,kt,tebal=22,angkat=26):
        s.n,s.kt=n,kt; P=[]; T=0.; s.S=[]
        for g in GR[n]:
            g=np.array(g,float); d=np.r_[0,np.hypot(*np.diff(g,axis=0).T)]; T0=T
            if P: T0=T+angkat
            c=T0+np.cumsum(d); P.append(np.c_[c,g]); T=c[-1]
        s.P=np.concatenate(P); s.P[:,0]/=T; h,w=int(kt[3]*Z0+.5),int(kt[2]*Z0+.5); m=np.full((h,w),2.,f32)
        for c,x,y in s.P[::-1]: cv2.circle(m,(int((x-kt[0])*Z0),int((y-kt[1])*Z0)),int(tebal*Z0),float(c),-1)
        s.m=m
    def ujung(s,p): return float(np.interp(p,s.P[:,0],s.P[:,1])),float(np.interp(p,s.P[:,0],s.P[:,2]))
    def topeng(s,p):
        def f(k):
            m=s.m if abs(k-Z0)<1e-6 else cv2.resize(s.m,(max(1,round(s.m.shape[1]*k/Z0)),max(1,round(s.m.shape[0]*k/Z0))),interpolation=cv2.INTER_NEAREST); return ((m<=p)&(p>0)).astype(f32)
        return f
