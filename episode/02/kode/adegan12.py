"""Adegan 12, "Tujuh kali panen": sepi sesudah kalah."""
import sys,pathlib; _K=pathlib.Path(__file__).resolve().parents[3]; sys.path[:0]=[str(_K/'kode'),str(_K/'episode/02/kode')]
from gudang3d import *
DUR=22.4; T=waktu(12); L=Layar(); K=semua(((.74,.66,.72),(1.,.6,.28),.5)); GR=((.80,.72,.76),(1.,.6,.28),.4)
def berserak(L,seed=2):
    r=np.random.default_rng(seed); [L.tempel(KRS(),x,y,k,q) for x,y,k,q in((250,900,.62,.3),(1560,930,.66,-.5),(1760,1010,.72,1.2),(90,1030,.7,-1.1),(1330,850,.5,.9))]; [L.tempel(GABAH(i),r.uniform(0,W),r.uniform(850,1075),r.uniform(.5,.9),r.uniform(0,6)) for i in range(170)]
def s_a(t):
    u=t; ang=ss(2.4,3.0,t)*(1-ss(3.5,3.8,t))+ss(4.4,4.9,t)*(1-ss(5.3,5.6,t)); gt=ang*sin(t*44)*2.6; p=Pentas(L,antara(t,(0,1.10),(6.9,1.30)),900,620)
    with p.latar(): L.tempel(BG('samping',terang=.80),W/2,H/2); sinar(L,t,.42); L.tabir('#1A1420',.22)
    with p.depan():
        berserak(L); terbaring(L,K['sm'],1430,815-14*ang,.54,t,'kedip' if t<1.9 else 'meringis' if ang>.2 else 'sedih',-1,.80)
        L.tempel(teks('43.000',210,'#F4F1E8','#3C444B'),1235+gt,690-12*ang+gt,.62,-.03,al=ss(1.6,2.2,t)*.95,byg=(12,18,.4)) if t>1.6 else None
        L.tempel(PENSIL(GR),330,1000,.60,.10+pi,byg=(4,8,.5),j=(787,75))
    motes(L,t,130,.9,'#D9C09A',7,-34,1.3); L.tabir('#C9A982',.75*(1-ss(0,1.6,t)))
def s_b(t):
    u=t-6.75; L.tempel(BG('lantai',terang=1.05),W/2,H/2,1.06+.012*u); L.tabir('#1A1420',.15); r=np.random.default_rng(4); [L.tempel(GABAH(i),r.uniform(0,W),r.uniform(0,H),r.uniform(.6,1.1),r.uniform(0,6),byg=(3,4,.4)) for i in range(46)]
    q=antara(t,(7.0,0),(8.6,1),(9.2,.82),(10.2,1.02),(11.0,.9)); gt=(q>.8)*sin(t*50)*1.8; hx_,hy=640+110*q+gt,600+gt*.6; ku=K['sm'].ku
    L.tempel(PENSIL(GR),1130,560,.92,pi-.10,byg=(12,18,.45))
    j_=[(hx_-60,hy+10),(hx_-420,hy+80),(-300,hy+330)]; L.garis([(x+10,y+22) for x,y in j_],196,'#120A08',.35); L.garis(j_,196,HITAM); L.garis(j_,160,tuple_hex(ku)); 
    for i,(dy,ln) in enumerate(((-66,150),(-22,196),(22,176),(62,130))): L.garis([(hx_-30,hy+dy),(hx_+ln*(1 if i!=1 else 1.06),hy+dy*1.05+8)],66,HITAM); 
    L.bulat(hx_-40,hy,112,104,tuple_hex(ku),18)
    for i,(dy,ln) in enumerate(((-66,150),(-22,196),(22,176),(62,130))): L.garis([(hx_-30,hy+dy),(hx_+ln*(1 if i!=1 else 1.06),hy+dy*1.05+8)],34,tuple_hex(ku))
    L.garis([(hx_-70,hy+88),(hx_+20,hy+150)],64,HITAM); L.garis([(hx_-70,hy+84),(hx_+20,hy+148)],32,tuple_hex(ku))
    if t>8.7: a=lin(8.7,9.2,t); x0,x1=870,1110; [L.garis([(x0+i*34,760),(x0+i*34+18,760)],8,'#F4E3C0',.9) for i in range(int(8*a))]; L.garis([(x0,740),(x0,780)],8,'#F4E3C0',.9); a>=1 and L.garis([(x1+26,740),(x1+26,780)],8,'#F4E3C0',.9); L.tempel(teks('SATU LANGKAH',74),1000,860,lewat((t-9.25)/.3) if t>9.25 else 0,-.02,byg=(8,12,.35))
    motes(L,t,40,.5,'#D9C09A',8,-20); v=np.hypot(0,0); L.tabir('#0C0808',.12)
