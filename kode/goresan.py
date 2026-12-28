"""Alat gambar 2D: garis spidol, krayon, cat air, dan serat kertas. Dipakai coret.py dan konteks.py."""
import cairocffi as C,numpy as np,cv2
from PIL import Image
HITAM=(.10,.094,.09)
def hx(s): return tuple(int(s[i:i+2],16)/255 for i in(1,3,5)) if isinstance(s,str) else s
def derau(h,w,skala,benih=1):
    g=np.random.default_rng(benih).normal(0,1,(int(h/skala)+3,int(w/skala)+3)).astype(np.float32); g=cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC); return g/g.std()
class Lembar:
    """kanvas transparan. Semua ukuran dalam piksel kanvas."""
    def __init__(s,w,h,benih=5): s.w,s.h=w,h; s.r=np.random.default_rng(benih); s.a=np.zeros((h,w,4),np.float32); s.n=benih   # warna sudah dikali alfa, urutan RGB
    def _ctx(s): s._s=C.ImageSurface(C.FORMAT_ARGB32,s.w,s.h); c=C.Context(s._s); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_cap(C.LINE_CAP_ROUND); return c
    def _ambil(s): return np.ndarray((s.h,s.w,4),np.uint8,s._s.get_data())[...,[2,1,0,3]].astype(np.float32)/255
    def tindih(s,b): s.a=b+s.a*(1-b[...,3:])
    def jalur(s,c,p,tutup,goyang):
        p=np.array(p,float); p=p+s.r.normal(0,goyang,p.shape) if goyang else p; n=len(p)
        g=lambda i:p[i%n] if tutup else p[min(max(i,0),n-1)]
        c.new_path(); c.move_to(*p[0])
        for i in range(n if tutup else n-1):
            a,b,d,e=g(i-1),g(i),g(i+1),g(i+2); c.curve_to(*(b+(d-a)/6),*(d-(e-b)/6),*d)
        if tutup: c.close_path()
    def bentuk(s,p,isi=None,tebal=12,garis=HITAM,tutup=True,goyang=1.2,lurus=False,alfa=1):
        c=s._ctx()
        if lurus:
            c.new_path(); [c.line_to(*q) for q in p]
            if tutup: c.close_path()
        else: s.jalur(c,p,tutup,goyang)
        if isi: c.set_source_rgba(*hx(isi),alfa); (c.fill_preserve if tebal else c.fill)()
        if tebal: c.set_source_rgba(*hx(garis),alfa); c.set_line_width(tebal); c.stroke()
        s.tindih(s._ambil())
    def garis(s,p,tebal=12,warna=HITAM,**k): s.bentuk(p,None,tebal,warna,False,**k)
    def krayon(s,jalur,warna,tebal=16,kuat=.62,klip=None,alfa=1):
        """goresan krayon: butir kertas bikin warnanya bolong-bolong"""
        c=s._ctx()
        if klip is not None: s.jalur(c,klip,True,0); c.clip()
        c.set_source_rgba(1,1,1,1); c.set_line_width(tebal)
        for p in jalur: s.jalur(c,p,False,1.4); c.stroke()
        m=s._ambil()[...,3]; s.n+=1; t=derau(s.h,s.w,1.6,s.n)*.55+derau(s.h,s.w,4,s.n+50)*.45
        m=m*np.clip((t+kuat*2.1)*1.5,.12,1)*alfa; s.tindih(np.dstack([m*k for k in hx(warna)]+[m]).astype(np.float32))
    def arsir(s,kotak,sudut=-28,jarak=15,**k):
        """isi satu bidang dengan coretan bolak-balik"""
        x0,y0,x1,y1=kotak; cx,cy=(x0+x1)/2,(y0+y1)/2; R=np.hypot(x1-x0,y1-y0)/2; t=np.radians(sudut); u=np.array([np.cos(t),np.sin(t)]); v=np.array([-u[1],u[0]]); p=[]; b=1
        for d in np.arange(-R,R,jarak): p.append(np.array([cx,cy])+v*d+u*b*R*s.r.uniform(.86,1.04)); b=-b
        s.krayon([p],k.pop('warna'),**k)
    def elips(s,x,y,a,b,isi,tebal=0,alfa=1,putar=0,**k):
        t=np.linspace(0,2*np.pi,18,endpoint=False); q=np.radians(putar); X,Y=a*np.cos(t),b*np.sin(t)
        s.bentuk(list(zip(x+X*np.cos(q)-Y*np.sin(q),y+X*np.sin(q)+Y*np.cos(q))),isi,tebal,goyang=0,alfa=alfa,**k)
    def getar(s,kuat=1.5,skala=9):
        """tepi garis jadi kasar seperti spidol"""
        y,x=np.mgrid[0:s.h,0:s.w].astype(np.float32); s.a=cv2.remap(s.a,x+derau(s.h,s.w,skala,s.n+7)*kuat,y+derau(s.h,s.w,skala,s.n+8)*kuat,cv2.INTER_LINEAR); return s
    def pil(s):
        a=s.a[...,3:]; rgb=np.where(a>0,s.a[...,:3]/np.maximum(a,1e-4),0); return Image.fromarray((np.dstack([rgb,a]).clip(0,1)*255+.5).astype(np.uint8),'RGBA')
def lingkar(x,y,a,b,n=12,mulai=-90,lebih=0):
    t=np.radians(mulai)+np.linspace(0,2*np.pi+np.radians(lebih),n,endpoint=lebih>0); return np.stack([x+a*np.cos(t),y+b*np.sin(t)],1)
