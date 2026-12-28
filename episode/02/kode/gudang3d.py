"""Gudang 3D: gambar Blender dipoles, timbangan raksasa yang bisa bergerak, cahaya, debu."""
import sys,pathlib; _K=pathlib.Path(__file__).resolve().parents[3]; sys.path[:0]=[str(_K/'kode'),str(_K/'episode/02/kode')]
from tokoh import *
SEN=((.92,.76,.70),(1.,.60,.26),.62)                                                    # tokoh kena cahaya senja dari belakang
class Kam3:
    """proyeksi titik 3D Blender ke layar 1920x1080"""
    def __init__(s,dari,ke,lensa): d=np.array(dari,float); f=np.array(ke,float)-d; f/=np.linalg.norm(f); r=np.cross(f,(0,0,1.)); r/=np.linalg.norm(r); s.d,s.f,s.r,s.u,s.k=d,f,r,np.cross(r,f),lensa/36*W
    def __call__(s,x,y,z): v=np.array((x,y,z),float)-s.d; e=v@s.f; return W/2+s.k*(v@s.r)/e,H/2-s.k*(v@s.u)/e
    def skala(s,x,y,z): return s.k/((np.array((x,y,z),float)-s.d)@s.f)
KD=Kam3((0,-15.5,4.6),(0,22,7.6),23); KU=Kam3((-47,-74,41),(13,30,24),24); KL=Kam3((-9.,-60,2.6),(3.,0,12.2),25)
YT,ZT,RT=13.,14.6,8.6
LG=1920
def poles(f,terang=1.,jenuh=1.12,kontras=1.12,hangat=(1.03,1.,.96),mekar=.55,vinyet=.34):
    a=cv2.imread(f)[...,::-1].astype(np.float32)/255; h,w=a.shape[:2]; l=a@np.float32([.3,.59,.11]); a=np.clip(l[...,None]+(a-l[...,None])*jenuh,0,1)**kontras*terang*np.float32(hangat); q=cv2.resize(np.clip(a-.62,0,1),(w//8,h//8),interpolation=cv2.INTER_AREA); b=cv2.resize(cv2.GaussianBlur(q,(0,0),w/8/26)+.7*cv2.GaussianBlur(q,(0,0),w/8/9),(w,h)); a=a+b*mekar*2.2; y,x=np.mgrid[0:h,0:w].astype(np.float32); a*=1-vinyet*np.clip(np.hypot(x/w-.5,(y/h-.5)*.85)*1.6-.42,0,1)[...,None]; n=derau(h,w,1.2,3).astype(np.float32); a+=n[...,None]*.012; return Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8))
def _lb(nama,awal): return LG if os.path.exists(f'{B3D}{awal}_{nama}_{LG}.png') else 640
def _bg(nama,awal='g',**k): lb=_lb(nama,awal); f=f'{B3D}{awal}_{nama}_{lb}.png'; g=Gbr(simpan(f'{awal}_{nama}_{lb}',lambda:poles(f,**k))); g.k=W/g.w; return g
BG=lru_cache(None)(lambda n,awal='g',**k:_bg(n,awal,**k))
@lru_cache(None)
def LAP(n,awal='g',kali=(1.08,1.02,.94)):
    im=Image.open(f'{B3D}{awal}_{n}_{_lb(n,awal)}.png').convert('RGBA'); g=Gbr(im); g.k=W/g.w; return g.warnai(kali)
PV=KD(0,YT,ZT+.4)
def timbang_raksasa(L,sudut=0.,kiri=None,kanan=None,kapan='semua',goyang=0.,orang=False):
    """sudut positif: sisi kanan turun. kiri/kanan(L,x,y,k): isi piring, k = piksel per meter"""
    k=KD.skala(0,YT,ZT); b=LAP('balok'); P=LAP('piring'); c=L.c; dl=(RT*cos(sudut),RT*sin(sudut)); jb=((PV[0]-0)/b.k,(PV[1]-0)/b.k); L.tempel(b,PV[0],PV[1],1,sudut,j=jb)
    for g,isi in((-1,kiri),(1,kanan)):
        ex,ey=PV[0]+g*dl[0]*k,PV[1]+(.4*k)+g*dl[1]*k; ax,ay=KD(0,YT,ZT-.2); c.save(); c.translate(ex,ey); c.rotate(goyang*g); dp=orang and g>0; (isi(L,0,KD(0,YT,4.42)[1]-ay+.2*k,k) if isi and not dp else None); L.tempel(P,0,0,1,j=(ax/P.k,(ay-.2*k)/P.k)); (isi(L,0,KD(0,YT,4.42)[1]-ay+.2*k,k) if isi and dp else None); c.restore()
def sinar(L,t,al=.5,warna='#FFB060'):
    """berkas cahaya dari jendela belakang"""
    for i,(x0,y0,x1,w0,w1) in enumerate(((420,470,-260,110,420),(960,430,760,120,520),(1500,470,1500,110,470),(1190,440,1380,60,300))):
        c=L.c; c.save(); g=ca.LinearGradient(x0,y0,x1,1080); q=al*(.8+.2*sin(t*.9+i*1.7)); g.add_color_stop_rgba(0,*hx(warna),.55*q); g.add_color_stop_rgba(.55,*hx(warna),.18*q); g.add_color_stop_rgba(1,*hx(warna),0); c.set_source(g); c.set_operator(12); c.move_to(x0-w0/2,y0); c.line_to(x0+w0/2,y0); c.line_to(x1+w1/2,1090); c.line_to(x1-w1/2,1090); c.close_path(); c.fill(); c.restore()
def motes(L,t,n=70,al=.7,warna='#FFE2A8',benih=5,naik=14,emas=1.):
    r=np.random.default_rng(benih); X,Y,S,F=r.uniform(-50,W+50,n),r.uniform(0,H,n),r.uniform(1.5,5.5,n)*emas,r.uniform(0,6,n)
    for x,y,s_,f in zip(X,Y,S,F): L.bulat(x+30*sin(t*.4+f),(y-naik*t*(1+s_*.3))%H,s_,s_,warna,al=al*(.4+.6*abs(sin(t*1.3+f))))
def angka(L,t_,x,y,u,k=1.,dari=-700,warna='#F4F1E8',kertas='#3C444B',uk=170):
    """angka utang jatuh dari atas. u=0 waktu mendarat"""
    q=lin(-.22,0,u); 
    if u>-.22: L.tempel(teks(t_,uk,warna,kertas),x,lerp(dari,y,q*q)+(9*math.exp(-u*9)*sin(u*60) if u>0 else 0),k,-.025*(1 if u<0 else 1),byg=(14,20,.45))
@lru_cache(None)
def JUDUL_JURUS(a,b,siluet=True):
    I=simpan('sinar_jurus',lambda:__import__('latar')._sinar('#C63A1E','#E8662A')).copy()
    if siluet: z=LUMBUNG().a; im=Image.fromarray(np.dstack([np.zeros(z.shape[:2]+(3,),np.uint8)+np.uint8([46,18,14]),z[...,3]])); im=im.resize((round(im.width*1.25),round(im.height*1.25)),Image.LANCZOS); I.alpha_composite(im,((I.width-im.width)//2,I.height-im.height-30))
    J=Image.new('RGBA',I.size,(0,0,0,0)); tulis(J,a,I.width/2,I.height/2-200,120,'#FFD35D',20,'#15110E'); tulis(J,b,I.width/2,I.height/2+30,300,'#FFF7E2',34,'#15110E'); I.alpha_composite(J); return Gbr(I)

class Pentas:
    """kamera dua lapis: latar bergerak lebih pelan dari tokoh"""
    def __init__(s,L,z=1.,fx=W/2,fy=H/2,dx=0,dy=0,par=.72,rot=0): s.L,s.q,s.p=L,(z,fx,fy,dx,dy,rot),par
    def latar(s): z,fx,fy,dx,dy,r=s.q; zz=1.065+(z-1)*s.p; m=W/2/zz; n=H/2/zz; X=W/2+(fx-W/2)*s.p*z/zz; Y=H/2+(fy-H/2)*s.p*z/zz; return s.L.kamera(zz,min(max(X,m+30),W-m-30),min(max(Y,n+18),H-n-18),dx*.8,dy*.8,r*.7)
    def depan(s): return s.L.kamera(*s.q)
def gudang_depan(L,t,sudut=0.,kiri=None,kanan=None,turun=0.,timb=True,al=.5,bg='depan',emas=0.,orang=False):
    b=BG(bg); L.tempel(b,W/2,H/2); sinar(L,t,al)
    if emas: bukaan(L,t,emas)
    if timb and turun>-1100: L.c.save(); L.c.translate(0,turun); timbang_raksasa(L,sudut+.006*sin(t*1.3),kiri,kanan,goyang=.012*sin(t*1.1),orang=orang); L.c.restore()
    motes(L,t,46,.55)
def batu_isi(n=3,k=.62): return lambda L,x,y,m:[L.tempel(BATU(('10','5','20')[i%3]),x+(i-(n-1)/2)*84,y+12,k*(1.,.86,1.15)[i%3]) for i in range(n)]
def karung_isi(n,k=.215): return lambda L,x,y,m:[L.tempel(KRS(),x+((i%4)-1.5)*56+(i//4)*28,y+12-(i//4)*50,k) for i in range(n)]
@lru_cache(None)
def KRS(): return KARUNG('').warnai(*SEN)
def rebah(L,tk,x,y,k,t,raut='nangis',u=1.,arah=1):
    """Pak Mitro tergencet: jatuh rebah. u 0..1"""
    c=L.c; c.save(); c.translate(x,y); c.scale(1,1-.34*u); c.rotate(arah*1.5*u); tk.gambar(L,-60*u*arah*0,0,k,t,raut,(-300,960),(300,900),bayang=False,napas=.4); c.restore()

def tinju(L,x,y,k,rot=0.,lengan=1200,ku='#DDA56B',lg='#7C848C',g=SEN):
    """kepalan raksasa Juragan. rot: arah lengan dari kepalan"""
    m=np.array(g[0]); K=tuple(np.clip(np.array(hx(ku))*m,0,1)); S=tuple(np.clip(np.array(hx(lg))*m,0,1)); c=L.c; c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); L.garis([(150,0),(lengan,20)],330,HITAM,halus=False); L.garis([(150,0),(lengan,20)],292,S,halus=False); L.garis([(190,-150),(190,150)],60,HITAM,halus=False); L.garis([(190,-140),(190,140)],30,'#C9A227',halus=False); L.garis([(-170,-110),(-60,-190),(110,-170),(170,-40),(150,120),(20,190),(-130,160),(-200,40)],19,HITAM,tutup=True,isi=K); [L.garis([(-190,-150+i*82),(-120,-172+i*82),(-10,-160+i*82),(10,-118+i*82),(-10,-78+i*82),(-120,-66+i*82),(-196,-90+i*82)],16,HITAM,tutup=True,isi=K) for i in range(4)]; L.garis([(-60,176),(-30,96),(70,60),(150,96),(130,170),(40,196)],16,HITAM,tutup=True,isi=K); c.restore()
@lru_cache(None)
def KABURBG():
    b=np.array(simpan(f"g_depan_{_lb('depan','g')}",lambda:None).convert('RGB').resize((W,H),Image.LANCZOS)); b=np.hstack([b,b[:,::-1]]); q=cv2.blur(np.hstack([b[:,-400:],b,b[:,:400]]),(241,5))[:,400:-400]; return Gbr(Image.fromarray(q),j=(0,H/2))
def lari_bg(L,x):
    """latar kabur bergerak cepat"""
    g=KABURBG(); x=-(x%g.w); [L.tempel(g,x*1.12+i*g.w*1.12,H/2,1.121) for i in range(2)]
GABAH=lambda i:BULIR(i%4,'#F2C860')
def tumpukan(L,x,y,k,u,arah=-1,benih=1,t=0.):
    """tiga lapis karung. u = detik sejak ditembus"""
    r=np.random.default_rng(benih)
    for lp in range(4):
        for i in range(4-lp):
            X,Y=(i-(3-lp)/2)*250*k,-lp*165*k; vx,vy,w_=arah*r.uniform(300,1300),-r.uniform(500,1500),r.uniform(-7,7)
            if u>0: X+=vx*u*k*1.4; Y+=(vy*u+1500*u*u)*k*1.2
            if u<1.6: L.tempel(KRS(),x+X,y+Y,.62*k,w_*max(0,u))
    if 0<u<1.8:
        for i in range(70): a,v=r.uniform(-pi,0),r.uniform(300,1500); L.tempel(GABAH(i),x+(cos(a)*v+arah*500)*u*k,y-250*k+(sin(a)*v*u+1300*u*u)*k,.9*k,r.uniform(0,6)+u*9)
def bintang(L,x,y,u,k=1.):
    if 0<u<.45: g=BENDA('percikan'); L.tempel(g,x,y,k*(1.2+2.2*lin(0,.12,u)),u*.8,1-ss(.2,.45,u))
def pecahan(L,x,y,u,k=1.,n=16,benih=6,w=('#6B4A30','#8A6242')):
    """papan lantai terlempar"""
    if not 0<u<1.6: return
    r=np.random.default_rng(benih)
    for i in range(n): a=r.uniform(-pi*.93,-pi*.07); v=r.uniform(500,1500)*k; X,Y=x+cos(a)*v*u,y+sin(a)*v*u+1500*k*u*u; q=r.uniform(0,6)+u*r.uniform(-9,9); l_,b=r.uniform(50,130)*k,r.uniform(16,34)*k; c_,s_=cos(q),sin(q); L.garis([(X+c_*a_*l_-s_*b_*b,Y+s_*a_*l_+c_*b_*b) for a_,b_ in((-1,-1),(1,-.7),(.8,1),(-1,.8))],8*k,HITAM,tutup=True,isi=w[i%2],halus=False)

def terbaring(L,tk,x,y,k,t,raut='kedip',arah=-1,gep=.80,**a):
    """Semeru rebah. arah -1: kepala di kiri"""
    c=L.c; L.bulat(x+arah*700*k,y+6,820*k,44*k,'#1A1008',al=.34); c.save(); c.translate(x,y); c.scale(1,gep); c.rotate(arah*1.52); tk.gambar(L,-arah*0-(260*k if arah<0 else -260*k),0,k,t,raut,bayang=False,angin=.25,pensil=False,**a); c.restore()

def bukaan(L,t,al=1.):
    """cahaya emas dari atap yang terbuka"""
    c=L.c; c.save(); c.set_operator(12); g=ca.LinearGradient(0,-60,0,980); g.add_color_stop_rgba(0,1,.82,.42,.62*al); g.add_color_stop_rgba(.6,1,.74,.34,.20*al); g.add_color_stop_rgba(1,1,.7,.3,0); c.set_source(g); c.move_to(560,-60); c.line_to(1360,-60); c.line_to(1700,1100); c.line_to(220,1100); c.close_path(); c.fill(); c.restore()
def debu(L,x,y,u,k=1.,n=9,benih=1,w='#D9C7A6',lebar=420,lama=.9):
    """asap debu lembut buat adegan 3D"""
    lama*=1.25
    if not 0<u<lama: return
    r=np.random.default_rng(benih); q=1-(1-u/lama)**2.6; gl='#%02X%02X%02X'%tuple(int(v*170) for v in hx(w)); m=n*3
    for i in range(m):
        a=(i+.5)/m*2-1; a+=r.uniform(-.1,.1); h=r.uniform(0,1); X=x+a*lebar*k*(.18+q); Y=y-(30+h*190*(1-.6*abs(a)))*k*q; R=(.45+1.15*q)*k*r.uniform(.7,1.3); L.tempel(KABUT(128,gl if i%3==0 else w),X,Y,R,0,(1-u/lama)**1.3*(.55 if i%3 else .40),sy=.8)
    for i in range(n*3): a,v=r.uniform(-pi,0),r.uniform(200,900)*k; X,Y=x+cos(a)*v*u*1.1,y+sin(a)*v*u*.8+900*u*u*k; L.bulat(X,Y,r.uniform(3,8)*k,None,w,al=1-u/lama)
