"""Mesin adegan Sketsa Indonesia: kanvas cairo, gambar siap tempel, kamera, tokoh per potongan badan, tulisan, efek, render.
Semua koordinat tokoh memakai satuan desain (tinggi tokoh sekitar 1200 satuan). s = piksel per satuan."""
import sys,pathlib; _K=pathlib.Path(__file__).resolve().parents[3]; sys.path[:0]=[str(_K/'kode'),str(_K/'episode/02/kode')]
import os; os.environ["OPENCV_IO_ENABLE_OPENEXR"]="1"
import sys,math,subprocess,json,pickle,numpy as np,cv2,cairocffi as ca
from functools import lru_cache
from PIL import Image
from konteks import A,fon,tulis,polos,muat,gunung,pohon,rumah,perahu,cap,Lembar,warnai,topeng,tabung,derau,hx,HITAM
from coret import coret,jadi
import konteks as kt
W,H,FPS=1920,1080,30; SINI=str(_K/'hasil/ep02')+'/'; TOK=str(_K/'aset/pose/warga')+'/'; SUARA=str(_K/'episode/02/suara')+'/'; B3D=str(_K/'aset/tempat-3d/ep02')+'/'; [os.makedirs(SINI+d,exist_ok=True) for d in('cache','ptg')]; pi=math.pi; sin,cos=math.sin,math.cos
def ss(a,b,x): q=min(1.,max(0.,(x-a)/(b-a))); return q*q*(3-2*q)
def lin(a,b,x): return min(1.,max(0.,(x-a)/(b-a)))
def lewat(x,k=1.6): x=min(1.,max(0.,x))-1; return 1+(k+1)*x**3+k*x**2
def lerp(a,b,q): return a+(b-a)*q
def antara(t,*titik):
    """nilai yang berpindah halus: (waktu, nilai), (waktu, nilai), ..."""
    if t<=titik[0][0]: return titik[0][1]
    for (a,p),(b,q) in zip(titik,titik[1:]):
        if t<b: u=ss(a,b,t); return tuple(lerp(i,j,u) for i,j in zip(p,q)) if isinstance(p,tuple) else lerp(p,q,u)
    return titik[-1][1]
def simpan(nama,buat):
    """gambar yang lama dibuat disimpan di cache"""
    f=SINI+'cache/'+nama+'.png'
    if not os.path.exists(f): im=buat(); im.save(f+'.tmp','PNG',compress_level=1); os.rename(f+'.tmp',f)
    return Image.open(f).convert('RGBA')
