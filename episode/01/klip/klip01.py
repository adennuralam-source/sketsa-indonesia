"""Episode 1 klip 1, "Desa yang dihapus" (16 detik). Foto: python3 klip1.py foto 2 7 9 | Video: python3 klip1.py video"""
import sys,os,pathlib; _K=pathlib.Path(__file__).resolve().parents[3]; sys.path.insert(0,str(_K/'kode')); os.makedirs(_K/'hasil',exist_ok=True); os.chdir(_K/'hasil')   # semua hasil masuk folder hasil/
import sys,math,os,subprocess,numpy as np,cv2,time
import danau as d, semeru as sm
from danau import W,H,ss,ov,u8,YY,XX,f32,fbm
from konteks import *
DUR=16.0; FPS=30; TOK=str(_K/'aset/pose/keluarga')+'/'; PPM=196
# ------------------------------------------------ tokoh kecil
def muatT(n,m,satuan):
    """gambar tokoh, tinggi asli m meter"""
    im=Image.open(TOK+pathlib.Path(n).name+'.png').convert('RGBA'); im=im.crop(im.getbbox()); q=.8667*satuan/m; k=1.55*PPM/q; im=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS); return im
KEL={n:sm.cahaya(sm.pra(muatT('pose/'+n if n!='karso' else 'png/karso',m,s)),kuat=.85,geser=5) for n,m,s in(('karso',1.66,1126),('bp_diam',1.70,1126),('ib_diam',1.60,1126),('ib_kedip',1.60,1126),('ad_diam',1.176,1180),('ad_tawa',1.176,1180),('bo_senang',1.218,1090),('bo_kedip',1.218,1090),('bo_kaget',1.218,1090),('bo_sedih',1.218,1090),('bo_tutup',1.218,1090))}
def tempelT(I,a,x,y,s,al=1.,rot=0,gepeng=1.,jangkar=None):
    """tempel gambar RGBA (warna dikali alfa), (x,y) = titik jangkar, biasanya kaki"""
    h,w=a.shape[:2]; ax,ay=jangkar or (w/2,h-2); c,q=math.cos(rot),math.sin(rot); M=np.float32([[c*s,-q*s*gepeng,0],[q*s,c*s*gepeng,0]]); p=np.float32([[0-ax,0-ay],[w-ax,0-ay],[0-ax,h-ay],[w-ax,h-ay]])@M[:,:2].T; x0,y0=np.floor(p.min(0)+[x,y]).astype(int)-1; x1,y1=np.ceil(p.max(0)+[x,y]).astype(int)+1
    x0,y0,x1,y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
    if x1<=x0 or y1<=y0: return I
    M[:,2]=np.float32([x-x0,y-y0])-M[:,:2]@np.float32([ax,ay]); z=cv2.warpAffine(a,M,(x1-x0,y1-y0),flags=cv2.INTER_AREA if s<.6 else cv2.INTER_LINEAR)*al; I[y0:y1,x0:x1]=I[y0:y1,x0:x1]*(1-z[...,3:])+z[...,:3]; return I
def bayangan(I,x,y,a,b,k=.45):
    x0,x1,y0,y1=max(0,int(x-2.4*a)),min(W,int(x+2.4*a)),max(0,int(y-2.4*b)),min(H,int(y+2.4*b))
    if x1>x0 and y1>y0: I[y0:y1,x0:x1]*=1-(np.exp(-(((XX[y0:y1,x0:x1]-x)/a)**2+((YY[y0:y1,x0:x1]-y)/b)**2))*k)[...,None]
    return I
# ------------------------------------------------ nama desa
def _nama():
    I=Image.new('RGBA',(1180,300),(0,0,0,0)); z=Image.new('RGBA',I.size,(0,0,0,0)); tulis(z,'TELAGA BENING',590,150,170,'#FFF3D2',18,'#2A2020'); a=np.array(z); n=derau(300,1180,2,4)*.5+derau(300,1180,22,5)*.5; a[...,3]=(a[...,3]*np.clip(1.25+n*.22,.55,1)).astype(np.uint8); return sm.pra(Image.fromarray(a))
