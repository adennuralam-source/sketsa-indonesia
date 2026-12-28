"""Sawah terasering waktu pagi. python3 sawah.py <lebar> <sampel>"""
from alat3d import *
LB=int(sys.argv[1]); SP=int(sys.argv[2]); TG=LB*9//16; s=bersih(); dunia(s,(.20,.42,.78),(1.,.66,.40),1.15); s.view_settings.view_transform='Standard'; s.view_settings.exposure=.10; r=np.random.default_rng(5)
def bising(x,y,sk,b):
    q=np.random.default_rng(b); o=0
    for i in range(5): a,f=q.uniform(0,2*np.pi),sk*1.9**i; o=o+np.sin((x*np.cos(a)+y*np.sin(a))*f+q.uniform(0,6))*np.sin((x*np.sin(a)-y*np.cos(a))*f*.8+q.uniform(0,6))/1.75**i
    return o
def dasar(x,y):
    lembah=x-10*np.sin(y*.035)+4                                                                    # lembah berkelok di tengah
    return 15*(1-np.exp(-(lembah/30)**2))*np.clip((y+16)/40,.12,1)+9*np.exp(-np.hypot((x+33)/15,(y-34)/17)**2)+8*np.exp(-np.hypot((x-36)/14,(y-52)/16)**2)+5.5*np.exp(-np.hypot((x-17)/10,(y-14)/9)**2)+2.*bising(x,y,.05,3)+.055*np.clip(y,0,200)+2
UN=1.35
def tinggi(x,y):
    h=dasar(x,y)/UN; k=np.floor(h); f=h-k; e=np.clip((f-.86)/.14,0,1); e=e*e*(3-2*e); pematang=.16*np.exp(-((f-.05)/.035)**2); return (k+e)*UN+pematang*UN*(f<.2),f
n=1250; X,Y=np.meshgrid(np.linspace(-78,78,n),np.linspace(-14,130,int(n*.9))); Z,F=tinggi(X,Y); v,f=kisi(X,Y,Z)
tebing=((F>.86)|(F<.1)).astype(float).ravel()[:,None]; g=bising(X,Y,.3,8).ravel()[:,None]; c=np.float32([.30,.26,.06])*(1-tebing)+np.float32([.12,.27,.04])*tebing*(1+.35*g)
mt=bahan('tanah',(1,1,1),.95,derau=.8,skala=3.2,warna2=(.05,.10,.015),atribut='w',bump=.5); mesh('bukit',v,f,mt,warna=c,halus=True)
# rumpun padi: 26 helai melengkung, ujungnya emas berat
def rumpun(benih,emas):
    q=np.random.default_rng(benih); V=[];FF=[];C=[]
    for i in range(64):
        a=q.uniform(0,2*np.pi); R=q.uniform(.05,.36); t=q.uniform(.62,1.); w=.024; qa,qr=q.uniform(0,2*np.pi),q.uniform(0,.55)**.8; b0=np.array([np.cos(qa)*qr,np.sin(qa)*qr,0]); d=np.array([np.cos(a),np.sin(a),0]); s_=np.array([-np.sin(a),np.cos(a),0])*w; k=len(V)
        for j in range(5): u=j/4; p=b0+d*R*u**2.1+np.array([0,0,t*(u-.30*u**3*(R/.42))]); V+=[p-s_*(1-u*.6),p+s_*(1-u*.6)]; m=np.clip((u-.35)/.4,0,1)*emas; cc=np.float32([.22,.42,.05])*(1-m)+np.float32([.95,.60,.09])*m; C+=[cc,cc]
        FF+=[(k+2*j,k+2*j+1,k+2*j+3,k+2*j+2) for j in range(4)]
    return mesh(f'rumpun{benih}',np.array(V),FF,bahan(f'padi{benih}',(1,1,1),.6,atribut='w',derau=.18,skala=3,warna2=(.5,.45,.08)),warna=np.array(C))
P=np.c_[r.uniform(-74,74,420000),r.uniform(-13,120,420000)]; D=np.hypot(P[:,0],P[:,1]+22); P=P[r.uniform(0,1,len(P))<np.clip(24/D,.10,1)**1.35]; z,ff=tinggi(P[:,0],P[:,1]); ok=(ff>.12)&(ff<.84); P=np.c_[P,z][ok]; D=np.hypot(P[:,0],P[:,1]+22); petak=np.floor(dasar(P[:,0],P[:,1])/UN); air=(petak%7==4); P,D,petak=P[~air],D[~air],petak[~air]
for i,(e) in enumerate((1.,.86,.45)):
    m=(petak%5<3)&(r.uniform(0,1,len(P))<.5) if i==0 else (petak%5<3) if i==1 else petak%5>=3
    q=P[m]; sebar(rumpun(i+2,e),q,(.80+.012*np.clip(D[m]-20,0,60))*r.uniform(.8,1.15,len(q)),benih=i)
    P=P[~m]; petak=petak[~m]; D=D[~m]
