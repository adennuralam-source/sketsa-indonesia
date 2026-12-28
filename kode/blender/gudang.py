"""Bagian dalam gudang Juragan. python3 gudang.py <lebar> <sampel> <bagian...>
bagian: depan, balok, piring, tiang (kamera depan), bawah, samping, lantai"""
from alat3d import *
LB,SP=int(sys.argv[1]),int(sys.argv[2]); TG=LB*9//16; s=bersih(); dunia(s,(.10,.12,.20),(.95,.45,.20),.55); s.view_settings.view_transform='Standard'; s.view_settings.exposure=.35; r=np.random.default_rng(7)
kayu=bahan('kayu',(.23,.125,.062),.75,derau=.8,skala=2.2,warna2=(.09,.045,.022),regang=(1,1,.12),bump=.35); besi=bahan('besi',(.13,.145,.165),.5,.55,derau=.6,skala=1.4,warna2=(.05,.045,.045),bump=.15); seng=bahan('seng',(.20,.215,.235),.6,.35,derau=.75,skala=.5,warna2=(.12,.075,.05),regang=(1,1,.25),bump=.1); emas=bahan('emas',(.80,.50,.10),.32,.95,derau=.35,skala=2,warna2=(.42,.22,.05)); tua=bahan('tiangtua',(.36,.19,.085),.62,derau=.75,skala=3,warna2=(.14,.07,.03),regang=(1,1,.15),bump=.5); ukir=bahan('ukir',(.90,.58,.13),.4,.6)
lt=bahan('lantai',(.19,.145,.105),.62,derau=.85,skala=.55,warna2=(.085,.062,.046),bump=.12); goni=[bahan(f'goni{i}',c,.95,derau=.5,skala=9,warna2=tuple(v*.6 for v in c),bump=.6) for i,c in enumerate(((.52,.355,.17),(.46,.30,.14),(.58,.42,.22)))]
# lantai papan
for i in range(34): x=-20.4+i*1.236; o=kotak('papan',x,20,-.08+r.uniform(-.012,.012),1.21,64,.16,lt,bevel=.02)
# dinding seng bergelombang
def dinding(p,q,h0,h1,n=None):
    p,q=np.array(p,float),np.array(q,float); L=np.hypot(*(q-p)); m=int(L*9); u=np.linspace(0,1,m); d=(q-p)/L; nr=np.array([-d[1],d[0]]); xy=p+np.outer(u*L,d)+np.outer(.07*np.sin(u*L*2*np.pi/.62),nr); top=np.array([h1(v) if callable(h1) else h1 for v in u]); V=np.r_[np.c_[xy,np.full(m,h0)],np.c_[xy,top]]; F=[(i,i+1,m+i+1,m+i) for i in range(m-1)]; return mesh('dinding',V,F,seng,halus=True)
at=lambda x:14+8*(1-abs(x)/20)
dinding((-20,-14),(-20,48),0,14); dinding((20,48),(20,-14),0,14)
# dinding belakang dengan jendela tinggi
for a,b in((-20,-14.6),(-9.4,-2.6),(2.6,9.4),(14.6,20)): dinding((a,48),(b,48),0,lambda v,a=a,b=b:at(a+(b-a)*v))
for a,b in((-14.6,-9.4),(-2.6,2.6),(9.4,14.6)): dinding((a,48),(b,48),0,6.2); dinding((a,48),(b,48),13.2,lambda v,a=a,b=b:at(a+(b-a)*v)); [kotak('kusen',a+(b-a)*k/4,47.9,9.7,.16,.2,7.,besi) for k in range(5)]; [kotak('kusen',(a+b)/2,47.9,z,b-a,.2,.16,besi) for z in(6.2,8.5,10.8,13.2)]
for g in(-1,1): V=[(0,-14,22.05),(0,48,22.05),(g*20.6,48,13.8),(g*20.6,-14,13.8)]; mesh('atap',V,[(0,1,2,3)],seng)
for y in range(-10,49,8):
    for g in(-1,1): kotak('kolom',g*19.2,y,7,.75,.75,14,kayu,bevel=.05); tabung('kuda',(g*19.4,y,13.6),(0,y,21.4),.30,kayu,n=8); tabung('sk',(g*19,y,10.4),(g*13.5,y,14.4),.2,kayu,n=8); tabung('sk',(g*9.6,y,14.4),(g*9.6,y,17.4),.16,kayu,n=8)
    tabung('tarik',(-19.2,y,14.3),(19.2,y,14.3),.27,kayu,n=8)