NAMA=_nama()
# ------------------------------------------------ penghapus raksasa
HP=sm.cahaya(sm.pra(sm.pensil_baru(4200,372,1960)),sumber=(-.4,-1),kuat=.35,tint=((1.02,.93,.86),(.86,.76,.80)),geser=16); HT=(26*372/75,35*372/75+186)   # titik ujung penghapus di gambarnya
JL=[ # waktu, x, y : ujung penghapus. Tiga gosokan: rumahnya, orangnya, namanya
 (5.55,2350,-120),(6.35,1900,330),(7.15,1840,350),(7.62,1800,420),
 (7.80,1790,470),(7.93,1560,690),(8.05,1430,430),(8.17,1180,700),(8.29,1040,430),(8.41,800,700),(8.52,640,440),(8.62,400,700),(8.71,200,460),(8.80,60,690),
 (8.93,250,830),(9.04,470,1010),(9.15,560,720),(9.27,700,1010),(9.38,800,720),(9.50,930,1010),(9.60,1000,740),(9.70,1090,990),
 (9.86,1330,560),(9.98,1480,110),(10.10,1290,330),(10.23,1160,90),(10.36,960,330),(10.49,800,90),(10.62,610,330),(10.74,450,110),(10.86,330,280),
 (11.10,700,60),(11.45,1700,-420)]
_t=np.array([p[0] for p in JL]); 
def ujung(t):
    f=lambda k:np.interp(t,_t,[p[k] for p in JL]); return float(f(1)),float(f(2))
def ujung_h(t): w=np.array([1,2,3,2,1])/9; p=[ujung(t+dt) for dt in(-.05,-.025,0,.025,.05)]; return float(np.dot(w,[a[0] for a in p])),float(np.dot(w,[a[1] for a in p]))
def _peta():
    """kapan tiap titik terhapus, dihitung di seperempat ukuran"""
    h,w=H//4,W//4; y,x=np.mgrid[0:h,0:w].astype(f32)*4; T=np.full((h,w),99,f32); n=fbm(h,w,26,26,4,3)-.5; g=fbm(h,w,90,5,4,8)-.5
    for a in np.arange(7.78,10.90,.008):
        px,py=ujung_h(a)
        if 9.72<a<9.93: continue                                              # diangkat
        R=(168 if py<360 or py>700 else 176)*(1+n*.34+g*.30); T=np.where((np.hypot(x-px,(y-py)*1.02)<R)&(T>a),a,T)
    sisa=10.95+.55*fbm(h,w,60,60,4,11); T=np.minimum(T,sisa); return cv2.resize(cv2.GaussianBlur(T.astype(f32),(0,0),.8),(W,H),interpolation=cv2.INTER_CUBIC)
TE=_peta(); SER=np.clip(.965+.03*(derau(H,W,2,3)*.6+derau(H,W,60,4)*.6),.8,1.02).astype(f32)[...,None]*np.float32([1.,.965,.89])
_r=np.random.default_rng(6); RM=[(a,*ujung_h(a),_r.uniform(-1,1),_r.uniform(-1,.2),_r.uniform(5,15),_r.uniform(0,6.3),_r.integers(3)) for a in _r.uniform(7.85,10.8,150) if not 9.70<a<9.95]
WR=[np.float32(c) for c in((.93,.56,.62),(.97,.92,.82),(.62,.55,.50))]
def remah(I,t):
    for a,x,y,vx,vy,r,q,k in RM:
        u=t-a
        if 0<u<1.5:
            px,py=x-60+vx*330*u,y+40+vy*260*u+520*u*u
            if -20<px<W+20 and -20<py<H+20: al=min(1,(1.5-u)*2.5); m=(int(px),int(py)); e=(max(2,int(r)),max(2,int(r*.55))); cv2.ellipse(I,m,(e[0]+3,e[1]+3),math.degrees(q+u*7),0,360,(.12,.10,.10),-1,cv2.LINE_AA) if al>.5 else None; cv2.ellipse(I,m,e,math.degrees(q+u*7),0,360,tuple(float(c) for c in WR[k]),-1,cv2.LINE_AA)
    return I
# ------------------------------------------------ dunia
FK=(1000,640)
def kamera(t):
    z=1.12+.055*ss(0,7.6,t)+.02*ss(7.6,11,t)+.13*ss(11.0,14.6,t)+.012*ss(14.6,16,t); g=0 if not 7.8<t<10.9 else 1; return z,(-26*ss(0,8,t)-110*ss(11.0,14.4,t)+g*5*math.sin(t*61),-12-46*ss(11.0,14.4,t)+g*4*math.sin(t*53))
