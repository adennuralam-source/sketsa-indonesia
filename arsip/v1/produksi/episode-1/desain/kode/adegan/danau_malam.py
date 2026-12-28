"""Danau yang sama dengan adegan 1 dan 7, waktu malam (adegan 20B). Pakai: python3 danau_malam.py -> ../tempat/jadi/danau_malam.png (kosong, tanpa tokoh). latar(), rumput(), dan warp() dipakai lagi waktu adegannya dibuat."""
import os,sys
_s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'film.py')).read().split('# ---------- Semeru')[0]
_s=_s.replace('[1.,.74,.40],f32)*1.0','[.62,.80,1.],f32)*.85').replace('tp*np.array([1,.72,.5],f32)','tp*np.array([.30,.40,.62],f32)').replace("dl=np.array([.09,.20,.33] if not m","dl=np.array([.012,.030,.075] if not m"); exec(_s)
BX,BY=SX+40,190   # bulan
def malam_langit():
    h,w=lh,lw; hor=HOR*K; Y0=np.arange(h,dtype=f32)/hor; st=[(0,(9,13,38)),(.45,(18,29,70)),(.80,(40,56,104)),(1.,(66,84,132)),(3,(66,84,132))]
    b=np.stack([np.interp(Y0,[a for a,_ in st],[c[k]/255 for _,c in st]) for k in range(3)],-1).astype(f32)[:,None].repeat(w,1); g=np.random.default_rng(12)
    for i in range(520):
        x,y=int(g.random()*w),int(g.random()**1.25*hor*.92); r=g.uniform(.5,1.5); t=g.uniform(.25,1.)*(1-y/hor*.7); R=5; X0,Y0_=x-R,y-R
        if X0<0 or Y0_<0 or x+R>=w or y+R>=h: continue
        yy,xx=np.mgrid[-R:R+1,-R:R+1]; b[Y0_:y+R+1,X0:x+R+1]+=np.exp(-(xx*xx+yy*yy)/(r*r))[...,None]*np.array([.85,.92,1.],f32)*t
    X,Y=np.meshgrid(np.arange(w,dtype=f32),np.arange(h,dtype=f32)); d=np.hypot(X-BX*K,Y-BY*K)/K; b+=(np.exp(-d/210)*.26+np.exp(-d/60)*.30)[...,None]*np.array([.62,.78,1.],f32)
    q=np.clip((38-d)/1.6,0,1)[...,None]; n=fbm(h,w,60,60,4,5)[...,None]; b=b*(1-q)+q*(np.array([1.08,1.07,.98],f32)*(.86+.18*n)); return b.astype(f32)
S0=malam_langit(); _c=AW; _l=_c[...,:3].mean(2,keepdims=True); AW=np.dstack([_l*np.array([.30,.40,.66],f32)*.62,_c[...,3:]*.62]).astype(f32); AW[...,:3]*=.62
def gelap(L,k,w): l=L[...,:3].mean(2,keepdims=True); return np.dstack([(L[...,:3]*.45+l*.55)*np.array(w,f32)*k,L[...,3:]]).astype(f32)
G=gelap(G,.52,(.46,.62,1.05)); M_=gelap(M_,.40,(.50,.66,1.)); D=M_; BK=gelap(BK,.40,(.55,.74,1.)); RK=gelap(RK,.36,(.55,.74,1.)); RD=gelap(RD,.30,(.5,.66,1.))
def kosong(t=2.,z=1.04): F=(760,600); I=latar(t,z,F,(0,0),0); I=ov(I,rumput(BK,t,z,F,(0,0),5)); return I
def tutup(I): s=cv2.resize(I,(W//4,H//4),interpolation=cv2.INTER_AREA); b=cv2.resize(cv2.GaussianBlur(np.clip(s-.62,0,1.2),(0,0),14),(W,H)); v=1-.34*ss(.55,1.15,np.hypot((XX-W/2)/(W/2),(YY-H/2)/(H/2)*.9))[...,None]; return np.clip((I+b*.7)*v,0,1)**.94
def pasang(I,f,x,y,t,tint=(.62,.72,1.),rim=(1.,.66,.32),arah=1,balik=0):   # tokoh 2D; (x,y) = titik kaki dalam piksel, t = tinggi, cahaya hangat dari sisi 'arah'
    a=cv2.imread(f,-1).astype(f32)/255; q=a[...,3]>.1; ys,xs=np.where(q.any(1))[0],np.where(q.any(0))[0]; a=a[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]; a=a[:,::-1] if balik else a; k=t/a.shape[0]; a=np.dstack([a[...,2::-1]*a[...,3:],a[...,3:]]); a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); a=cv2.copyMakeBorder(a,12,12,12,12,cv2.BORDER_CONSTANT); al=a[...,3]; o=max(1.6,t*.007)
    sh=cv2.GaussianBlur(cv2.warpAffine(al,np.array([[1,0,-o*arah],[0,1,o*.6]],f32),(al.shape[1],al.shape[0])),(0,0),o*.45); rm=np.clip(al*(1-sh),0,1)[...,None]; gx=np.linspace(0,1,al.shape[1])[None,:,None]; gx=gx if arah>0 else 1-gx; tt=np.array(tint,f32)*(1-gx)+np.array([1.,.84,.66],f32)*gx; c=np.clip(a[...,:3]*tt+rm*np.array(rim,f32)*.62,0,al[...,None])
    e=np.exp(-(((XX-x)/(a.shape[1]*.42))**2+((YY-y)/(t*.05))**2))[...,None]*.5; I=I*(1-e); x0,y0=int(x-a.shape[1]/2),int(y-a.shape[0]+12); X0,Y0,X1,Y1=max(x0,0),max(y0,0),min(x0+a.shape[1],W),min(y0+a.shape[0],H); s_=np.s_[Y0-y0:Y1-y0,X0-x0:X1-x0]; I[Y0:Y1,X0:X1]=I[Y0:Y1,X0:X1]*(1-al[s_][...,None])+c[s_]; return I
if __name__=='__main__':
    P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../tokoh/pose/'); J=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../tempat/jadi/'); I=kosong(); cv2.imwrite(J+'danau_malam_kosong.png',u8(tutup(ov(I.copy(),rumput(RD,2.,1.04,(900,900),(0,40),6))))[...,::-1])
    g=np.exp(-(((XX-1130)/560)**2+((YY-930)/210)**2))[...,None]; I=I*(1+g*np.array([2.3,1.35,.55],f32)*.9); I=pasang(I,P+'sm_tulis.png',1330,985,600,arah=-1); I=pasang(I,P+'lentera.png',1010,960,150,tint=(1.1,1.05,.95)); I+=np.exp(-np.hypot(XX-1010,YY-912)/70)[...,None]*np.array([.95,.55,.20],f32)*.75; I=pasang(I,P+'cr_lompat.png',1010,806,215,tint=(.80,.86,1.),arah=1); I=ov(I,rumput(RK,2.4,1.06,(760,600),(0,40),6)); I=ov(I,rumput(RD,2.,1.04,(900,900),(0,46),6)); cv2.imwrite(J+'danau_malam.png',u8(tutup(I))[...,::-1])
