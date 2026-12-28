"""Gudang dari luar waktu senja. python3 luar.py <lebar> <sampel> <bagian...>  bagian: luar, udara, lumbung (kamera udara, tembus)"""
from alat3d import *
LB,SP=int(sys.argv[1]),int(sys.argv[2]); TG=LB*9//16; s=bersih(); dunia(s,(.16,.20,.42),(1.,.50,.22),1.0); s.view_settings.view_transform='Standard'; s.view_settings.exposure=.25; r=np.random.default_rng(9)
seng=bahan('seng',(.27,.29,.32),.55,.35,derau=.75,skala=.35,warna2=(.14,.085,.06),regang=(1,1,.25),bump=.1); atap=bahan('atap',(.21,.235,.27),.5,.45,derau=.8,skala=.25,warna2=(.16,.085,.05)); gelap=bahan('pintu',(.07,.08,.09),.6,.3); besi=bahan('besi',(.13,.145,.165),.5,.5); tanah=bahan('tanah',(.21,.165,.085),.95,derau=.9,skala=.16,warna2=(.09,.12,.035),bump=.3); padi=bahan('padi',(.62,.42,.10),.9,derau=.8,skala=.9,warna2=(.24,.22,.05),bump=.8); nyala=bahan('nyala',(1,.7,.3),.5,pancar=((1.,.60,.24),2.6))
kayu=bahan('kayu',(.42,.225,.10),.6,derau=.8,skala=1.6,warna2=(.17,.08,.03),regang=(1,1,.15),bump=.4); ijuk=bahan('ijuk',(.44,.27,.11),.95,derau=.85,skala=3.,warna2=(.17,.095,.04),regang=(3,3,.4),bump=.9); emas=bahan('emas',(.95,.62,.14),.35,.8)
kotak('t',0,0,-1,1400,1400,2,tanah)
hijau=bahan('hijau',(.20,.30,.06),.9,derau=.8,skala=.9,warna2=(.08,.15,.03),bump=.8)
for ix in range(-9,13):
    for iy in range(-5,16):
        x,y=ix*38+r.uniform(-3,3),iy*26+r.uniform(-2,2); d=x*.4612-y*.887                                       # jarak ke deretan gudang
        if (abs(y-.52*x)<46 and x>-34) or (-30<x<42 and -100<y<70) or (x>-20 and y<.52*x-4 and y>.52*x-70): continue
        kotak('p',x,y,.3,34,22.5,.8,padi if r.random()<.62 else hijau,bevel=.2)
def gudang(cx,cy,w=40,p=62,h=14,rb=22,pintu=True):
    m=int(w*4); u=np.linspace(-w/2,w/2,m); gl=.09*np.sin(u*10); tp=h+(rb-h)*(1-abs(u)/(w/2))
    for yy,g in((cy,1),(cy+p,-1)): V=np.r_[np.c_[cx+u,yy+gl,np.zeros(m)],np.c_[cx+u,yy+gl,tp]]; mesh('d',V,[(i,i+1,m+i+1,m+i) for i in range(m-1)],seng)
    n=int(p*4); v=np.linspace(0,p,n); gs=.09*np.sin(v*10)
    for g in(-1,1):
        V=np.r_[np.c_[cx+g*w/2+gs,cy+v,np.zeros(n)],np.c_[cx+g*w/2+gs,cy+v,np.full(n,h)]]; mesh('s',V,[(i,i+1,n+i+1,n+i) for i in range(n-1)],seng)
        V=np.r_[np.c_[np.full(n,cx),cy-1.6+v*(p+3.2)/p,rb+.1+gs*.8],np.c_[np.full(n,cx+g*(w/2+1.6)),cy-1.6+v*(p+3.2)/p,h-.65+gs*.8]]; o=mesh('a',V,[(i,i+1,n+i+1,n+i) for i in range(n-1)],atap); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.22
        a,b=(cx,cy-1.6,rb+.1),(cx+g*(w/2+1.6),cy-1.6,h-.65); tabung('l',a,b,.34,besi,n=8)
    if pintu: kotak('pt',cx,cy-.12,4.6,15,.2,9.2,nyala); [kotak('dp',cx+g*11.6,cy-.5,4.6,7.6,.4,9.4,gelap,bevel=.05) for g in(-1,1)]; kotak('ls',cx,cy-.45,9.5,24,.7,.5,besi); lampu(s,'AREA',(cx,cy-1.5,5),(cx,cy-30,0),2600,(1.,.62,.28),9)
    for g in(-1,1): kotak('jd',cx+g*14.6,cy-.2,8.4 if pintu else 7,3.4,.3,2.4,nyala if pintu else gelap)
    n=60; a=np.linspace(0,2*np.pi,n,endpoint=False); R0,R1,z=2.5,2.05,15.3; V=np.r_[np.c_[cx+R0*np.cos(a),np.full(n,cy-.3),z+R0*np.sin(a)],np.c_[cx+R1*np.cos(a),np.full(n,cy-.3),z+R1*np.sin(a)]]; put=bahan('cap',(.85,.86,.88),.5); mesh('cp',V,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],put); kotak('c',cx,cy-.3,z,.22,.1,2.3,put); kotak('c',cx,cy-.3,z+.75,2.5,.1,.2,put); kotak('c',cx,cy-.3,z-1.15,1.2,.1,.2,put); [mesh('c',np.array([(cx+g*1.2+.55*math.cos(q),cy-.3,z-.25+.55*math.sin(q)) for q in np.linspace(np.pi,2*np.pi,14)]),[tuple(range(14))],put) for g in(-1,1)]
