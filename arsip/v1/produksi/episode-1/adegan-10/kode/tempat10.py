"""Tempat 3D adegan 10: bagian dalam truk warung dari tiga sudut. Ruangnya sama dengan dalam_truk() di desain/kode/tempat/tempat.py, ditambah serat papan, tikar anyam, gantungan, dan uap dapur supaya kuat dilihat dari dekat.
Pakai: KODE=... UKURAN=2880x1260 INTI=4 python3 tempat10.py <lebar|meja|depan> 1 <sampel>. Hasil: <nama>.png dan <nama>_z.exr"""
import os
a,b=open(os.environ['KODE']+'/tempat/tempat.py').read().split('globals()[nama]()\n')
k="SENJA(.9); kamera((0,-2.2,1.55),0,56,.0)"; assert k in a; a=a.replace(k,"SENJA(.9); tambahan()")
q="kotak(T,g*L/2,y,0,.08,.2,1.12"; assert q in a
T10='''
UK0,UK1=[int(v) for v in os.environ.get('UKURAN','1920x1080').split('x')]
def tambahan():   # serat papan di dinding belakang, lantai, meja masak, dan meja pelanggan. Warnanya sama dengan papan polosnya
    T=Tumpuk(mat('serat')); g=np.random.default_rng(10); U,KN=A([.23,.10,.42]),A([.80,.48,.07]); L=8.4; Y=6.4
    for i in range(42):
        x=-L/2+(i+.5)*L/42; jd=-2.9<x<1.2; c=U*1.25*g.uniform(.92,1.1); d=KN*1.22*g.uniform(.92,1.08); papan(T,x,Y-.045,.02,.19,1.08,d,7,40)
        if jd: papan(T,x,Y-.045,2.36,.19,.62,c,7,30)
        else: papan(T,x,Y-.045,1.16,.19,1.82,c,7,60)
    for i in range(12): x=-3.0+i*.392; papan(T,x+.19,5.368,.03,.375,.82,KAYU*1.5*1.3*g.uniform(.92,1.12),9,34)
    m=30; lb=(L+.2)/m
    for i in range(m):   # lantai memanjang ke belakang
        x=-(L+.2)/2+(i+.5)*lb; nx,ny=9,130; aa,bb=np.meshgrid(np.linspace(-.5,.5,nx),np.linspace(0,1,ny)); u=aa*lb*.97; y0,y1=.5,6.38; qq=x*7.3; LL=y1-y0; s=fbm((u+qq)*26,bb*LL*.9+qq,4); w=fbm((u+qq)*5,bb*LL*2.2+qq*3,3); r=(.58+.60*s+.28*w)*np.where(np.abs(aa)>.46,.45,1); j=np.arange((ny-1)*nx).reshape(ny-1,nx)[:,:-1].ravel()
        T.tambah(np.c_[x+u.ravel(),y0+(bb*LL).ravel(),np.full(u.size,.006)-.004*(np.abs(aa.ravel())>.46)],np.c_[j,j+1,j+nx+1,j+nx].tolist(),A([.34,.18,.08])*1.25*g.uniform(.85,1.2)*r.reshape(-1,1))
    for X in(-2.7,2.55):   # daun meja: tiga papan melintang, muka depan dan atas
        for i in range(3):
            y0=3.56+i*.262; ny,nx=7,90; aa,bb=np.meshgrid(np.linspace(0,1,nx),np.linspace(-.5,.5,ny)); u=(aa-.5)*1.7; v=bb*.255; s=fbm(u*.9+i*5+X,(v+i)*26,4); w=fbm(u*2.2+i*3,(v+i*7)*5+X,3); r=(.60+.60*s+.28*w)*np.where(np.abs(bb)>.46,.5,1); j=np.arange((ny-1)*nx).reshape(ny-1,nx)[:,:-1].ravel()
            T.tambah(np.c_[X+u.ravel(),y0+.13+v.ravel(),np.full(u.size,.7935)],np.c_[j,j+1,j+nx+1,j+nx].tolist(),A([.55,.28,.11])*1.2*r.reshape(-1,1))
        aa,bb=np.meshgrid(np.linspace(-.5,.5,90),np.linspace(0,1,5)); u=aa*1.7; r=.60+.60*fbm(u*.9+X,bb*2.+4,4); j=np.arange(4*90).reshape(4,90)[:,:-1].ravel(); T.tambah(np.c_[X+u.ravel(),np.full(u.size,3.546),.72+.07*bb.ravel()],np.c_[j,j+1,j+91,j+90].tolist(),A([.55,.28,.11])*1.15*r.reshape(-1,1))
    T.jadi(); K=Tumpuk(mat('barang'),True)   # gantungan dapur di atas jendela: panci dan cabai
    tabung(K,[[-3.0,6.24,2.62],[1.3,6.24,2.62]],.018,GELAP*1.5,8)
    for x,w,h,r_ in((-2.62,A([.62,.63,.66]),.34,.15),(-2.18,A([.10,.10,.11]),.26,.12)): tabung(K,[[x,6.2,2.62],[x,6.2,2.62-h]],.014,GELAP*1.6,8); tabung(K,[[x,6.21,2.62-h-r_],[x,6.17,2.62-h-r_]],r_,w,26)   # panci tergantung
    for i in range(26): z=2.56-.022*i; an=g.uniform(0,6.28); tabung(K,[[.78,6.2,z],[.78+.05*math.cos(an),6.2+.03*math.sin(an),z-.05],[.78+.07*math.cos(an),6.2+.04*math.sin(an),z-.13]],[.016,.018,.004],A([.12,.34,.07]) if i%3 else A([.66,.36,.05]),6)
    K.jadi()
    kamera(*{'lebar':((0,-2.2,1.55),0),'meja':((-1.8,1.0,1.28),0),'depan':((.75,.55,1.32),0)}[SUDUT],_sud(UK0),0)
SUDUT=nama
def lebar(): dalam_truk()
def meja(): dalam_truk()
def depan(): dalam_truk()
'''
exec(compile(a+T10+'globals()[nama]()\n'+b,'tempat10','exec'))
