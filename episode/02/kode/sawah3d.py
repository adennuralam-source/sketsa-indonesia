"""Pemandangan sawah: hasil Blender + langit, kabut, cahaya, angin di padi."""
import sys,pathlib; _K=pathlib.Path(__file__).resolve().parents[3]; sys.path[:0]=[str(_K/'kode'),str(_K/'episode/02/kode')]
from mesin import *
def _langit(w,h):
    y,x=np.mgrid[0:h,0:w].astype(np.float32); y/=h; x/=w; k=np.array([(.00,(.33,.55,.82)),(.14,(.62,.72,.86)),(.27,(1.,.80,.62)),(.42,(1.,.90,.70))],dtype=object); a=np.dstack([np.interp(y,[q[0] for q in k],[q[1][c] for q in k]) for c in range(3)]).astype(np.float32)
    n=sum(derau(h,w,s,b)*q for s,b,q in((230,3,1.),(110,4,.55),(50,5,.3),(22,6,.16))); n=cv2.resize(n.astype(np.float32),(w,h)); st=cv2.GaussianBlur(n,(0,0),sigmaX=60,sigmaY=5); m=np.clip((st-st.mean())/st.std()*.42-.05,0,1)[...,None]*np.clip(1.25-y*2.4,0,1)[...,None]; aw=np.float32([1.,.86,.76])*(1.05-.25*y[...,None]); a=a*(1-m*.85)+aw*m*.85
    d=np.hypot((x-.16)*1.78,(y-.20)); return a+np.exp(-(d/.16)**2)[...,None]*np.float32([.55,.36,.14])+np.exp(-(d/.5)**2)[...,None]*np.float32([.20,.10,.02])
def baca_z(f):
    import OpenEXR
    c=OpenEXR.File(f,separate_channels=True).channels(); return np.array(c[[k for k in c if k.endswith('R')][0]].pixels,np.float32)
def siap(lb=2560):
    im=cv2.imread(f'{B3D}sawah_{lb}.png')[...,::-1].astype(np.float32)/255; z=baca_z(f'{B3D}sawah_{lb}_z.exr'); h,w=im.shape[:2]; z=cv2.resize(z,(w,h),interpolation=cv2.INTER_NEAREST); lg=z<=.5; lgm=cv2.GaussianBlur(lg.astype(np.float32),(0,0),1.)[...,None]
    y,x=np.mgrid[0:h,0:w].astype(np.float32); im=np.clip(im,0,1); L_=im@np.float32([.3,.59,.11]); im=np.clip(L_[...,None]+(im-L_[...,None])*1.10,0,1); im=im**1.12*1.05
    kb=1-np.exp(-np.clip(z-55,0,None)/260); kb=kb*(1-.25*np.clip((h*.30-y)/(h*.3),0,1)); w_=np.float32([1.,.86,.70])*(1-x[...,None]/w)+np.float32([.86,.86,.90])*(x[...,None]/w); a=im*(1-kb[...,None])+w_*kb[...,None]; a=a*(1-lgm)+_langit(w,h)*lgm
    n=derau(h//4,w//4,60,8)+.5*derau(h//4,w//4,24,9); n=cv2.resize(n.astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC); mist=np.exp(-((y/h-.262-.010*n)/.040)**2)*np.clip(.86+.2*n,0,1)*((z>90)|lg); a=a*(1-mist[...,None]*.92)+np.float32([1.,.90,.78])*mist[...,None]*.92
    d=np.hypot((x/w-.16)*1.78,(y/h-.20)); a=a+np.exp(-(d/.62)**2)[...,None]*np.float32([.22,.12,.03]); a=a*(1-.30*np.clip(np.hypot(x/w-.5,(y/h-.5)*.8)*1.5-.45,0,1))[...,None]
    np.save(f'{SINI}cache/sawah_z.npy',cv2.resize(z,(w//2,h//2),interpolation=cv2.INTER_NEAREST)); return Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8))
class Sawah:
    def __init__(s,lb=2560):
        s.a=np.array(simpan(f'sawah_{lb}',lambda:siap(lb)).convert('RGB'))[...,::-1].copy(); s.a=np.dstack([s.a,np.full(s.a.shape[:2],255,np.uint8)]); s.h,s.w=s.a.shape[:2]; z=np.load(SINI+'cache/sawah_z.npy'); z=cv2.resize(z,(s.w,s.h),interpolation=cv2.INTER_NEAREST); s.am=np.where((z>1)&(z<130),np.clip(26/np.maximum(z,1),.05,1.6),0).astype(np.float32); s.am=cv2.GaussianBlur(s.am,(0,0),4); s.y,s.x=np.mgrid[0:H,0:W].astype(np.float32)
    def ke(s,L,t,z,fx,fy,dx=0,dy=0):
        """z=1: lebar gambar pas layar. fx,fy 0..1. padinya bergoyang"""
        k=s.w/W/z; X=s.x*k+fx*s.w-W/2*k-dx*k; Y=s.y*k+fy*s.h-H/2*k-dy*k; A_=cv2.remap(s.am,X[::4,::4],Y[::4,::4],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); A_=cv2.resize(A_,(W,H)); g=np.sin(X[::4,::4]*.012-t*2.6+Y[::4,::4]*.007)*.7+np.sin(X[::4,::4]*.031+t*3.7)*.3; g=cv2.resize(g,(W,H)); X=X+A_*g*4.2; L.s.flush(); cv2.remap(s.a,X,Y,cv2.INTER_LINEAR,dst=L.a,borderMode=cv2.BORDER_REPLICATE); L.s.mark_dirty()