gudang(0,0)
for i in range(1,7): gudang(i*50,i*26,pintu=False)
mb,md=bahan('batang',(.13,.085,.055),.9),bahan('daun',(.045,.10,.025),.6)
def kelapa(x,y,t,lk):
    p=[(x+lk*u**2,y,t*u) for u in np.linspace(0,1,8)]
    for a,b in zip(p,p[1:]): tabung('b',a,b,.24,mb,.21,8)
    V=[];FF=[]
    for i in range(16):
        a=i*2.399; L_=r.uniform(3.8,5.); up=r.uniform(-.1,.7); d=np.array([math.cos(a),math.sin(a),0]); sd=np.array([-math.sin(a),math.cos(a),0]); k=len(V)
        for j in range(9): u=j/8; c_=np.array(p[-1])+d*L_*u+np.array([0,0,up*L_*u-L_*.62*u*u]); w=.72*math.sin(math.pi*(u*.86+.12)); V+=[c_-sd*w+np.array([0,0,-w*.45]),c_,c_+sd*w+np.array([0,0,-w*.45])]
        for j in range(8): FF+=[(k+3*j,k+3*j+1,k+3*j+4,k+3*j+3),(k+3*j+1,k+3*j+2,k+3*j+5,k+3*j+4)]
    mesh('daun',np.array(V),FF,md)
for x,y,t,lk in((-29,-9,12,1.5),(-34,-3,14,-1.6),(-26,-17,10,1.),(29,-14,11.5,1.6),(-40,16,13,-1.2),(34,-6,13,-1.),(74,10,12,1.),(-52,-34,11,1.4),(120,30,12,-1),(-90,60,13,1),(-110,20,12,1),(-31,44,13,1.2)): kelapa(x,y,t,lk)
a=np.linspace(-1,1,260); X2,Y2=np.meshgrid(a*900,np.linspace(0,1,160)*600+700)
def bs(x,y,sk,b):
    q=np.random.default_rng(b); o=0
    for i in range(5): t,f=q.uniform(0,2*np.pi),sk*1.9**i; o=o+np.sin((x*np.cos(t)+y*np.sin(t))*f+q.uniform(0,6))/1.75**i
    return o