TR=lambda x,y,z,p,k=1.:(z*(x-FK[0])+FK[0]+p[0]*k,z*(y-FK[1])+FK[1]+p[1])
OR=[('karso',470,1003,.0),('bp_diam',668,1008,.9),('ib_diam',846,1003,1.7),('ad_diam',1006,1012,2.4)]; BX,BY=1236,1012
def asap(I,t,z,p):
    """asap dapur dari atap rumah"""
    for i,(x,y) in enumerate(((140,520),(300,512),(545,522))):
        for k in range(7):
            u=((t*.33+k/7+i*.31)%1); X,Y=TR(x+16*math.sin(t*.9+k*2+i)+46*u,y-150*u,z,p); r=int((9+30*u)*z); a=.20*math.sin(math.pi*min(1,u*1.05)); x0,y0,x1,y1=int(X-2*r),int(Y-2*r),int(X+2*r),int(Y+2*r)
            if x0>=0 and y0>=0 and x1<W and y1<H: I[y0:y1,x0:x1]+=(np.exp(-(((XX[y0:y1,x0:x1]-X)/r)**2+((YY[y0:y1,x0:x1]-Y)/r)**2)*1.3)*a)[...,None]*(np.float32([1.,.90,.82])-I[y0:y1,x0:x1])
    return I
def dunia(t,m):
    z,p=kamera(t); I=d.latar(t,z,FK,p,m,d.burung(t,2,760,250,30) if not m else None)
    if not m: I=asap(I,t,z,p)
    hj=np.float32([.80,1.12,.74,1]) if not m else np.float32([.92,.78,.74,1])
    q=(p[0]*1.25,p[1]*1.1+26); I=ov(I,d.rumput(d.BK,t,z*1.03,FK,q,5)*hj)
    if not m:
        x,y=TR(1000,196,z,p,.6); nx=NAMA.copy() if 0 else NAMA; I=tempelT(I,nx,x,y+5*math.sin(t*1.4),.80*z,ss(1.0,1.9,t),.012*math.sin(t*1.1),jangkar=(590,150))
        for n,ox,oy,f in OR:
            X,Y=TR(ox,oy,z,p,1.25); kd=n=='ib_diam' and (2.2<t<2.34 or 5.0<t<5.14); n='ib_kedip' if kd else 'ad_tawa' if n=='ad_diam' and (int(t*2.4)%2 and t<5.6) else n
            lom=abs(math.sin(t*7.5))*16 if n=='ad_tawa' else 0; I=bayangan(I,X+8,Y-2,58*z,11*z); I=tempelT(I,KEL[n],X,Y-lom*z,z/1.55,rot=.013*math.sin(t*1.7+f),gepeng=1+.012*math.sin(t*2.3+f*2))
    return I
def depan(I,t,m,z,p):
    hj=np.float32([.80,1.12,.74,1]) if not m else np.float32([.92,.78,.74,1]); q=(p[0]*1.35,p[1]*1.15+58+64*ss(13.4,15.0,t)); return ov(I,d.rumput(d.RK,t+.4,z*1.04,FK,q,6)*hj)
def kusamkan(a,g):
    l=a[...,:3].mean(2,keepdims=True); return np.dstack([(a[...,:3]*(1-.45*g)+l*np.float32([1.04,.93,.88])*.45*g)*(1-.12*g),a[...,3:]])
def bocah(I,t,z,p,al=1.,g=0):
    X,Y=TR(BX,BY,z,p,1.25); n='bo_senang' if t<8.95 else 'bo_kaget' if t<11.25 else 'bo_sedih'
    if 3.1<t<3.24 or 6.0<t<6.14: n='bo_kedip'
    if 12.35<t<12.62 or 13.15<t<13.4: n='bo_tutup'
    lj=22*math.exp(-(t-8.95)*5)*abs(math.sin((t-8.95)*14)) if 8.95<t<9.8 else 0; I=bayangan(I,X+8,Y-2,56*z,11*z,.45*al); return tempelT(I,kusamkan(KEL[n],g) if g else KEL[n],X,Y-lj,z/1.55,al,rot=.012*math.sin(t*1.5),gepeng=1+.012*math.sin(t*2.1))
