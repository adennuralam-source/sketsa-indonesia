"""Adegan 14, "Lumbung Desa": kejutan kedua, gambar paling besar di episode ini."""
import sys,pathlib; _K=pathlib.Path(__file__).resolve().parents[3]; sys.path[:0]=[str(_K/'kode'),str(_K/'episode/02/kode')]
from gudang3d import *
DUR=20.2; T=waktu(14); L=Layar(); K=semua(SEN); EM='#FFD35D'
def abu(simpan_=None):
    """seluruh layar jadi hitam putih, kecuali segi empat tambalan di topi"""
    L.s.flush(); a=L.a; g=cv2.cvtColor(a,cv2.COLOR_BGRA2GRAY); g=cv2.convertScaleAbs(g,alpha=1.15,beta=-12); b=cv2.merge([g,g,g,a[...,3]])
    if simpan_ is not None: m=np.zeros((H,W),np.uint8); cv2.fillConvexPoly(m,np.int32(simpan_),255); cv2.copyTo(a.copy(),m,b)
    a[:]=b; L.s.mark_dirty()
def s_hening(t):
    pc=.38; z=antara(t,(0,1.05),(.75,1.12),(1.75,1.72)); fy=antara(t,(0,560),(.75,560),(1.75,330)); g=goncang(t,pc,10,.25); br=ss(.45,.85,t); kk=.62
    L.c.save()
    with L.kamera(1.06+.02*t,960,540): L.tempel(BG('samping',terang=.9),W/2,H/2)
    with L.kamera(z,960,fy,*g):
        y=1040+(1-br)*(1462-1196)*kk; K['sm'].gambar(L,960,y,kk,.4,'kedip' if t<.7 else 'biasa',kaki=br>.4,gepeng=lerp(.88,1,br),angin=.3,bayang=br>.9,pensil=True)
        if t<pc: L.tempel(teks('43.000',210,'#F4F1E8','#3C444B'),960,230,1.05,-.02+.02*sin(t*60),byg=(14,20,.45))
        else:
            u=t-pc; r=np.random.default_rng(4); gb=teks('43.000',210,'#F4F1E8','#3C444B')
            for i in range(12):
                gx,gy=(i%6-2.5)*gb.w/6,(i//6-.5)*gb.h/2; c=L.c; c.save(); vx,vy=(gx*3.2+r.uniform(-200,200)),r.uniform(-900,-200); c.translate(960+gx*1.05+vx*u,230+gy*1.05+vy*u+1700*u*u); c.rotate(r.uniform(-9,9)*u); c.rectangle(-gb.w/12-3,-gb.h/4-3,gb.w/6+6,gb.h/2+6); c.clip(); L.tempel(gb,-gx,-gy); c.restore()
    if t>.62:
        q=[(960+(a)*kk,1040+(b-1462)*kk+ -2.4*kk*sin(.88)) for a,b in((-62,58),(68,40),(80,152),(-46,176))]; abu([(W/2+z*(x-960)+g[0],H/2+z*(y-fy)+g[1]) for x,y in q])
def s_kartu(t):
    G=JUDUL_JURUS2(); u=t-1.75; v=t-3.70; g=goncang(t,1.83,16,.3); g2=goncang(t,3.80,34,.6); L.tempel(SINAR('sinar_jurus','#C63A1E','#E8662A'),960+g[0]+g2[0],560+g[1]+g2[1],1.32,(t-3.2)*.07)
    if v>0: L.tempel(G[2],960+g2[0],1100,lerp(.8,1.02,lewat(v/.4)),0,.92)
    cepat(L,t,960,560,40,640,.35,'#FFD79A'); q=lin(0,.10,u); L.tempel(G[0],960+g2[0],250+g2[1]+g[1],1+1.6*(1-q),-.03,q)
    if v>0: q=lin(0,.10,v); L.tempel(G[1],960+g2[0],570+g2[1],1.+2.0*(1-q),-.025,q); 
    if 0<v-.10<.07 or 0<u-.10<.06: L.tabir('#FFFFFF',.7)
@lru_cache(None)
def JUDUL_JURUS2():
    z=LUMBUNG().a; im=np.zeros_like(z); im[...,3]=z[...,3]; im[...,0]=z[...,3]*.05; im[...,1]=z[...,3]*.06; im[...,2]=z[...,3]*.18; s_=Gbr.__new__(Gbr); s_.a=im; s_.h,s_.w=z.shape[:2]; s_.j=(550,1150); s_.k=1.25; s_.T=None; s_.B=None; return teks('JURUS GAMBAR ULANG',150,'#FFD35D',None,22),teks('LUMBUNG DESA',330,'#FFF7E2',None,38),s_
PT=lambda x,z,y=24.: KD(x,y,z)
def _rangka():
    """garis emas: lumbung tumbuh dari tiangnya"""
    o=[]; A=lambda p,a,b,tb=11:o.append([p,tb,EM,a,b]); 
    A([PT(0,0),PT(0,4.5),PT(0,9.8)],5.55,6.15,18)
    for i,x in enumerate((-3.2,3.2,-6.4,6.4)): A([PT(0,.2),PT(x*.6,.1),PT(x,0)],7.0+i*.16,7.3+i*.16); A([PT(x,0),PT(x,3.),PT(x,5.6)],7.3+i*.2,7.8+i*.2,15)
    A([PT(-7.6,5.7),PT(0,5.7),PT(7.6,5.7)],8.2,8.7,15); A([PT(7.4,5.7),PT(7.9,9),PT(8.1,11.2)],8.7,9.1); A([PT(-7.4,5.7),PT(-7.9,9),PT(-8.1,11.2)],8.7,9.1)
    for i,x in enumerate(np.linspace(-6,6,9)): A([PT(x,5.8),PT(x*1.04,8.5),PT(x*1.07,11.1)],9.0+i*.05,9.35+i*.05,7)
    A([PT(-1.3,5.7),PT(-1.3,9.4),PT(1.3,9.4),PT(1.3,5.7)],9.3,9.7,10); A([PT(-1.1,5.6),PT(-1.7,0)],9.4,9.7); A([PT(1.1,5.6),PT(1.7,0)],9.4,9.7); [A([PT(-1.2-.06*j,4.9-j*.8),PT(1.2+.06*j,4.9-j*.8)],9.55+j*.05,9.65+j*.05,8) for j in range(6)]
    A([PT(-10.4,10.4),PT(-6,15.),PT(0,17.6),PT(6,15.),PT(10.4,10.4),PT(0,11.6),PT(-10.4,10.4)],9.7,10.5,17); [A([PT(x,11.2-.05*abs(x)),PT(x*.62,14.4),PT(x*.4,17.2-abs(x)*.1)],10.1+i*.03,10.5+i*.03,7) for i,x in enumerate(np.linspace(-8.5,8.5,11))]
    return Nyala(o,True)
RG=_rangka()
def s_tiang(t):
    tb=5.42; g=goncang(t,tb,20,.4); g2=goncang(t,10.62,24,.5); z=antara(t,(4.75,1.5),(5.4,1.42),(6.2,1.62),(7.0,1.45),(9.4,1.12),(10.6,1.0)); fx=antara(t,(4.75,760),(6.4,820),(8.6,960)); fy=antara(t,(4.75,640),(5.4,640),(6.2,470),(7.0,470),(9.4,520),(10.6,540)); p=Pentas(L,z,fx,fy,g[0]+g2[0],g[1]+g2[1],par=1.); tr=ss(5.5,6.2,t)
    with p.depan():
        L.tempel(BG('depan'),W/2,H/2); L.tabir('#0B0A14',.45*(1-.4*ss(8,10.4,t))); X,Y=PT(0,5); L.tempel(KABUT(128,EM),X,Y,3.0+2*ss(7,10.6,t),0,.75*tr*(.9+.1*sin(t*9)),sy=1.3,op=12); RG.gambar(L,t,denyut=.25)
        r=np.random.default_rng(5)
        for i in range(int(90*tr)): f=r.uniform(0,6); v=(t*r.uniform(.25,.6)+f)%1; a=r.uniform(-1,1); L.bulat(X+a*(60+500*v),Y+330-760*v,r.uniform(2,6),r.uniform(2,6),EM,al=(1-v)*.9)
        if t<8.6:
            a=ss(5.25,tb,t); x=antara(t,(4.75,430),(5.3,640)); lk=(t*2.6)%1 if t<5.3 else None; kn=(lerp(380,330,a),lerp(640,1010,a)) if t<tb else (lerp(330,390,ss(tb+.05,6.1,t)),lerp(1010,330,ss(tb+.05,6.1,t)))
            K['sb'].gambar(L,x,1000,.42,t,langkah=lk,angin=2.2,pensil=False,kanan=kn,pegang=None,depan=None); b=PENSIL_T(SEN); X2,Y2=x+kn[0]*.42,1000+(kn[1]-1462)*.42; L.tempel(b,X2,Y2,.42,lerp(-2.6,1.0,a) if t<tb else lerp(1.0,-1.0,ss(tb+.05,6.1,t)))
        bintang(L,930,850,t-tb,.42)
    if t<5.45: cepat(L,t,960,760,46,420,.6,'#FFE9B0')
    if 0<t-10.62: L.tabir('#FFF6D8',ss(10.62,10.95,t))
KL_=[KU(-20.4,12.8,14.1),KU(-10,12.8,18.),KU(0,12.8,22.),KU(10,12.8,18.),KU(20.4,12.8,14.1)]
def lumbung_udara(L,naik,al=1.):
    """naik 0..1: keluar dari atap gudang"""
    dy=(1-naik)*620; c=L.c; c.save(); q=[(x+6*sin(i*9),y+ (14 if i%2 else -10)) for i,(x,y) in enumerate(_zig())]; c.move_to(-200,-900); [c.line_to(*v) for v in [(q[0][0]-260,q[0][1])]+q+[(q[-1][0]+420,q[-1][1])]]; c.line_to(2300,-900); c.close_path(); c.clip(); L.tempel(LAP('lumbung','l',(1.10,1.02,.92)),W/2,H/2+dy,al=al); c.restore()
@lru_cache(None)
def _zig():
    o=[]
    for a,b in zip(KL_,KL_[1:]): o+=[(lerp(a[0],b[0],i/5),lerp(a[1],b[1],i/5)) for i in range(5)]
    return o+[KL_[-1]]
def langit_emas(L,t,al):
    X,Y=KU(0,30,40); c=L.c; c.save(); c.translate(X,Y); c.rotate(t*.05); c.set_operator(12)
    for i in range(16): a=i*pi/8; g=ca.RadialGradient(0,0,60,0,0,1300); g.add_color_stop_rgba(0,1,.80,.36,.34*al); g.add_color_stop_rgba(1,1,.70,.3,0); c.set_source(g); c.move_to(0,0); c.line_to(1500*cos(a),1500*sin(a)); c.line_to(1500*cos(a+.17),1500*sin(a+.17)); c.close_path(); c.fill()
    c.restore(); L.tempel(KABUT(128,'#FFC95A'),X,Y,7.5,0,.34*al,op=12)
def serpih(L,t,t0,n=46,benih=3,k=1.):
    """seng atap beterbangan"""
    u=t-t0
    if not 0<u<3.2: return
    r=np.random.default_rng(benih); Z=_zig()
    for i in range(n): x,y=Z[r.integers(0,len(Z))]; vx,vy=r.uniform(-520,520)*k,-r.uniform(300,1100)*k; X,Y=x+vx*u,y+vy*u+620*u*u; q=r.uniform(0,6)+u*r.uniform(-7,7); l_,b=r.uniform(9,28)*k,r.uniform(5,13)*k; c_,s_=cos(q),sin(q); L.garis([(X+c_*a*l_-s_*e*b,Y+s_*a*l_+c_*e*b) for a,e in((-1,-1),(1,-.8),(.9,1),(-1,.8))],5,HITAM,tutup=True,isi=('#6A6F78','#8A5A44','#4C525B')[i%3],halus=False)
def s_udara(t,naik=None):
    TN=((13.62,.26),(14.42,.52),(15.55,1.)); nk=0
    for (a,v),b in zip(TN,(0,.26,.52)): nk=lerp(b,v,lewat((t-a)/.22,1.2)) if t>a else nk
    gg=[goncang(t,a+.05,k_,.6) for (a,_),k_ in zip(TN,(20,24,50))]+[(2.4*sin(t*57)*(11.4<t<13.6),2.4*cos(t*49)*(11.4<t<13.6))]; z=antara(t,(10.95,1.30),(13.4,1.42),(13.7,1.30),(15.5,1.24),(15.8,1.14),(20.2,1.21)); fx=antara(t,(10.95,900),(15.5,900),(15.8,858)); fy=antara(t,(10.95,560),(15.5,470),(15.8,500),(20.2,490)); L.isi('#F0A070')
    with L.kamera(z*1.03,fx,fy,sum(q[0] for q in gg),sum(q[1] for q in gg)):
        L.tempel(BG('udara','l',terang=1.02,mekar=.22),W/2,H/2); em=ss(15.5,16.2,t); langit_emas(L,t,em)
        if t>11.2:                                                                       # atapnya retak, cahaya keluar
            a=ss(11.2,13.4,t); Z=_zig(); [L.garis(Z[8:14],w_,EM,al_*a) for w_,al_ in((60,.10),(34,.16),(16,.5),(6,1.))]; [L.garis([Z[i],(Z[i][0]+(-1)**i*34*a,Z[i][1]-56*a),(Z[i][0]+(-1)**i*16*a,Z[i][1]-108*a)],7,EM,a) for i in(8,10,12,13)]
        lumbung_udara(L,nk) if nk>0 else None
        if nk>0:
            Z=_zig(); a0,a1=(6,15) if nk<.3 else (3,18) if nk<.6 else (0,21)
            rr=np.random.default_rng(6)
            for i in range(a0*2,min(a1,len(Z)-1)*2): j=i//2; x,y=lerp(Z[j][0],Z[j+1][0],(i%2)/2),lerp(Z[j][1],Z[j+1][1],(i%2)/2); h,ln,wd=(12+46*((i*37)%11)/11,(-26+52*((i*53)%13)/13),(8+12*((i*29)%7)/7)); L.garis([(x-wd,y+20),(x+ln-5,y-h),(x+ln+6,y-h*.8),(x+wd,y+20)],3.5,'#2A2A30',tutup=True,isi=('#8D95A0','#A36F5E','#747C87')[i%3],halus=False)
        for (a,_),n,k_ in zip(TN,(24,30,70),(.7,.8,1.25)): serpih(L,t,a,n,int(a*7),k_); debu(L,900,430,t-a,.9*k_,12,int(a*3),'#D9B48A',380,1.5)
        if em>0:
            r=np.random.default_rng(8)
            for i in range(120): f=r.uniform(0,9); v=(t*r.uniform(.12,.3)+f)%1; L.bulat(r.uniform(100,1750),900-1000*v,r.uniform(1.6,4.6),r.uniform(1.6,4.6),EM,al=em*sin(pi*v)*.95)
    bunyi_(L,'duar',1450,270,t-15.62,1.35,.08,1.1); L.tabir('#FFF6D8',1-ss(10.95,11.4,t))
    if 0<t-15.55<.07: L.tabir('#FFFFFF',.8)
def gambar(t):
    (s_hening if t<1.75 else s_kartu if t<4.75 else s_tiang if t<10.95 else s_udara)(t); L.s.flush(); return L.a
if __name__=='__main__':
    if sys.argv[1]=='foto': X=sys.argv[2:]; foto(gambar,X,'a14',False); lembar_foto('a14',X)
    else: rekam(gambar,'a14',DUR,int(sys.argv[2]),int(sys.argv[3]),boil=False)