class Gbr:
    """gambar siap tempel: warna sudah dikali alfa, ada ukuran 1, 1/2, 1/4, 1/8"""
    def __init__(s,im,j=None,skala=1.):
        if isinstance(im,str): im=Image.open(im)
        if isinstance(im,np.ndarray): a=im if im.dtype==np.uint8 else (np.clip(im,0,1)*255+.5).astype(np.uint8); a=np.ascontiguousarray(a[...,[2,1,0,3]])                      # sudah dikali alfa, RGBA
        else: a=np.array(im.convert('RGBA')); al=a[...,3:].astype(np.uint16); a=np.dstack([((a[...,[2,1,0]].astype(np.uint16)*al+127)//255).astype(np.uint8),a[...,3]])
        s.a=np.ascontiguousarray(a); s.h,s.w=a.shape[:2]; s.j=j or (s.w/2,s.h/2); s.k=skala; s.T=None; s.B=None
    def tkt(s):
        if s.T is None:
            s.T=[]; a=s.a
            while True:
                h,w=a.shape[:2]; st=ca.ImageSurface.format_stride_for_width(0,w); b=np.ascontiguousarray(a); s.T.append((ca.ImageSurface.create_for_data(memoryview(b.reshape(-1)),0,w,h,st),w/s.w,h/s.h,b))
                if len(s.T)==5 or min(w,h)<24: break
                a=cv2.resize(a,(max(1,w//2),max(1,h//2)),interpolation=cv2.INTER_AREA)
        return s.T
    def bayang(s,kabur=14):
        if s.B is None:
            p=int(kabur*3); z=cv2.copyMakeBorder(s.a[...,3],p,p,p,p,cv2.BORDER_CONSTANT); q=cv2.resize(z,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA); q=cv2.GaussianBlur(q,(0,0),kabur/4); o=np.zeros(q.shape+(4,),np.uint8); o[...,0]=q*.05; o[...,1]=q*.08; o[...,2]=q*.12; o[...,3]=q; g=Gbr.__new__(Gbr); g.a=o; g.h,g.w=q.shape; g.j=((s.j[0]+p)/4,(s.j[1]+p)/4); g.k=s.k*4; g.T=None; g.B=None; s.B=g
        return s.B
    def warnai(s,kali=(1,1,1),rim=None,kuat=.5,sumber=(-1,-.7),geser=6):
        """versi berwarna lain, buat malam, senja, dan cahaya tepi"""
        a=s.a.astype(np.float32); al=a[...,3:]; b=a[...,:3]*np.float32(kali)[::-1]
        if rim is not None: sh=cv2.GaussianBlur(cv2.warpAffine(a[...,3],np.float32([[1,0,-sumber[0]*geser],[0,1,-sumber[1]*geser]]),(s.w,s.h)),(0,0),geser*.4)[...,None]; b=b+np.clip(al*(1-sh/255),0,255)*np.float32(rim)[::-1]*kuat
        g=Gbr.__new__(Gbr); g.a=np.dstack([np.minimum(b,al),al]).clip(0,255).astype(np.uint8); g.h,g.w,g.j,g.k,g.T,g.B=s.h,s.w,s.j,s.k,None,None; return g
class Layar:
    def __init__(s,w=W,h=H): s.a=np.zeros((h,w,4),np.uint8); s.w,s.h=w,h; s.s=ca.ImageSurface.create_for_data(memoryview(s.a.reshape(-1)),0,w,h,w*4); s.c=ca.Context(s.s); s.c.set_antialias(ca.ANTIALIAS_BEST if hasattr(ca,'ANTIALIAS_BEST') else 0)
    def isi(s,warna): s.c.save(); s.c.identity_matrix(); s.c.set_source_rgb(*hx(warna)); s.c.paint(); s.c.restore()
    def tempel(s,g,x,y,k=1.,rot=0.,al=1.,sx=1.,sy=1.,miring=0.,byg=None,op=None,j=None):
        """byg=(geser x, geser y, gelap)"""
        if al<=.003 or abs(k)<.002: return
        if byg: b=g.bayang(); s.tempel(b,x+byg[0]*k*g.k,y+byg[1]*k*g.k,k,rot,al*byg[2],sx,sy,miring,j=None if j is None else ((j[0]+42)/4,(j[1]+42)/4))
        c=s.c; c.save(); c.translate(x,y)
        if rot: c.rotate(rot)
        if miring: c.transform(ca.Matrix(1,0,miring,1,0,0))
        c.scale(k*g.k*sx,k*g.k*sy); m=c.get_matrix(); d=math.sqrt(abs(m.xx*m.yy-m.xy*m.yx))+1e-9; T=g.tkt(); i=min(len(T)-1,max(0,int(math.floor(-math.log2(max(d,1e-4))+.35)))); f,qx,qy,_=T[i]; jx,jy=j or g.j; c.translate(-jx,-jy); c.scale(1/qx,1/qy); c.set_source_surface(f); c.get_source().set_filter(ca.FILTER_BILINEAR if hasattr(ca,'FILTER_BILINEAR') else 4)
        if op: c.set_operator(op)
        c.paint_with_alpha(min(1,al)); c.restore()
    def kamera(s,z=1.,fx=W/2,fy=H/2,dx=0,dy=0,rot=0): return _Kam(s,z,fx,fy,dx,dy,rot)
    def garis(s,p,tebal,warna=HITAM,al=1.,tutup=False,isi=None,halus=True):
        c=s.c; c.save(); c.set_line_width(tebal); c.set_line_cap(1); c.set_line_join(1); p=[tuple(map(float,q)) for q in p]; c.move_to(*p[0]); n=len(p)
        if halus and n>2:
            g=(lambda i:p[i%n]) if tutup else (lambda i:p[min(max(i,0),n-1)])
            for i in range(n if tutup else n-1): a,b,d,e=g(i-1),g(i),g(i+1),g(i+2); c.curve_to(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,*d)
        else:
            for q in p[1:]: c.line_to(*q)
        if tutup: c.close_path()
        if isi: c.set_source_rgba(*hx(isi),al); (c.fill_preserve if tebal else c.fill)()
        if tebal: c.set_source_rgba(*hx(warna),al); c.stroke()
        c.restore()
    def bulat(s,x,y,a,b=None,isi='#FFFFFF',tebal=0,warna=HITAM,al=1.,rot=0):
        b=a if b is None else b
        if a<.05 or b<.05: return
        c=s.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(a,b); c.arc(0,0,1,0,2*pi); c.restore(); c.save(); c.set_line_width(tebal)
        if isi: c.set_source_rgba(*hx(isi),al); (c.fill_preserve if tebal else c.fill)()
        if tebal: c.set_source_rgba(*hx(warna),al); c.stroke()
        c.restore()
    def tabir(s,warna,al):
        if al>.003: s.c.save(); s.c.identity_matrix(); s.c.set_source_rgba(*hx(warna),min(1,al)); s.c.paint(); s.c.restore()
class _Kam:
    def __init__(s,L,*q): s.L,s.q=L,q
    def __enter__(s): z,fx,fy,dx,dy,r=s.q; c=s.L.c; c.save(); c.translate(W/2+dx,H/2+dy); c.rotate(r); c.scale(z,z); c.translate(-fx,-fy); return s.L
    def __exit__(s,*_): s.L.c.restore()
# ================================================================ tulisan
@lru_cache(None)
def teks(t,u=90,warna='#1A1817',kertas='#FFF7E2',tepi=0,wt='#1A1817'):
    """kertas=None: tulisan saja. Selain itu label kertas sobek"""
    f=fon(u); b=f.getbbox(t,stroke_width=tepi)
    if not kertas: I=Image.new('RGBA',(b[2]-b[0]+60,b[3]-b[1]+60),(0,0,0,0)); tulis(I,t,I.width/2,I.height/2,u,warna,tepi,wt); return Gbr(I)
    w,h=b[2]-b[0]+int(u*.9)+30,u+44; L=Lembar(w+40,h+40,int(u)); L.bentuk([(20,24),(w+14,18),(w+4,h*.55),(w+18,h+18),(24,h+22),(32,h*.5)],kertas,max(8,min(13,u*.11)),lurus=True); z=L.getar(.8,10).pil(); tulis(z,t,z.width/2,z.height/2,u,warna); return Gbr(z)
def kartu(L,nama,tugas,x,y,u,k=1.,rot=-.04,warna='#FFFFFF'):
    """kartu nama. u = detik sejak muncul"""
    a=lewat(u/.3)
    if u>0: g=teks(nama,int(104)); L.tempel(g,x,y,k*a,rot,byg=(10,14,.35))
    a=lewat((u-.16)/.3)
    if u>.16: L.tempel(teks(tugas,56,kertas='#F7E3B0'),x+16*k,y+104*k,k*a,rot+.025,byg=(8,12,.35))
# ================================================================ tokoh cetakan
Q=1300/1500; KAKI=1426
class Tokoh:
    """tokoh dari warga2.py. gambar(L,x,y,s,t,raut,kiri,kanan): (x,y) titik kaki, tangan dalam satuan desain relatif ke (600,0)"""
    def __init__(s,n,lengan,kulit,w=1.,L=84,ubin=None,grade=None,benih=0):
        s.n,s.lg,s.ku,s.w,s.L,s.g,s.b=n,hx(lengan),hx(kulit),w,L,grade,benih; s.ub=Gbr(TOK+ubin+'.png') if ubin else None; s.G={}
        if grade: m=np.array(grade[0]); s.lg=tuple(np.clip(np.array(s.lg)*m,0,1)); s.ku=tuple(np.clip(np.array(s.ku)*m,0,1))
        s.p=lambda q:s.G[q] if q in s.G else s._muat(q)
    def _muat(s,q):
        g=Gbr(TOK+f'{s.n}_{q}.png',j=((600+150)*Q,(KAKI+10)*Q),skala=1/Q)
        if s.g: g=g.warnai(*s.g)
        s.G[q]=g; return g
    def ada(s,q): return os.path.exists(TOK+f'{s.n}_{q}.png')
    def lengan(s,L,g,tangan,tekuk=60,bahu=815):
        """g=-1 kiri gambar, 1 kanan gambar"""
        c=L.c; S=(g*140*s.w,bahu-KAKI); T=(tangan[0],tangan[1]-KAKI); mx,my=(S[0]+T[0])/2,(S[1]+T[1])/2; dx,dy=T[0]-S[0],T[1]-S[1]; r=math.hypot(dx,dy)+1e-6; nx,ny=-dy/r,dx/r
        if nx*g<0: nx,ny=-nx,-ny
        K=(mx+nx*tekuk*2,my+ny*tekuk*2); ex,ey=T[0]-K[0],T[1]-K[1]; q=math.hypot(ex,ey)+1e-6; P=(T[0]-ex/q*(s.L*.5+10),T[1]-ey/q*(s.L*.5+10)); lw=17
        L.bulat(*T,40,39,s.ku,lw)
        def jalur(): c.new_path(); c.move_to(*S); c.curve_to(S[0]+2/3*(K[0]-S[0]),S[1]+2/3*(K[1]-S[1]),P[0]+2/3*(K[0]-P[0]),P[1]+2/3*(K[1]-P[1]),*P)
        c.save(); c.set_line_cap(1); c.set_line_width(s.L+2*lw-4); c.set_source_rgb(*hx(HITAM)); jalur(); c.stroke(); c.set_line_width(s.L-2); c.set_source_rgb(*s.lg)
        if s.ub: f=s.ub.tkt()[1]; p=ca.SurfacePattern(f[0]); p.set_extend(1); p.set_matrix(ca.Matrix(.5,0,0,.5)); c.set_source(p)
        jalur(); c.stroke(); c.set_source_rgb(*s.lg)
        if s.ub: c.set_source(p)
        c.set_line_width(s.L-8); c.move_to(S[0]-g*46,S[1]-10); c.line_to(*S); c.stroke(); c.restore(); return T
    def gambar(s,L,x,y,k,t,raut='biasa',kiri=(-210,1050),kanan=(210,1050),langkah=None,miring=0.,geser=(0,0),gepeng=1.,napas=1.,kepala=(0,0,0),balik=False,bayang=True,pegang=None,depan=None,tekuk=(60,60),tangan_dulu=False,kepala_dulu=False,al=1.):
        """pegang(L,tangan kiri,tangan kanan): barang di belakang lengan. depan: barang di depan semuanya"""
        c=L.c; f=t+s.b*1.37; nf=sin(f*2.1)*napas; lk=(0,0) if langkah is None else (max(0,sin(langkah*2*pi)),max(0,-sin(langkah*2*pi))); naik=0 if langkah is None else abs(sin(langkah*2*pi))*12
        if bayang: L.bulat(x,y,(190*s.w+40)*k,30*k,'#1A1008',al=.26)
        c.save(); c.translate(x,y); c.scale(-k if balik else k,k)
        L.tempel(s.p('kk'),0,-lk[0]*40); L.tempel(s.p('kn'),0,-lk[1]*40)
        c.rotate(miring+(0 if langkah is None else .012*sin(langkah*2*pi))); c.translate(geser[0],geser[1]-naik); c.scale(1+(1-gepeng)*.6,gepeng)
        KI,KN=(kiri[0],kiri[1]+nf*4),(kanan[0],kanan[1]+nf*4)
        def lengan_():
            if pegang: pegang(L,(KI[0],KI[1]-KAKI),(KN[0],KN[1]-KAKI))
            s.lengan(L,-1,KI,tekuk[0]); s.lengan(L,1,KN,tekuk[1])
        def kpl():
            r=raut
            kd={'biasa':'kedip','sedih':'sedihkedip','datar':'datarkedip'}.get(raut)
            if kd and s.ada('k_'+kd) and (f+s.b*.83)%3.1<.12: r=kd
            c.save(); c.translate(kepala[0],760-KAKI+kepala[1]-nf*3); c.rotate(kepala[2]+.012*sin(f*1.1)); c.translate(0,KAKI-760); L.tempel(s.p('k_'+r),0,0); c.restore()
        if tangan_dulu: lengan_()
        L.tempel(s.p('bd'),0,0,sy=1+.006*nf)
        if kepala_dulu: kpl()
        if not tangan_dulu: lengan_()
        if not kepala_dulu: kpl()
        if depan: depan(L,(KI[0],KI[1]-KAKI),(KN[0],KN[1]-KAKI))
        c.restore()
# ================================================================ Semeru
import semeru as sm
SK=.8                                                                                      # ketajaman potongan Semeru
def _npz(nama,buat):
    f=SINI+f'cache/{nama}.pkl'
    if not os.path.exists(f):
        o=buat(); pickle.dump(o,open(f+'.tmp','wb')); os.rename(f+'.tmp',f)
    return pickle.load(open(f,'rb'))
u8=lambda a:(np.clip(a,0,1)*255+.5).astype(np.uint8)
def _sm_depan():
    sm.S=SK; P,K=sm._siap_depan(); h,w=P[0].shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); O={'ps':u8(P[0]),'ka':u8(P[1]),'kk':u8(P[2])}
    J=[(424,600),(776,600),(840,770),(890,880),(940,1020),(956,1130),(940,1152),(860,1184),(780,1200),(600,1210),(430,1202),(330,1184),(250,1160),(236,1130),(275,985),(315,880),(375,775)]; m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.int32([((x+30)*SK,y*SK) for x,y in J])],255); m=cv2.GaussianBlur(m,(3,3),0).astype(np.float32)[...,None]/255; O['tk']=u8(P[3]*(1-m)); P[3]=P[3]*m
    for i in range(8):                                                                     # delapan gambar kain dan pita yang berulang
        f=i/8*2*pi; k=np.clip((yy-760*SK)/(400*SK),0,1)**1.4; O[f'jb{i}']=u8(cv2.remap(P[3],(xx-k*(6*sin(f)+7*np.sin(f-xx*.011-yy*.005))).astype(np.float32),(yy-k*4*np.sin(f+xx*.017)).astype(np.float32),cv2.INTER_LINEAR))
        q=np.clip((xx-900*SK)/(260*SK),0,1)*np.clip((390*SK-yy)/(50*SK),0,1)*(yy>100*SK)
        for n in K: O[f'k_{n}{i}']=u8(cv2.remap(K[n],(xx-q*7*np.sin(f)).astype(np.float32),(yy-q*10*np.sin(f+xx*.026)).astype(np.float32),cv2.INTER_LINEAR))
    return O
def _sm_blk():
    sm.S=SK; P=sm._siap(); h,w=P[0].shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); O={'kk':u8(P[0]),'ka':u8(P[1]),'ps':u8(P[4])}
    for i in range(8):
        f=i/8*2*pi; k=np.clip((yy-760*SK)/(400*SK),0,1)**1.4; O[f'jb{i}']=u8(cv2.remap(P[2],(xx-k*(8*sin(f)+7*np.sin(f-xx*.011-yy*.005))).astype(np.float32),(yy-k*4*np.sin(f+xx*.017)).astype(np.float32),cv2.INTER_LINEAR)); q=np.clip((300*SK-xx)/(300*SK),0,1)*np.clip((470*SK-yy)/(60*SK),0,1); O[f'k_biasa{i}']=u8(cv2.remap(P[3],(xx-q*7*np.sin(f)).astype(np.float32),(yy-q*9*np.sin(f+xx*.026)).astype(np.float32),cv2.INTER_LINEAR))
    return O
class Semeru:
    """(x,y) titik kaki. Tangan dalam satuan desain: x relatif ke tengah badan, y dari atas gambar (kaki=1462)"""
    KY=1462; w=1.
    def __init__(s,grade=None,belakang=False): s.O=_npz('sm_blk' if belakang else 'sm_depan',_sm_blk if belakang else _sm_depan); s.blk=belakang; s.cx=(30+1149-1-597) if belakang else 627; s.g=grade; s.G={}; s.ku=hx('#F3C585'); 
    def p(s,q):
        if q not in s.G:
            g=Gbr(s.O[q],j=(s.cx*SK,s.KY*SK),skala=1/SK); s.G[q]=g.warnai(*s.g) if s.g else g
        return s.G[q]
    def lengan(s,L,a,b,tekuk=50,lebar=74):
        """lengan telanjang dari dalam jubah. a=pangkal, b=tangan"""
        c=L.c; A=(a[0],a[1]-s.KY); T=(b[0],b[1]-s.KY); dx,dy=T[0]-A[0],T[1]-A[1]; r=math.hypot(dx,dy)+1e-6; g=1 if T[0]>=A[0] else -1; nx,ny=-dy/r,dx/r
        if ny<0: nx,ny=-nx,-ny
        K=((A[0]+T[0])/2+nx*tekuk*2,(A[1]+T[1])/2+ny*tekuk*2); ku=tuple(np.clip(np.array(s.ku)*(s.g[0] if s.g else 1),0,1))
        def jl(): c.new_path(); c.move_to(*A); c.curve_to(A[0]+2/3*(K[0]-A[0]),A[1]+2/3*(K[1]-A[1]),T[0]+2/3*(K[0]-T[0]),T[1]+2/3*(K[1]-T[1]),*T)
        c.save(); c.set_line_cap(1); c.set_line_width(lebar+34); c.set_source_rgb(*hx(HITAM)); jl(); c.stroke(); c.set_line_width(lebar); c.set_source_rgb(*ku); jl(); c.stroke(); c.restore(); return T,ku
    def kepal(s,L,T,ku,u=46):
        L.bulat(*T,u,u*.97,ku,17)
        for i in(-1,0,1): L.garis([(T[0]+i*16-6,T[1]-u*.55),(T[0]+i*16+4,T[1]-u*.12)],8)
    def gambar(s,L,x,y,k,t,raut='biasa',langkah=None,miring=0.,angin=1.,pensil=True,kiri=None,kanan=None,pegang=None,kepala=(0,0,0),gepeng=1.,jubah=0.,geser=(0,0),bayang=True,kaki=True,tekuk=(50,50),al=1.,depan=None,atas=False):
        """kiri/kanan: posisi tangan yang keluar dari jubah. pegang(L,ki,kn): barang sebelum kepalan digambar. jubah: jubah tersibak"""
        c=L.c; i=int(t*(7+5*angin))%8; nf=sin(t*2.2); lk=(0,0) if langkah is None else (max(0,sin(langkah*2*pi)),max(0,-sin(langkah*2*pi))); naik=0 if langkah is None else abs(sin(langkah*2*pi))*14
        if bayang: L.bulat(x,y,270*k,36*k,'#1A1008',al=.28)
        c.save(); c.translate(x,y); c.scale(k,k)
        if not s.blk and pensil: c.save(); c.translate(0,-naik-nf*2); c.rotate(miring); L.tempel(s.p('ps'),geser[0],geser[1]); c.restore()
        if kaki: L.tempel(s.p('ka'),0,-lk[0]*42); L.tempel(s.p('kk'),0,-lk[1]*42)
        c.rotate(miring); c.translate(geser[0],geser[1]-naik); c.scale(1+(1-gepeng)*.5,gepeng); TT=[]
        def tgn():
            for b,g,tk in((kiri,-1,tekuk[0]),(kanan,1,tekuk[1])):
                TT.append(s.lengan(L,(g*(150 if atas else 190),900 if atas else 960),b,tk) if b else None)
        if not atas: tgn()
        if not s.blk and not(kiri or kanan): L.tempel(s.p('tk'),0,0)
        L.tempel(s.p(f'jb{i}'),0,0,sx=1+jubah*.10)
        if atas: tgn()
        if pegang and atas is not True: pegang(L,*(q and q[0] for q in TT))
        if s.blk and pensil: L.tempel(s.p('ps'),0,0)
        if not atas:
            for q in TT:
                if q: s.kepal(L,*q)
        r=raut
        if raut=='biasa' and not s.blk and (t+.4)%3.3<.12: r='kedip'
        c.save(); c.translate(kepala[0],760-s.KY+kepala[1]-nf*2.4); c.rotate(kepala[2]+.014*sin(t*1.2)); c.translate(0,s.KY-760); L.tempel(s.p(f'k_{r}{i}'),0,0); c.restore()
        if s.blk and pensil: L.tempel(s.p('ps'),0,-nf*1.)
        if atas:
            if pegang: pegang(L,*(q and q[0] for q in TT))
            for q in TT:
                if q: s.kepal(L,*q)
        if depan: depan(L)
        c.restore()
@lru_cache(None)
def PENSIL(grade=None): g=Gbr(simpan('pensil',lambda:sm.pensil_baru(1574,76)),j=(26*76/75+1574,35*76/75+38)); return g.warnai(*grade) if grade else g   # jangkar di ujung arang
@lru_cache(None)
def PENSIL_T(grade=None): g=Gbr(simpan('pensil',lambda:sm.pensil_baru(1574,76)),j=(1574*.12,35*76/75+38)); return g.warnai(*grade) if grade else g          # jangkar di gagang
@lru_cache(None)
def KRET(raut='senang',pose='lambai',ubah=None,grade=None): im=(jadi(ubah,raut) if ubah else coret(raut,pose)); b=im.getbbox(); im=im.crop(b); g=Gbr(im,j=(im.width/2,im.height-6)); return g.warnai(*grade) if grade else g
def kret(L,x,y,k,t,raut='senang',pose='lambai',ubah=None,lompat=0.,grade=None,al=1.,rot=0.):
    """Coret. lompat: tinggi lompatan dalam piksel"""
    g=KRET(raut,pose,ubah,grade); p=1+.035*sin(t*7); L.bulat(x,y,150*k*(1-min(.6,lompat/600)),20*k,'#1A1008',al=.25*al) if lompat>=0 else None; L.tempel(g,x,y-max(0,lompat),k,rot+.05*sin(t*4),al,sx=2-p,sy=p,byg=(6,8,.25))
# ================================================================ menyala dan efek
class Nyala:
    """gambar garis yang muncul seperti digambar. baris: [titik, tebal, warna, t0, t1]. cahaya=True buat merah menyala"""
    def __init__(s,baris,cahaya=True): s.B=[]; s.c=cahaya; [s.B.append((_halus(p),tb,wr,a,b)) for p,tb,wr,a,b in baris]
    def gambar(s,L,t,al=1.,denyut=.2,akhir=None):
        for o,tb,wr,a,b in s.B:
            if t<=a: continue
            n=max(2,int(len(o)*lin(a,b,t))); p=o[:n]
            if s.c: q=1+denyut*sin(t*7); [L.garis(p,tb*m,wr,al*v*q,halus=False) for m,v in((5.2,.06),(3.6,.09),(2.3,.16))]
            L.garis(p,tb,wr,al,halus=False)
    def ujung(s,t):
        for o,tb,wr,a,b in s.B:
            if t<=b: return tuple(o[min(len(o)-1,int(len(o)*lin(a,b,t)))])
        return tuple(s.B[-1][0][-1])
def _halus(p,langkah=7.):
    p=[np.array(q,float) for q in p]; g=lambda i:p[min(max(i,0),len(p)-1)]; o=[]
    for i in range(len(p)-1):
        A_,B_,D,E=g(i-1),g(i),g(i+1),g(i+2); c1,c2=B_+(D-A_)/6,D-(E-B_)/6; m=max(2,int(np.hypot(*(D-B_))/langkah))
        for u in np.linspace(0,1,m,endpoint=False): o.append((1-u)**3*B_+3*(1-u)**2*u*c1+3*(1-u)*u*u*c2+u**3*D)
    return np.array(o+[p[-1]])
@lru_cache(None)
def KABUT(r=128,w='#FFFFFF'): y,x=np.mgrid[-1:1:r*2j,-1:1:r*2j]; a=np.clip(1-np.hypot(x,y),0,1)**1.7; c=hx(w); return Gbr(np.dstack([a*c[0],a*c[1],a*c[2],a]).astype(np.float32))
@lru_cache(None)
def PUFF(i,w='#D9C7A6'):
    r=np.random.default_rng(i); L=Lembar(260,240,i+3); n=8; p=[(130+(78+r.uniform(-14,14))*cos(a),124+(66+r.uniform(-12,12))*sin(a)) for a in np.linspace(0,2*pi,n,endpoint=False)]; warnai(L,p,w,jarak=12,tebal=16,luber=0,dasar=.8); L.bentuk(p,None,11); return Gbr(L.pil())
def debu(L,x,y,u,k=1.,n=9,benih=1,w='#D9C7A6',lebar=420,lama=.9):
    """kepulan debu dari satu benturan. u = detik sejak benturan"""
    if not 0<u<lama: return
    r=np.random.default_rng(benih); q=1-(1-u/lama)**2.4
    for i in range(n): a=(i+.5)/n*2-1; L.tempel(PUFF(i%5,w),x+a*lebar*k*(.25+q)+r.uniform(-20,20)*k,y-(60+r.uniform(0,130))*k*q*(1-abs(a)*.6),k*(.35+.75*q)*r.uniform(.7,1.2),r.uniform(-1,1)+u,1-ss(.55,1,u/lama))
@lru_cache(None)
def BUNYI(n): im=Image.open(A+f'benda/{n}.png').convert('RGBA'); return Gbr(im.crop(im.getbbox()))
def bunyi_(L,n,x,y,u,k=1.,rot=-.08,lama=.8):
    if 0<u<lama: g=BUNYI(n); m=(1+1.1*(1-lin(0,.09,u))); L.tempel(g,x,y,k*m*700/g.w,rot+.02*sin(u*60)*math.exp(-u*6),1-ss(lama-.18,lama,u))
def cepat(L,t,x=W/2,y=H/2,n=46,dalam=520,al=.8,w='#FFFFFF',benih=0,tebal=1.):
    """garis kecepatan memusat, berganti 15 kali sedetik"""
    r=np.random.default_rng(int(t*15)+benih); c=L.c; c.save(); c.identity_matrix(); c.set_source_rgba(*hx(w),al)
    for _ in range(n): a=r.uniform(0,2*pi); d=dalam*r.uniform(.85,1.5); b=r.uniform(.004,.016)*tebal; c.move_to(x+cos(a)*d,y+sin(a)*d); c.line_to(x+cos(a-b)*2300,y+sin(a-b)*2300); c.line_to(x+cos(a+b)*2300,y+sin(a+b)*2300); c.close_path()
    c.fill(); c.restore()
def goncang(t,t0,k=20,lama=.5):
    u=t-t0; return (0,0) if not 0<=u<lama*2.2 else (k*math.exp(-u/lama*3)*sin(u*83),k*math.exp(-u/lama*3)*cos(u*71))
def retak(L,x,y,u,k=1.,n=9,benih=3,w='#1A1210',gepeng=.34):
    if u<=0: return
    r=np.random.default_rng(benih); q=min(1,u/.10)
    for i in range(n):
        a=(i+r.uniform(-.3,.3))/n*2*pi; R=r.uniform(170,430)*k; p=[(x,y)]
        for j in range(1,5): d=R*j/4*q; aa=a+r.uniform(-.24,.24); p.append((x+cos(aa)*d,y+sin(aa)*d*gepeng))
        for j in range(4): L.garis([p[j],p[j+1]],(13-3*j)*k,w,halus=False)
# ================================================================ kertas, didih, sobek, render
_bx=[]; _didih=True
def didih(a,t,kuat=1.05):
    """garis hidup, berganti 8 kali sedetik"""
    global _bx
    if not _bx:
        y,x=np.mgrid[0:H,0:W].astype(np.float32); _bx=[cv2.convertMaps(x+derau(H,W,15,60+i).astype(np.float32)*kuat,y+derau(H,W,15,70+i).astype(np.float32)*kuat,cv2.CV_16SC2) for i in range(3)]
    return cv2.remap(a,*_bx[int(t*8)%3],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
_nk=[]
def sobek(L,B,q,benih=90):
    """L = gambar baru, B = array gambar lama. q 0..1, dari kanan ke kiri"""
    if q>=1: return
    if not _nk: y,x=np.mgrid[0:H,0:W].astype(np.float32); _nk.append((x-(y*.12-60+derau(H,W,40,90).astype(np.float32)*16+derau(H,W,7,91).astype(np.float32)*4)))
    d=_nk[0]-W*(1.12-1.26*q); L.s.flush(); a=L.a; m=(d<0).astype(np.uint8); cv2.copyTo(B,m,a); e=np.clip(1-np.abs(d-11)/13,0,1); i=e>0; a[i]=(a[i]*(1-e[i][:,None])+np.float32([225,245,252,255])*e[i][:,None]).astype(np.uint8); L.s.mark_dirty()
def foto(gambar,L_,awal='g',boil=True):
    for t in L_: a=gambar(float(t)); cv2.imwrite(f'{SINI}{awal}_{t}.jpg',didih(a,float(t))[...,:3] if boil else a[...,:3],[1,90])
def lembar_foto(awal,T,kol=4,w=480,nama='cek'):
    I=[cv2.resize(cv2.imread(f'{SINI}{awal}_{t}.jpg'),(w,w*9//16),interpolation=cv2.INTER_AREA) for t in T]
    while len(I)%kol: I.append(I[0]*0)
    cv2.imwrite(SINI+nama+'.jpg',np.vstack([np.hstack(I[i:i+kol]) for i in range(0,len(I),kol)]),[1,90])
def rekam(gambar,nama,dur,k=0,m=1,boil=True,potong=90):
    """render per potongan 3 detik, bisa dilanjutkan"""
    D=SINI+f'ptg/{nama}/'; os.makedirs(D,exist_ok=True); N=round(dur*FPS); cv2.setNumThreads(1)
    for i,a in enumerate(range(0,N,potong)):
        o=D+f'{i:03d}.mp4'
        if i%m!=k or os.path.exists(o): continue
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-g','250','-f','mp4',o+'.tmp'],stdin=subprocess.PIPE)
        for n in range(a,min(N,a+potong)): z=gambar(n/FPS); z=didih(z,n/FPS) if boil else z; p.stdin.write(cv2.cvtColor(z,cv2.COLOR_BGRA2RGB).tobytes())
        p.stdin.close(); assert p.wait()==0; os.rename(o+'.tmp',o); print(nama,i,flush=True)
def waktu(k):
    """waktu tiap kalimat: [(mulai, selesai), ...]"""
    return [(q['mulai'],q['selesai']) for q in json.load(open(SUARA+f'a{k:02d}-waktu.json'))]