def tuple_hex(c): return '#%02X%02X%02X'%tuple(int(round(v*255)) for v in c)
def s_c(t):
    u=t-11.35; p=Pentas(L,1.12+.05*u,1000,640,par=.6)
    with p.latar(): L.tempel(BG('samping',terang=.74),W/2,H/2); sinar(L,t,.35); L.tabir('#1A1420',.28)
    with p.depan():
        retak(L,900,985,1,1.5,11,4,gepeng=.25); sg=6*abs(sin(t*3.4)); rebah(L,K['mt'],420,930-sg*.5,.80,t,'nangis',1.,1); L.tempel(teks('11.000.000',190,'#F4F1E8','#3C444B'),700,735-sg,.90,-.02,byg=(14,20,.45))
        for i in range(3):                                                             # air mata
            v=((t-11.6)*.62+i*.36)%1
            if t>11.6: X=1132; Y=935+80*v*v; L.garis([(X,Y-26),(X+15,Y+8),(X,Y+24),(X-15,Y+8)],8,HITAM,tutup=True,isi='#73C2EA',al=1-ss(.8,1,v))
        L.bulat(1132,1030,70*ss(12,15,t),12*ss(12,15,t),'#73C2EA',0,al=.55)
    motes(L,t,60,.6,'#D9C09A',9,-20)
@lru_cache(None)
def KARTU_P(i):
    M=Layar(560,470); m=Tokoh('mt','#7FA3BC','#8F5B3A',.9); M.isi('#E9E0C8'); M.garis([(-20,400),(580,396),(580,500),(-20,500)],8,HITAM,tutup=True,isi='#B9AE90',halus=False); timbangan(M,395,402,.40,.20,lambda L:karung(L,0,12,.34,byg=False),lambda L:L.tempel(BATU('10'),0,8,1.1)); rt='senang' if i==0 else 'biasa' if i<3 else 'sedih'; b=i/6; m.gambar(M,140,418,.265*(1-.05*b),.4,rt,(-120,980),(250,900+60*b),miring=.02+.17*b,kepala=(10*b,14*b,.12*b),gepeng=1-.10*b); M.garis([(8,8),(552,8),(552,462),(8,462)],15,HITAM,tutup=True,halus=False); M.s.flush(); g=Gbr(M.a[...,[2,1,0,3]].copy()); return g
PS=[(330,300),(750,270),(1170,290),(1590,275),(540,720),(960,750),(1380,725)]
def s_d(t):
    L.tempel(BG('lantai',terang=.62),W/2,H/2,1.06); L.tabir('#15121C',.42); T0=[16.62+i*.30 for i in range(7)]; T1=[18.95+i*.27 for i in range(7)]; gg=[goncang(t,q,7,.16) for q in T1]; z=1.+.012*(t-16.4)
    with L.kamera(z,960,520,sum(q[0] for q in gg),sum(q[1] for q in gg)):
        for i,(x,y) in enumerate(PS):
            u=t-T0[i]
            if u>0: q=lewat(u/.25); L.tempel(KARTU_P(i),x,y,.80*q,(-.05,.03,-.02,.045,.035,-.03,.05)[i],byg=(12,18,.5)); L.tempel(teks(f'PANEN {i+1}',58,kertas='#FFC928'),x-120,y-176,q,-.06,byg=(6,9,.35))
            v=t-T1[i]
            if v>-.1: w_=lin(-.1,.04,v); L.tempel(teks('KURANG',112,'#F4F1E8','#8E1F16' if 0 else '#3C444B'),x+30,y+60,.95*(1+1.3*(1-w_)**2),-.12+.03*(i%3),w_,byg=(8,12,.45))
    L.tabir('#0C0808',ss(21.7,22.35,t)*.9)
def gambar(t):
    (s_a if t<6.75 else s_b if t<11.35 else s_c if t<16.4 else s_d)(t); L.s.flush(); return L.a
if __name__=='__main__':
    if sys.argv[1]=='foto': X=sys.argv[2:]; foto(gambar,X,'a12',False); lembar_foto('a12',X)
    else: rekam(gambar,'a12',DUR,int(sys.argv[2]),int(sys.argv[3]),boil=False)
