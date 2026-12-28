"""Siapkan bahan adegan 7. Pakai: KODE=... python3 siapkan7.py [lukisan jalan]
lukisan: kuda-kuda, lukisan, dan garis merah adegan 1/7 dalam ukuran besar (4 titik per satuan kanvas) supaya tajam waktu kamera mendekat. Bentuk dan warnanya sama dengan kanvas_merah.
jalan: tempat 'jalan' yang sudah disetujui, dengan kabut di lereng, dibelah jadi lapisan."""
import os,sys,math; KODE=os.path.abspath(os.environ['KODE']); SINI=os.path.dirname(os.path.abspath(__file__)); os.environ.setdefault('SUMBER',KODE+'/tempat/a7'); sys.path[:0]=[KODE+'/adegan',KODE+'/tempat']; os.makedirs(SINI+'/lapisan',exist_ok=True)
import numpy as np,cv2; f32=np.float32; A=lambda *c:np.array(c,f32); PS=KODE+'/tokoh/pose/'
def lukisan():
    os.chdir(KODE+'/adegan'); import film as f; os.chdir(SINI+'/lapisan'); S=4; k=f.K; EW,EH=f.EW,f.EH
    # pemandangan 'dulu' yang sama dengan kanvas adegan 1 (latar(2.,1.,...)), dihitung di ukuran asli lapisannya
    t=2.; w,h=f.lw,f.lh; wl=int(f.WL*k); dx=int(round(f.MX-(t*7)*k)); I=f.S0.copy()
    for L in(f.AW[:,dx:dx+w],f.G,f.D): I=f.ov(I,L[:h,:w])
    n=h-wl; r=np.arange(n,dtype=f32)/k; p=(r+1)/(f.H*.45); q=p+.035; xs=np.arange(w,dtype=f32)/k-f.W/2; u=xs[None]*.055/q[:,None]**.8+t*7; v=np.repeat((150*q**-.5)[:,None],w,1)+t*17; wr=lambda N,a,b:cv2.remap(N,(a%1024).astype(f32),(b%1024).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    a,b=wr(f.N1,u,v),wr(f.N2,u*1.3-t*21,v*1.7+t*13); ka=np.clip(p*2.2,.06,1)[:,None]; nn=a*.62+b*.38; my=wl-1-(r[:,None]+2)*k+nn*(3+9*ka)*k; mx=(xs[None]+f.W/2+(a*2.5+b*1.5)*ka)*k; R=cv2.remap(I[:wl],np.broadcast_to(mx,(n,w)).astype(f32),np.clip(my,0,wl-1).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); pp=np.clip(p,0,1)[:,None,None]; fr=.93-.30*pp; air=R*fr+A(.09,.20,.33)*(1-fr); kl=np.clip((nn-1.05)*2.2,0,1)*np.exp(-np.abs(xs[None]+f.W/2-f.SX)/(50+330*np.clip(p,0,1)[:,None])); air+=kl[...,None]*A(1.,.74,.40); I=np.vstack([I[:wl],air]); y=np.exp(-np.abs(np.arange(h)-wl)/(5.*k))[:,None,None]*.18; I=I*(1-y)+y*A(1,.72,.5)
    c=np.clip(I[int(250*k):int(790*k),int(20*k):int(950*k)],0,1).astype(f32); ph,pw=339*S,585*S; c8=(cv2.resize(c,(pw,ph),interpolation=cv2.INTER_CUBIC).clip(0,1)*255).astype(np.uint8)
    g=c8
    for _ in range(3): g=cv2.bilateralFilter(g,13,55,13)
    g=cv2.GaussianBlur(g,(0,0),2.2).astype(f32)/255; lv=g*9; g=(np.floor(lv)+f.ss(.5-.10,.5+.10,lv-np.floor(lv)))/9*.94+.05   # tingkat warna sama (9), pinggirnya dihaluskan
    e=cv2.Canny(cv2.cvtColor(cv2.GaussianBlur((cv2.resize(c,(int(585*2),int(339*2)),interpolation=cv2.INTER_AREA)*255).astype(np.uint8),(0,0),.8),cv2.COLOR_RGB2GRAY),60,150); n_,lb,st,_=cv2.connectedComponentsWithStats(e,connectivity=8); e=np.where(st[lb,cv2.CC_STAT_AREA]>=9,e,0).astype(np.uint8); e[lb==0]=0
    e=cv2.resize(cv2.GaussianBlur(cv2.dilate(e,np.ones((2,2),np.uint8)),(0,0),.8),(pw,ph),interpolation=cv2.INTER_CUBIC).astype(f32)/255; e=np.clip((e-.28)/.34,0,1)
    M=cv2.getPerspectiveTransform(A([0,0],[585,0],[585,339],[0,339])*S,A([91,101],[670,90],[677,423],[97,435])*S); W4=(EW*S,EH*S); wp=lambda a:cv2.warpPerspective(a.astype(f32),M,W4,flags=cv2.INTER_LINEAR)
    kr=f.fbm(ph,pw,26,26,4,7)[...,None]; br=np.random.default_rng(4).normal(size=(ph,pw)).astype(f32); br=cv2.GaussianBlur(br,(0,0),1.0)[...,None]; kt=1+(kr-.5)*.10+br*.10   # serat kertas
    ink=A(*f.ink); warna=np.clip(g*(1-e[...,None]*.78)+ink*e[...,None]*.78,0,1)*kt; mask=wp(np.ones((ph,pw),f32)); mask=np.clip(mask,0,1)
    src=open(KODE+'/adegan/film.py').read(); a0=src.index('def kuda():'); a1=src.index('KD=kuda()'); ks=src[a0:a1].replace('ca.ImageSurface(ca.FORMAT_ARGB32,EW,EH); c=ca.Context(s);',f'ca.ImageSurface(ca.FORMAT_ARGB32,EW*{S},EH*{S}); c=ca.Context(s); c.scale({S},{S});').replace('reshape(EH,EW,4)',f'reshape(EH*{S},EW*{S},4)'); ns={'np':np,'ca':f.ca,'EW':EW,'EH':EH,'ink':f.ink,'math':math,'f32':f32}; exec(ks,ns); K=ns['kuda'](); K=np.dstack([K[...,2::-1],K[...,3]])
    K[...,:3]*=1+(cv2.warpPerspective(kt.astype(f32)[...,0],M,W4)[...,None]*mask[...,None]-mask[...,None])
    # garis merah: jalurnya sama dengan garis_merah.npy
    q=np.load(KODE+'/adegan/garis_merah.npy').astype(float); d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; N=int(d[-1]*3); s=np.linspace(0,d[-1],N); P=np.c_[np.interp(s,d,q[:,0]),np.interp(s,d,q[:,1])]; rg=np.random.default_rng(2); jn=np.convolve(rg.normal(size=N+80),np.hanning(41)/np.hanning(41).sum(),'same')[40:40+N]; jn/=jn.std(); jl=np.convolve(rg.normal(size=N+30),np.hanning(15)/np.hanning(15).sum(),'same')[15:15+N]; jl/=jl.std()
    la=np.zeros((EH*S,EW*S),f32); lp=np.full((EH*S,EW*S),9.,f32)
    for i in range(N-1,-1,-1): R=(4.3+.55*jn[i]+.35*jl[i])*S; o=(int(P[i,0]*S*16),int(P[i,1]*S*16)); cv2.circle(lp,(o[0]//16,o[1]//16),int(R+7*S),float(s[i]/d[-1]),-1); cv2.circle(la,o,int(R*16),1.,-1,cv2.LINE_AA,4)
    cv2.circle(la,(int(P[-1,0]*S),int(P[-1,1]*S)),int(9.5*S),1.,-1,cv2.LINE_AA); nz=f.fbm(EH*S,EW*S,10,10,3,21); la=np.clip((cv2.GaussianBlur(la,(0,0),2.2)-.5+(nz-.5)*.55)*3.2+.5,0,1)*mask
    # nisan di ujung garis, digambar dengan gaya lukisannya
    m=cv2.imread(PS+'s7_nisan.png',-1); al=m[...,3]; ys,xs_=np.where(al.max(1)>20)[0],np.where(al.max(0)>20)[0]; m=m[ys[0]:ys[-1]+1,xs_[0]:xs_[-1]+1].astype(f32)/255
    u8=lambda a:(np.clip(a,0,1)*255+.5).astype(np.uint8); kosong=u8(np.dstack([K[...,:3],K[...,3:]])); WR=wp(warna); isi=K.copy(); isi[...,:3]=K[...,:3]*(1-mask[...,None])+WR*mask[...,None]; E3=wp(np.repeat(e[...,None],3,2)); sk=K.copy(); sk[...,:3]=K[...,:3]*(1-E3*.80*mask[...,None])+ink*E3*.80*mask[...,None]
    np.savez('kanvas.npz',kosong=kosong,isi=u8(isi),sketsa=u8(sk),mask=u8(mask),garis=u8(la),urut=np.clip(lp*20000,0,65535).astype(np.uint16),jalur=np.c_[s/d[-1],P].astype(f32),nisan=u8(m)); cv2.imwrite('lihat_kanvas.jpg',np.hstack([cv2.resize(u8(x)[...,:3][...,::-1],None,fx=.4,fy=.4,interpolation=cv2.INTER_AREA) for x in(isi,sk)])); o=isi[...,:3]*(1-la[...,None])+A(.93,.07,.12)*la[...,None]; cv2.imwrite('lihat_dekat.jpg',u8(o[int(150*S):int(450*S),int(220*S):int(640*S)])[...,::-1]); lk=f.LK[...,::-1]; cv2.imwrite('lihat_lama.jpg',cv2.resize(u8(lk),None,fx=1.6,fy=1.6))
def jalan():
    import panggung as g; g.FL=2355.; from susun import Bingkai,fbm,ss; sys.path.insert(0,SINI); from siapkan5 import belah   # belah() adegan 5: tanah nggak bolong di batas lapisan
    from susun import SENJA; os.chdir(SINI+'/lapisan')
    b=Bingkai('jalan').langit(SENJA,.60,(.12,.57)).gunung(-.045,.055,1.09,(.90,.50,.46),.62); KB=A(.885,.675,.640); c=(b.rgb*255).clip(0,255).astype(np.uint8); m=np.zeros(c.shape[:2],np.uint8); m[1190:1305,1825:1885]=(c[1190:1305,1825:1885].max(2)<112); m=cv2.dilate(m,np.ones((9,9),np.uint8)); b.rgb=np.where(m[...,None]>0,cv2.inpaint(c,m,7,cv2.INPAINT_TELEA).astype(f32)/255,b.rgb)   # pantulan batang pohon di genangan dibuang
    n=fbm(b.H,b.W,.30*b.W,.09*b.H,5,8); n2=fbm(b.H,b.W,.16*b.W,.05*b.H,5,21)
    k=np.clip(ss(.30,.60,b.Y+(n-.5)*.16)*.98,0,.97)[...,None]; b.L=b.L*(1-k)+KB*k   # lautan kabut di kaki gunung
    tg=1.65+(b.H/2+.05*b.W-b.Y*b.H)/g.FL*np.minimum(b.z,1e4); jr=ss(math.log(8.),math.log(44),np.log(np.maximum(b.z,.1))); k=jr*np.exp(-np.maximum(tg-1.6,0)/5.5)*.93+jr*.22+.45*ss(9,22,b.z)*(n2-.42)*np.exp(-np.maximum(tg-1.2,0)/3.)
    k=np.clip(k,0,.965)[...,None]; b.rgb=b.rgb*(1-k)+KB*k*b.a; b.gabung(); k=np.exp(-((b.Y-.60)/.07)**2)*.72*(b.z>24); b.I=b.I*(1-k[...,None])+KB*k[...,None]   # ujung jalan tertutup kabut
    z=np.where(b.z<1.,1e5,b.z).astype(f32); batas=(40,15,7.55,4.6); L=belah(np.clip(b.I,0,1),z,batas,1.,(0,0,1.65),0,.05); np.savez('jalan.npz',n=len(L),p=np.array((0,0,1.65),float),naik=0,geser=.05,**{f'{k}{i}':v for i,l in enumerate(L) for k,v in zip('cqg',l)}); cv2.imwrite('lihat_jalan.jpg',cv2.resize((np.clip(b.I,0,1)[...,::-1]*255).astype(np.uint8),None,fx=.5,fy=.5)); print('jalan',len(L),b.W,b.H)
if __name__=='__main__': [globals()[n]() for n in(sys.argv[1:] or ['lukisan','jalan'])]
