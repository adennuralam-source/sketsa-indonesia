# Alam Telaga Bening: langit, gunung, desa, air, rumput, debu. Diambil dari film.py versi 1
import cv2,numpy as np,sys,json,subprocess,math,cairocffi as ca
cv2.setNumThreads(1)
W,H,FPS=1920,1080,30; HOR,WL=583,634; SX,SY=560,372; K=1.5; DUR=23.4
f32=np.float32
def fbm(h,w,sx,sy,o=6,seed=1):
    r=np.random.default_rng(seed); out=np.zeros((h,w),f32); a=.5
    for i in range(o):
        gh,gw=max(3,int(h/sy)+3),max(3,int(w/sx)+3); out+=a*cv2.resize(r.random((gh,gw)).astype(f32),(w,h),interpolation=cv2.INTER_CUBIC); a*=.55; sx/=2.1; sy/=2.1
    return (out-out.min())/(out.max()-out.min())
def ss(a,b,x): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
# ---------- langit
lw,lh=int(W*K),int(H*K); MX=300  # margin awan
def langit():
    w,h=lw,lh; hor=HOR*K; sx,sy=SX*K,SY*K; Y0=np.arange(h,dtype=f32)/hor
    st=[(0,(38,44,104)),(.28,(92,72,150)),(.52,(190,98,150)),(.72,(246,134,104)),(.88,(255,178,92)),(1.,(255,214,130)),(3,(255,214,130))]
    b=np.stack([np.interp(Y0,[a for a,_ in st],[c[k]/255 for _,c in st]) for k in range(3)],-1).astype(f32)[:,None].repeat(w,1)
    X,Y=np.meshgrid(np.arange(w,dtype=f32),np.arange(h,dtype=f32)); d=np.hypot((X-sx)*.8,(Y-sy)*1.25)/K
    b+=np.exp(-d/430)[...,None]*np.array([.42,.24,.06],f32)+np.exp(-d/120)[...,None]*np.array([.5,.40,.20],f32)
    dd=np.hypot(X-sx,Y-sy)/K; q=np.clip((47-dd)/2,0,1)[...,None]; b=b*(1-q)+q*np.array([1.5,1.36,1.0],f32)
    W2=w+2*MX; X,Y=np.meshgrid(np.arange(W2,dtype=f32)-MX,np.arange(h,dtype=f32)); d=np.hypot((X-sx)*.8,(Y-sy)*1.25)/K; c=np.zeros((h,W2,3),f32); al=np.zeros((h,W2,1),f32); k=K
    for seed,sxk,syk,th,op in((3,520,95,.50,.92),(8,300,42,.55,.8)):
        n=fbm(h+40,W2,sxk*k,syk*k,7,seed); up=n[20:20+h]; n1=n[30:30+h]; lo=n[16:16+h]; tb=ss(th,th+.20,n1); tepi=np.clip((n1-lo)*8+.42,0,1)[...,None]
        near=np.exp(-d/620)[...,None]; ly=np.clip(Y/hor,0,1)[...,None]
        gel=(1-ly)*np.array([.30,.24,.46],f32)+ly*np.array([.62,.32,.42],f32); trg=(1-near)*np.array([1.06,.60,.50],f32)+near*np.array([1.30,.98,.56],f32)
        a=(tb*op*np.clip(1.15-ly[...,0]*.55,0,1)*np.clip((hor*.985-Y)/(hor*.12),0,1)*np.clip((d-34)/70,.25,1))[...,None]; c=c*(1-a)+(gel*(1-tepi)+trg*tepi)*a; al=al*(1-a)+a
    return b,np.dstack([c,al])