def angin_debu(I,t):
    """debu tersapu angin waktu dia pulang"""
    k=ss(13.35,13.9,t)*(1-ss(14.6,15.5,t))
    if k<=0: return I
    n=np.roll(ND,-int(t*240),1)[:,:W//4]; a=cv2.resize(np.clip(n*1.7-.62,0,1),(W,H),interpolation=cv2.INTER_CUBIC)*np.clip((YY/H-.35)*1.8,0,1)*k*.42; return I*(1-a[...,None])+a[...,None]*np.float32([.93,.72,.55])
_n=fbm(H//4,W//4,150,22,5,17); ND=np.hstack([_n,_n[:,::-1]])
def pulang(I,t,z,p):
    """Semeru dewasa berjalan masuk dari dekat kamera, berhenti di tempat anak itu berdiri"""
    if t<13.55: return I
    u=np.clip((t-13.55)/1.62,0,1); j=1-(1-u)**1.7; X1,Y1=TR(BX-40,BY+22,z,p,1.25); x=1560*(1-j)+X1*j; y=1560*(1-j)+Y1*j+1500*(1-ss(0,.30,u))**1.5; s=1.62*(1-j)+.80*j; lk=None if u>=1 else u*1.75
    a=sm.belakang(t,lk,1.15 if t<15 else .9); I=bayangan(I,x+10,y-4,190*s,30*s,.5*min(1,u*3)); return tempelT(I,a,x,y,s,jangkar=(sm.KX,sm.KY))
def bingkai(n):
    t=n/FPS; z,p=kamera(t); K=[]
    lama=t<12.4; baru=t>7.75
    if lama: A=dunia(t,0); A=depan(bocah(A,t,z,p),t,0,z,p); d.debu(A,t,.7); A=d.akhir(A,0)
    if baru:
        B_=dunia(t,1); al=1-ss(14.35,15.05,t)
        if al>0: B_=bocah(B_,t,z,p,al)
        B_=angin_debu(B_,t); B_=depan(B_,t,1,z,p); d.debu(B_,t,.35+.65*ss(13.4,14.2,t)); B_=d.akhir(B_,1)
        if t>13.55:                                                              # Semeru tetap berwarna di dunia yang kusam, rumput depan tetap menutup kakinya
            ak=d.rumput(d.RK[...,3:].repeat(4,2),t+.4,z*1.04,FK,(p[0]*1.35,p[1]*1.15+58+64*ss(13.4,15.0,t)),6)[...,:1]; G=B_.copy(); B_=pulang(np.ascontiguousarray(B_.astype(f32)),t,z,p); B_=B_*(1-ak)+G*ak
    if lama and baru:
        u=t-TE; a=ss(0,.05,u)[...,None]; w=(1-ss(.10,.80,u))[...,None]; l=A.mean(2,keepdims=True); kr=SER*(.86+.14*np.clip((l-.12)*2.2,0,1)); N=B_*(1-w)+kr*w; e=(np.exp(-((u-.02)/.03)**2)*.35)[...,None]; I=(A*(1-a)+N*a)*(1-e)
        X,Y=TR(BX,BY,z,p,1.25); I=bocah(I,t,z,p,1,ss(9.6,11.4,t))
    else: I=A if lama else B_
    if 5.5<t<11.5:
        x,y=ujung_h(t); sudut=-.80+.06*math.sin(t*9 if 7.8<t<10.9 else t*2); tinggi=1-ss(7.55,7.8,t)*(1-ss(9.70,9.78,t)*(1-ss(9.88,9.96,t)))*(1-ss(10.88,11.05,t))
        bx,by=x-60-90*tinggi,y+70+150*tinggi; g=SH if 0 else None; sh=np.zeros((H//8,W//8),f32); q=np.array([[bx,by],[bx+1500*math.cos(sudut),by+1500*math.sin(sudut)]])/8; cv2.line(sh,tuple(q[0].astype(int).tolist()),tuple(q[1].astype(int).tolist()),1.,40,cv2.LINE_AA); sh=cv2.resize(cv2.GaussianBlur(sh,(0,0),4+7*tinggi),(W,H)); I=I*(1-(sh*(.42-.16*tinggi))[...,None]); I=tempelT(I.astype(f32),HP,x-60,y+46-60*tinggi,.96,1,sudut,jangkar=HT)
    if 7.8<t<12.4: I=remah(np.ascontiguousarray(I.astype(f32)),t)
    r=d.rumput(d.RD,t,1+(z-1)*2.2,(960,980),(p[0]*2,44),8); I=ov(I,r*np.float32([1,1,1,1]) if t<8 else r*np.float32([.9,.86,.86,1]))
    if t<.35: I=I*ss(0,.35,t)
    return u8(I)
def foto(L):
    for t in L: cv2.imwrite(f'f_{t}.jpg',bingkai(int(round(float(t)*FPS)))[...,::-1],[1,90])
def bagian(a,b,o):
    if os.path.exists(o): return
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','60','-f','mp4',o+'.tmp'],stdin=subprocess.PIPE)
    for n in range(a,b): p.stdin.write(bingkai(n).tobytes())
    p.stdin.close(); assert p.wait()==0; os.rename(o+'.tmp',o)
if __name__=='__main__':
    if sys.argv[1]=='foto': foto(sys.argv[2:])
    elif sys.argv[1]=='tes': s=time.time(); bingkai(290); print('satu gambar',round(time.time()-s,2)) 
    else:
        N=int(DUR*FPS); os.makedirs('ptg1',exist_ok=True); k,m=int(sys.argv[2]),int(sys.argv[3])
        for i,a in enumerate(range(0,N,60)):
            if i%m==k: bagian(a,min(N,a+60),f'ptg1/{i:02d}.mp4'); print(i,flush=True)