Z2=300*np.exp(-np.hypot(X2+330,(Y2-960)*.9)/190)-30*np.exp(-(np.hypot(X2+330,(Y2-960)*.9)/26)**2)+13*bs(X2,Y2,.012,12)+90*np.exp(-np.hypot(X2-360,Y2-1100)/220)-26; v,f=kisi(X2,Y2,Z2); mesh('gunung',v,f,bahan('gn',(.12,.13,.22),.95),halus=True)
mn=set(bpy.data.objects)
def lumbung(cx=0,cy=30,k=2.6):
    K=lambda x,y,z:(cx+x*k,cy+y*k,z*k)
    for x in(-4.2,4.2):
        for y in(-3.,0,3.): tabung('ti',K(x,y,0),K(x,y,7.6),.42*k,kayu,.36*k,14); tabung('cc',K(x,y,7.2),K(x,y,7.55),.95*k,kayu,n=20)
    kotak('ln',*K(0,0,7.8),11.4*k,8.8*k,.5*k,kayu,bevel=.1)
    n=22
    for i in range(n): x=-5.1+10.2*(i+.5)/n; [kotak('pp',*K(x*1.02,y,10.9),.44*k,.22*k,6.2*k,kayu,bevel=.05) for y in(-4.,4.)]
    for i in range(16): y=-3.8+7.6*(i+.5)/16; [kotak('pp',*K(g*5.15,y,10.9),.22*k,.46*k,6.2*k,kayu,bevel=.05) for g in(-1,1)]
    kotak('pi',*K(0,-4.2,10.4),2.6*k,.3*k,4.2*k,bahan('pint',(.20,.095,.04),.6),bevel=.1)
    for x in(-3.5,3.5): kotak('uk',*K(x,-4.2,11.2),1.25*k,.2*k,1.25*k,emas,rot=(0,math.pi/4,0),bevel=.08); kotak('uk',*K(x,-4.3,11.2),.6*k,.2*k,.6*k,bahan('mr',(.5,.10,.05),.6),rot=(0,math.pi/4,0))
    kotak('uk',*K(0,-4.18,13.5),10.4*k,.2*k,.34*k,emas); kotak('uk',*K(0,-4.18,8.5),10.4*k,.2*k,.34*k,emas)
    # atap ijuk melengkung
    U,V_=np.meshgrid(np.linspace(-1,1,50),np.linspace(-1,1,60)); pj=7.6+1.6*U**2*0; X=U*7.8*(1-.16*(1-abs(V_))); Y=V_*6.6; Z=20.2-7.4*np.abs(V_)**1.35+1.7*np.abs(U)**2.6*(1-.6*abs(V_)); v,f=kisi(cx+X*k,cy+Y*k,Z*k); o=mesh('at',v,f,ijuk,halus=True); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.9*k
    for g in(-1,1): V=[K(g*5.2,-4,14),K(g*5.2,4,14),K(g*5.2,0,20.)]; mesh('gv',V,[(0,1,2)],kayu); tabung('tn',K(g*7.2,-.9,21.2),K(g*8.4,.6,24.2),.2*k,kayu,.1*k); tabung('tn',K(g*7.2,.9,21.2),K(g*8.4,-.6,24.2),.2*k,kayu,.1*k)
    for i in range(12): z=.5+i*.62; tabung('tg',K(-1.2,-4.6-(7.6-z)*.62,z),K(1.2,-4.6-(7.6-z)*.62,z),.13*k,kayu)
    for g in(-1,1): tabung('tg',K(g*1.25,-9.4,0),K(g*1.25,-4.5,7.9),.17*k,kayu)
lampu(s,'SUN',(-120,150,60),(0,0,0),7.5,(1.,.50,.20),.02); lampu(s,'SUN',(60,-140,120),(0,0,0),1.5,(.62,.66,1.),.4)
KM={'luar':((-9.,-60,2.6),(3.,0,12.2),25),'udara':((-47,-74,41),(13,30,24),24)}
for b in sys.argv[3:]:
    kamera(s,*KM.get(b,KM['udara']))
    if b in KM: render(s,f'l_{b}_{LB}',LB,TG,SP)
    else:
        lumbung(); br=[o for o in bpy.data.objects if o not in mn and o.type=='MESH']; lampu(s,'AREA',(-46,-40,50),(0,30,34),9000,(1.,.76,.42),20)
        for o in mn: o.visible_camera=False
        for o in mn:
            if o.type=='MESH' and o.name.startswith('a'): o.hide_render=True
        render(s,f'l_lumbung_{LB}',LB,TG,SP,tembus=True)