import os
LAPIS=str(__import__('pathlib').Path(__file__).resolve().parents[1]/'aset')+'/tempat-3d/telaga-bening/'
def baca(f): f=LAPIS+f; f=f if os.path.exists(f) else f[:-3]+'webp'; a=cv2.imread(f,-1).astype(f32)/255; a=np.dstack([a[...,2::-1]*a[...,3:],a[...,3:]]); return a
S0,AW=langit()
Yg,Xg=np.mgrid[0:lh,0:lw].astype(f32)/K
near=np.exp(-np.hypot(Xg-SX,Yg-SY)/430)[...,None]; hangat=np.array([.93,.50,.44],f32)*(1-near)+np.array([1.,.70,.36],f32)*near
def gng():
    g=baca('gunung.png'); a=g[...,3:]; t=np.clip((Yg-150)/(HOR-150),0,1)[...,None]; mk=.36+.44*t**1.3
    return np.dstack([(g[...,:3]*np.array([.80,.64,1.02]))*(1-mk)+(hangat*np.array([.52,.48,.78])*(1-t)+hangat*t*.95)*a*mk,a]).astype(f32)
def tepi(f,mt):
    d=baca(f); a=d[...,3:]; k=.17 if not mt else .24; return np.dstack([d[...,:3]*(1-k)*(1.08 if not mt else 1.)+hangat*a*k*.8,a]).astype(f32)
def u8(a): return (np.clip(a,0,1)*255+.5).astype(np.uint8)
G=gng(); D=tepi('desa.png',0); M_=tepi('kosong.png',1)
BK=baca('bukit.png')*np.array([1.08,.98,.98,1],f32); RK=baca('rumputkaki.png')*np.array([1.05,.95,.95,1],f32); RD=baca('rumputdepan.png')*np.array([.55,.50,.55,1],f32)
del Yg,Xg,near
# riak: derau periodik
def per(n,b0,b1,seed):
    r=np.random.default_rng(seed); F=np.fft.fft2(r.normal(size=(n,n))); q=np.fft.fftfreq(n)*n; R=np.hypot(*np.meshgrid(q,q)); F*=np.exp(-((R-b0)/b1)**2); z=np.fft.ifft2(F).real; return (z/z.std()).astype(f32)