# karung: bentuk bantal, ditumpuk
def karung(i):
    u,v=np.meshgrid(np.linspace(-1,1,14),np.linspace(-1,1,10)); q=np.random.default_rng(i); e=(1-np.abs(u)**3.2)**.5*(1-np.abs(v)**2.6)**.5; X=u*.62*(1-.10*np.abs(v)**2); Y=v*.40*(1-.12*np.abs(u)**2); Z=.21*e+.012*np.sin(u*9+q.uniform(0,6))*np.sin(v*7+q.uniform(0,6))*e; a,f=kisi(X,Y,Z); b,g=kisi(X[:,::-1],Y[:,::-1],-Z[:,::-1]*.85); return mesh(f'karung{i}',np.r_[a,b]*1.5,np.r_[f,g+len(a)],goni[i%3],halus=True)
P=[[],[],[]]
def tumpuk(x0,x1,y0,y1,h,cekung=0.):
    for iz in range(h):
        n=h-iz; ky=int((y1-y0)/1.24)
        for iy in range(ky):
            for ix in range(max(1,int((x1-x0)/1.9)-iz//2)):
                x=x0+.95+ix*1.9+(iz%2)*.6+r.uniform(-.09,.09); y=y0+.6+iy*1.24+r.uniform(-.06,.06); 
                if iz>h-1-r.integers(0,3) and r.random()<.45: continue
                P[r.integers(0,3)].append((x,y,.32+iz*.545))
tumpuk(-18.6,-11.,4,46,13); tumpuk(11.,18.6,4,46,13); tumpuk(-18.6,-13.,-9,3,7); tumpuk(13.,18.6,-9,3,7); tumpuk(-10.6,-5.,38,46,7); tumpuk(5.,10.6,38,46,7); tumpuk(-10.8,-8.6,20,30,3); tumpuk(8.8,10.9,14,26,3)
for i in range(3):
    q=np.array(P[i]); o=mesh('titik',np.zeros((1,3)),[]) if 0 else None; k=karung(i); n=len(q); a=r.normal(0,.07,n)+np.where(r.random(n)<.12,np.pi/2,0); V=np.zeros((n,3,3)); 
    for j in range(3): V[:,j]=q+np.c_[np.cos(a+j*2*np.pi/3)*.877,np.sin(a+j*2*np.pi/3)*.877,r.normal(0,.015,n)]
    e=mesh('sebar',V.reshape(-1,3),np.arange(3*n).reshape(-1,3)); e.instance_type='FACES'; e.use_instance_faces_scale=True; e.show_instancer_for_render=False; k.parent=e
# gundukan padi
X,Y=np.meshgrid(np.linspace(-1,1,60),np.linspace(-1,1,60)); R=np.hypot(X,Y); Z=np.clip(1-R,0,1)**.8*1.5+.03*np.sin(X*40)*np.sin(Y*37)*(R<.95); pd=bahan('padi',(.86,.56,.14),.8,derau=.6,skala=30,warna2=(.50,.29,.05),bump=.9)
for x,y,k in((-8.6,33,3.4),(8.4,34,3.6),(-9.6,11,1.7),(10.,8,1.9)): v,f=kisi(X*k+x,Y*k+y,Z*k*.62-.05); mesh('gunduk',v,f,pd,halus=True)
KTIANG,KBALOK,KPIR=[],[],[]
def catat(D,f): a=set(bpy.data.objects); f(); D+=[o for o in bpy.data.objects if o not in a]
# tiang lumbung tua di tengah
def tiang():
    kotak('t',0,24,4.6,1.05,1.05,9.2,tua,bevel=.07); kotak('t',0,24,9.4,2.5,1.5,.5,tua,bevel=.08); kotak('t',0,24,9.95,1.7,1.2,.6,tua,bevel=.08); kotak('t',0,24,.25,1.7,1.7,.5,bahan('batu',(.30,.29,.27),.9,derau=.6,skala=3),bevel=.08)
    for z in np.arange(1.7,9,1.5): o=kotak('u',0,23.44,z,.5,.07,.5,ukir,rot=(0,math.pi/4,0),bevel=.03); kotak('u',0,23.45,z+.75,.95,.06,.10,ukir,bevel=.02)
catat(KTIANG,tiang)
# timbangan raksasa: tergantung dari puncak atap
YT=13.; ZT=14.6; RT=8.6
def balok():
    tabung('b',(-RT,YT,ZT),(0,YT,ZT+.55),.30,emas,.46,20); tabung('b',(RT,YT,ZT),(0,YT,ZT+.55),.30,emas,.46,20); tabung('b',(0,YT-.55,ZT+.4),(0,YT+.55,ZT+.4),.95,emas,n=40); tabung('b',(0,YT-.75,ZT+.4),(0,YT+.75,ZT+.4),.42,besi,n=30); tabung('b',(0,YT,ZT+1),(0,YT,21.6),.13,besi)
    for g in(-1,1): tabung('b',(g*RT,YT-.45,ZT),(g*RT,YT+.45,ZT),.46,emas,n=30)
catat(KBALOK,balok)
def piring():
    x=0; z=4.6; n=64; a=np.linspace(0,2*np.pi,n); V=[];
    for R_,h in((.3,-.95),(1.6,-.80),(2.7,-.38),(3.15,0),(3.3,.10),(3.25,.18),(3.05,.12),(2.6,-.24),(1.5,-.62),(.05,-.75)): V+=[(x+1.28*R_*math.cos(q),YT+1.28*R_*math.sin(q),z+h*1.15) for q in a]
    F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(9) for i in range(n)]; mesh('p',np.array(V),F,emas,halus=True)
    for q in(.6,2.54,-.6,-2.54): p0=np.array((x+4.03*math.cos(q),YT+4.03*math.sin(q),z+.12)); p1=np.array((x,YT,ZT-.2)); [tabung('r',p0+(p1-p0)*k/16,p0+(p1-p0)*(k+.78)/16,.085,besi,n=8) for k in range(16)]
catat(KPIR,piring)
# cahaya senja dari jendela belakang dan samping
pc=bahan('langit',(1,.6,.3),.5,pancar=((1.,.50,.20),3.6)); kotak('langit',0,56,10,60,.1,16,pc)
for o in list(bpy.data.objects):
    if o.name.startswith('langit'): o.visible_shadow=False; o.visible_diffuse=False
lampu(s,'SUN',(-16,80,34),(0,0,0),10.,(1.,.52,.22),.02)
for x in(-12,0,12): lampu(s,'AREA',(x,50.5,10),(x*.4,10,1),2600,(1.,.55,.26),6)
lampu(s,'AREA',(0,-9,17),(0,16,2),2300,(.62,.72,1.),14); lampu(s,'AREA',(-14,2,12.5),(4,20,1),1500,(1.,.70,.42),5); lampu(s,'POINT',(0,15,11.6),(0,0,0),700,(1.,.80,.52),.5)
semua=KTIANG+KBALOK+KPIR; lain=[o for o in bpy.data.objects if o not in semua and o.type=='MESH']
def tampil(D,v):
    for o in D: o.hide_render=not v
def tahan(v):
    for o in lain: o.is_holdout=False; o.visible_camera=not v
KM={'depan':((0,-15.5,4.6),(0,22,7.6),23),'bawah':((3.4,2.,.7),(-.6,21,13.2),19),'samping':((-9.5,-1.,3.),(7,26,5.4),27),'lantai':((-1.,9.,7.5),(-1.,10.6,0),30)}
for b in sys.argv[3:]:
    k=KM.get(b,KM['depan']); cam=kamera(s,*k)
    if b in KM: tampil(KTIANG,b!='lantai'); tampil(KBALOK+KPIR,False); render(s,f'g_{b}_{LB}',LB,TG,SP); 
    else: tampil(semua,False); tampil({'balok':KBALOK,'piring':KPIR,'tiang':KTIANG}[b],True); tahan(True); render(s,f'g_{b}_{LB}',LB,TG,SP,tembus=True); tahan(False)