print('rumpun siap',len(petak),flush=True)
ba=bahan('air',(.05,.09,.10),.04); 
for k in range(4,40,7): zz=(k+.17)*UN; mesh('air',[(-78,-14,zz),(78,-14,zz),(78,130,zz),(-78,130,zz)],[(0,1,2,3)],ba) if 0 else None
K=np.floor(dasar(X,Y)/UN); W_=(K%7==4)&(F>.1)&(F<.88); zz=(K+.13)*UN; v2,f2=kisi(X,Y,zz); ok=W_.ravel(); f2=f2[ok[f2].all(1)]; u,ix=np.unique(f2,return_inverse=True); mesh('air',v2[u],ix.reshape(f2.shape),ba)
# pohon kelapa
mb,md=bahan('batang',(.16,.10,.06),.9),bahan('daun',(.05,.14,.025),.6)
def kelapa(x,y,t,lk):
    z=float(tinggi(np.array(x),np.array(y))[0]); p=[(x+lk*u**2,y,z+t*u) for u in np.linspace(0,1,8)]
    for a,b in zip(p,p[1:]): tabung('b',a,b,.16,mb,.14,8)
    V=[];FF=[]
    for i in range(15):
        a=i*2.399; L_=r.uniform(2.6,3.5); up=r.uniform(-.1,.7); d=np.array([math.cos(a),math.sin(a),0]); sd=np.array([-math.sin(a),math.cos(a),0]); k=len(V)
        for j in range(9): u=j/8; c_=np.array(p[-1])+d*L_*u+np.array([0,0,up*L_*u-L_*.62*u*u]); w=.52*math.sin(math.pi*(u*.86+.12)); V+=[c_-sd*w+np.array([0,0,-w*.45]),c_,c_+sd*w+np.array([0,0,-w*.45])]
        for j in range(8): FF+=[(k+3*j,k+3*j+1,k+3*j+4,k+3*j+3),(k+3*j+1,k+3*j+2,k+3*j+5,k+3*j+4)]
    mesh('daun',np.array(V),FF,md)
for x,y,t,lk in((-30,30,9,1.2),(-34,34,11,-1.),(-25,42,10,.8),(33,26,10,-1.4),(38,33,12,.9),(29,45,9,-.6),(12,70,10,.8),(8,74,12,-.5),(-48,60,11,.7),(52,62,12,-.8),(-9,88,11,.4),(24,92,12,.6),(60,40,11,.4),(-62,44,12,.5)): kelapa(x,y,t,lk)
# gunung jauh
X3,Y3=np.meshgrid(np.linspace(-520,520,300),np.linspace(112,560,200)); v,f=kisi(X3,Y3,-3+3.2*np.abs(bising(X3,Y3,.09,4))+7*np.abs(bising(X3,Y3,.013,6))); mesh('hutan',v,f,bahan('ht',(.05,.13,.05),.95,derau=.8,skala=.12,warna2=(.02,.06,.03)),halus=True)
a=np.linspace(-1,1,260); X2,Y2=np.meshgrid(a*520,np.linspace(0,1,160)*420+420); R=np.hypot(X2+90,(Y2-640)*.9); Z2=250*np.exp(-R/150)-26*np.exp(-(R/22)**2)+9*bising(X2,Y2,.02,12)*np.exp(-R/260)+70*np.exp(-np.hypot(X2-330,Y2-760)/150)-16; v,f=kisi(X2,Y2,Z2); mesh('gunung',v,f,bahan('gn',(.10,.17,.20),.95,derau=.5,skala=.02),halus=True)
lampu(s,'SUN',(-85,66,34),(0,0,0),8.5,(1.,.70,.38),.03); lampu(s,'SUN',(40,-60,60),(0,0,0),1.15,(.70,.82,1.),.5)
kamera(s,(2,-24,19.5),(-1,40,10.5),27)
render(s,'sawah_%d'%LB,LB,TG,SP)
for o in list(bpy.data.objects):
    if o.name.startswith('sebar') or o.name.startswith('rumpun'): bpy.data.objects.remove(o)
kedalaman(s,'sawah_%d'%LB,LB,TG)