N1,N2=per(1024,22,14,1),per(1024,70,40,2)
def warp(L,z,F,pan,w=W,h=H,off=0,dx=0):
    s=z/K; M=np.array([[s,0,F[0]*(1-z)+pan[0]-dx*s],[0,s,F[1]*(1-z)+pan[1]+off]],f32); return cv2.warpAffine(L,M,(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT if L.shape[2]==4 else cv2.BORDER_REPLICATE)
def ov(b,t): return b*(1-t[...,3:])+t[...,:3]
def burung(t,seed,x0,y0,v):
    r=np.random.default_rng(seed); o=[]
    for i in range(9): o.append((x0+v*t+r.uniform(-150,150),y0-6*t+r.uniform(-55,55)+5*math.sin(t*1.3+i),r.uniform(9,17),math.sin(t*r.uniform(8,11)+i)))
    return o
def latar(t,z,F,pan,m,bur=None):
    """langit+gunung+tepian+air. z zoom, F titik fokus, m: 0 dulu, 1 sekarang"""
    k={'l':.10,'g':.30,'d':.60}; zz=lambda q:1+(z-1)*(.55+.45*q/.6); pp=lambda q:(pan[0]*(.35+.65*q/.6),pan[1])
    zd=zz(.6); wl=int(round(zd*(WL-F[1])+F[1]+pan[1])); hh=max(wl,H-wl)+40; off=hh-wl
    A=warp(S0,zz(.0),F,pp(0),W,hh,off); A=ov(A,warp(AW,zz(.0),F,pp(0),W,hh,off,dx=MX-(t*7)*K))
    if bur:
        for x,y,s,fl in bur:
            for sg in(-1,1): cv2.polylines(A,[np.array([[x,y+off],[x+sg*s*.55,y+off-s*(.35+.45*fl)],[x+sg*s*1.25,y+off-s*.25*fl]]).round().astype(np.int32)],False,(.16,.12,.22),2,cv2.LINE_AA)
    A=ov(A,warp(G,zz(.3),F,(pp(.3)[0],pan[1]),W,hh,off)); A=ov(A,warp(M_ if m else D,zd,F,pp(.6),W,hh,off))
    n=H-wl; p=(np.arange(n,dtype=f32)+1)/ (H*.45); q=p+.035; xs=(np.arange(W,dtype=f32)-W/2)
    u=(xs[None]*.055/q[:,None]**.8+t*7)%1024; v=(np.repeat((150*q**-.5)[:,None],W,1)+t*17)%1024
    a=cv2.remap(N1,u.astype(f32),v.astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); b=cv2.remap(N2,((u*1.3-t*21)%1024).astype(f32),((v*1.7+t*13)%1024).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    ka=np.clip(p*2.2,.06,1)[:,None]; nn=(a*.62+b*.38)
    my=hh-1-(np.arange(n,dtype=f32)[:,None]*1.0+2)+nn*(3+9*ka); mx=xs[None]+W/2+(a*2.5+b*1.5)*ka
    R=cv2.remap(A,np.broadcast_to(mx,(n,W)).astype(f32),np.clip(my,0,hh-1).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    pp_=np.clip(p,0,1)[:,None,None]; fr=(.93-.30*pp_) if not m else (.88-.34*pp_); dl=np.array([.09,.20,.33] if not m else [.42,.19,.09],f32)
    air=R*fr*(1 if not m else np.array([1.,.86,.80],f32))+dl*(1-fr)
    sxo=zz(0)*(SX-F[0])+F[0]+pp(0)[0]; kl=np.clip((nn-1.05)*2.2,0,1)*np.exp(-np.abs(xs[None]+W/2-sxo)/(50+330*np.clip(p,0,1)[:,None])); air+=kl[...,None]*np.array([1.,.74,.40],f32)*1.0
    O=np.empty((H,W,3),f32); O[:wl]=A[off:off+wl] if wl>0 else 0; O[wl:]=air
    tp=np.exp(-np.abs(np.arange(H)-wl)/5.)[:,None,None]*.18; return (O*(1-tp)+tp*np.array([1,.72,.5],f32)).astype(f32)
YY,XX=np.mgrid[0:H,0:W].astype(f32); GS=[fbm(H//4,W//4+400,90,70,3,s)-.5 for s in(5,6)]
def rumput(L,t,z,F,pan,amp):
    o=int((t*55)%400); g=cv2.resize(GS[0][:,o:o+W//4],(W,H)); ay=np.sin(t*2.1+XX*.006+g*9)*.5+np.sin(t*3.7+XX*.013+YY*.01)*.22+g*1.6
    d=amp*ay; s=K/z; mx=(XX-(F[0]*(1-z)+pan[0])+d)*s; my=(YY-(F[1]*(1-z)+pan[1])-np.abs(d)*.12)*s
    return cv2.remap(L,mx.astype(f32),my.astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
VG=1-.30*ss(.55,1.15,np.hypot((XX-W/2)/(W/2),(YY-H/2)/(H/2)*.9))[...,None]; BN=fbm(H,W,240,240,6,31); RT=np.random.default_rng(4); DB=RT.random((46,5))
def debu(I,t,kuat=1):
    for a,b,c,d,e in DB:
        x=int((a*W+t*(14+30*c)+18*math.sin(t*.8+d*9))%W); y=int(H*(.42+.55*b)-t*(5+9*e)+14*math.sin(t*1.1+c*9)); r=int(3+6*c); al=kuat*(.35+.35*math.sin(t*2.3+d*20)); 
        if 20<x<W-20 and 20<y<H-20 and al>0: g=np.exp(-(np.hypot(*np.mgrid[-14:15,-14:15])/r)**2)[...,None]; I[y-14:y+15,x-14:x+15]+=g*al*np.array([1.,.78,.42],f32)
def akhir(I,kusam=0):
    s=cv2.resize(I,(W//4,H//4),interpolation=cv2.INTER_AREA); b=cv2.resize(cv2.GaussianBlur(np.clip(s-.80,0,1.2),(0,0),16)+.6*cv2.GaussianBlur(np.clip(s-.80,0,1.2),(0,0),5),(W,H)); I=(I+b*.62)*VG
    if kusam: l=I.mean(2,keepdims=True); I=I*(1-.45*kusam)+l*np.array([1.04,.93,.88],f32)*.45*kusam; I=I*(1-.12*kusam)
    return np.clip(I,0,1)**.96
