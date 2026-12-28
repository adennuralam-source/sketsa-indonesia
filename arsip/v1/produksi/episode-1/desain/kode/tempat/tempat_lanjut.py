"""Tempat 3D untuk adegan 14, 17, 18, 19. Memakai alat dari tempat.py. Pakai: python3 tempat_lanjut.py <nama> <skala> <sampel>"""
import os
_s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tempat.py')).read(); _a,_b=_s.split('globals()[nama]()\n'); exec(_a)
import bmesh
def batu(T,x,y,z,s,w,g,p=(1,1,.75)):   # bongkah bersudut
    v=g.normal(0,1,(22,3)); v/=np.linalg.norm(v,axis=1,keepdims=True); v*=A([s*p[0],s*p[1],s*p[2]])*g.uniform(.78,1.12,(22,1)); bm=bmesh.new(); [bm.verts.new(q) for q in v]; bmesh.ops.convex_hull(bm,input=bm.verts); bm.verts.index_update(); k={u.index:i for i,u in enumerate(bm.verts)}; T.tambah(A([u.co[:] for u in bm.verts])+[x,y,z],[[k[u.index] for u in f.verts] for f in bm.faces],w); bm.free()
def akar(TB,p0,ar,L,r,se,n=2,arah=None,w=A([.50,.31,.17]),bel=.20,seret=.0):   # akar bercabang; seret menarik akar kembali ke arah awal
    g=np.random.default_rng(se); p=[A(p0,float)]; d=A(ar,float); d/=np.linalg.norm(d); d0=d.copy(); m=18
    for k in range(m):
        d=d+g.normal(0,bel,3)*[1,.35 if seret else 1,.8]+(d0-d)*seret; d/=np.linalg.norm(d); p.append(p[-1]+d*L/m)
        if n and k in(4,7,10,13): akar(TB,p[-1],d+g.normal(0,.7,3)*[1,.3 if seret else 1,1],L*g.uniform(.34,.52),r*.52,se*7+k,n-1,arah,w,bel,seret)
    if arah is not None: p=[arah(q) for q in p]
    tabung(TB,p,r*np.linspace(1,.18,m+1),w*g.uniform(.8,1.18),9,.12,se)
def lereng_belah():   # adegan 14: lereng di bibir tambang terbelah dari atas sampai bawah
    cx=lambda y:.55+.95*np.sin(y*.42+.4)+.42*np.sin(y*1.35)+.20*np.sin(y*3.3)-.018*y
    lb=lambda y:np.clip(1.55*np.exp(-((y-9)/9.)**2)+.75-.012*y,.12,3.)*(.82+.36*fbm(y*1.1,y*0+3,3))
    def dasar(x,y): return .115*y+1.35*(fbm(x*.13+2,y*.13,4)-.45)+.34*np.abs(fbm(x*.8,y*.8,4)-.45)*2+np.maximum(y-30,0)*.10
    def fz(x,y):
        d=np.abs(x-cx(y))-lb(y); z=dasar(x,y)+.55*np.exp(-np.clip(d,0,9)/.8)*(fbm(x*1.3,y*1.3,3)-.1)+np.where(x>cx(y),.35,-.25)*np.exp(-np.clip(d,0,9)/3.5); q=np.clip(-d/.70,0,1); return z-q**.7*(15+3*fbm(x*1.5,y*1.5,3))
    def fc(X,Y,Z): n=fbm(X*1.1+Z*.9,Y*1.1+Z*1.6,5)[...,None]; t=(Z-dasar(X,Y))[...,None]; lap=.5+.5*np.sin(Z*5.5+4*fbm(X*.6,Y*.6,3))[...,None]; c=np.where(t<-.5,A([.30,.17,.10])*(.62+.55*lap),A([.245,.225,.215])); return c*(.45+.95*n)
    lahan(-34,34,1.2,70,1500,900,fz,fc,mat('tn'),1.55,False); B=Tumpuk(mat('batu')); TB=Tumpuk(mat('bt'),True)
    g=np.random.default_rng(3)
    for i in range(330):
        y=3+g.random()**1.2*34; s=g.uniform(.08,.52)*(1 if g.random()<.85 else 1.7); k=g.choice([-1,1]); x=float(cx(y))+k*(float(lb(y))+s*.7+abs(g.normal(0,1.6))); batu(B,x,y,float(fz(A(x),A(y)))+s*.25,s,A([.25,.235,.23])*g.uniform(.65,1.3),g)
    for i in range(60):   # bongkah yang sedang terlempar ke atas dari belahan
        y=4.5+g.random()*20; s=g.uniform(.05,.26); x=float(cx(y))+g.normal(0,.9); batu(B,x,y,float(dasar(A(x),A(y)))+.4+g.random()**1.5*3.4,s,A([.27,.22,.19])*g.uniform(.7,1.3),g)
    for i in range(16): y=5+g.random()*20; k=g.choice([-1,1]); x=float(cx(y))+k*float(lb(y)); akar(TB,(x,y,float(dasar(A(x),A(y)))-.5-g.random()),(-k*.9,g.uniform(-.3,.3),-.6),g.uniform(.9,2.1),.055,i+40,1)
    B.jadi(); TB.jadi(); sorot((13,30,17),(1,9,0),21000,(1,.92,.78),62,.8); sorot((-15,34,18),(-3,12,1),15000,(1,.92,.78),60,.8); sorot((-1.5,12,13),(1.2,10,-4),7000,(1,.90,.76),50,.5); titik((.8,9,-6.),160,(.50,.62,1.),.8); matahari((.35,.8,-.6),.75,(.55,.66,1.),.3); dunia((.09,.10,.15),(.05,.06,.10),(.02,.025,.05),1.); kamera((-.35,0,4.3),-13,56,.0)
def dinding_akar():   # adegan 17: dinding gua dari dekat, akar jati menembus batu
    nx,nz=760,460; X,Z=np.meshgrid(np.linspace(-4.6,4.6,nx),np.linspace(-1.2,4.6,nz)); f1=fbm(X*.8+3,Z*.8,5); re=np.abs(fbm(X*1.5+9,Z*1.5,4)-.47); re2=np.abs(fbm(X*.55+1,Z*.7+5,4)-.47); dl=lambda x,z:0
    lap=np.floor((Z*.9+X*.22+1.4*f1)*2.6); Yd=4.1-1.15*(f1-.45)*2+.10*((lap*7.7)%1)-.22*np.exp(-(re/.02)**2)*-1+.55*np.exp(-(re2/.035)**2)-np.clip(np.abs(X)-2.4,0,3)*.42-np.clip(.35-Z,0,2)*1.5
    n=fbm(X*3,Z*3,5)[...,None]; C=A([.25,.225,.215])*(.42+1.0*n)*(1-.72*np.exp(-(re2/.05)**2))[...,None]*(1-.5*np.exp(-(re/.03)**2))[...,None]; T=Tumpuk(mat('dd',.42,spek=.05)); i=np.arange((nz-1)*nx).reshape(nz-1,nx)[:,:-1].ravel(); T.V=[np.c_[X.ravel(),Yd.ravel(),Z.ravel()]]; T.C=[C.reshape(-1,3)]; T.F=np.c_[i,i+1,i+nx+1,i+nx].tolist(); T.n=nx*nz; T.jadi()
    def di(x,z): a=int(np.clip((x+4.6)/9.2*(nx-1),0,nx-1)); b=int(np.clip((z+1.2)/5.8*(nz-1),0,nz-1)); return float(Yd[b,a])
    TB=Tumpuk(mat('akar'),True); nem=lambda k:(lambda q:A([q[0],di(q[0],q[2])-k+.10*math.sin(q[0]*4+q[2]*3),q[2]]))
    for k,(x,z,ax,az,L,r) in enumerate(((2.7,4.4,-.50,-1,5.6,.21),(1.2,4.5,-.18,-1,5.2,.16),(3.9,3.4,-1,-.55,5.8,.17),(.2,4.5,-.42,-1,4.8,.12),(4.2,1.7,-1,-.12,4.6,.13),(-2.6,4.5,.35,-1,3.6,.09),(2.2,4.5,.28,-1,4.4,.12))): akar(TB,(x,3,z),(ax,0,az),L,r,k+11,2,nem(r*.55),A([.46,.29,.165]),.24,.12)
    g=np.random.default_rng(8); B=Tumpuk(mat('batu'))
    for i in range(70): x=g.uniform(-4,4); s=g.uniform(.06,.32); batu(B,x,di(x,.1)-g.uniform(.2,1.4),-.05+s*.3,s,A([.24,.21,.195])*g.uniform(.7,1.25),g)
    lahan(-6,6,-.5,5,200,120,lambda x,y:-.1+.18*fbm(x*1.6,y*1.6,4),tanah(None,A([.17,.14,.12])),mat('tn'),1.); B.jadi(); TB.jadi()
    sorot((-3.6,-.6,4.6),(.9,3.6,1.7),950,(.66,.78,1.),62,.35); titik((3.3,1.3,.7),42,(1.,.62,.32),.5); titik((-2.6,2.,.5),16,(.45,.55,1.),.6); dunia((.02,.022,.035),(.02,.022,.035),(.02,.022,.035),1.3); kamera((0,-1.3,1.55),2,54,.0)
def hutan_tumbuh():   # adegan 18 dan 19: seratus pohon jati keluar dari lubang tambang, subuh
    _tambang(0)
    for o in [o for o in sc.objects if o.type=='LIGHT' and o.data.type=='SUN']: bpy.data.objects.remove(o)
    TB,TD=Tumpuk(mat('btr'),True),Tumpuk(mat('dnr',tr=.45)); g=np.random.default_rng(21); tt=[]
    while len(tt)<104:
        y=38+g.random()**1.1*104; x=6+g.uniform(-1,1)*min(64,y*.50+4)
        if any((x-a)**2+(y-b)**2<(7.4+.02*y)**2 for a,b in tt): 
            if g.random()<.985: continue
        tt.append((x,y))
    for i,(x,y) in enumerate(tt):
        pk=g.uniform(3,13)+(8 if i%13==3 else 0)+max(0,y-95)*.07; H=pk+21; t=np.linspace(0,1,14); lx,ly=g.uniform(-1.6,1.6,2); r=g.uniform(.62,.95); P_=np.c_[x+lx*np.sin(t*2.6),y+ly*t**2,-21+H*t]; tabung(TB,P_,r*(1.5*np.exp(-t*7)+1-.88*t),A([.42,.29,.18])*g.uniform(.8,1.2),12,.14,i); R=g.uniform(3.6,5.2); hj=A([.19,.33,.07])*g.uniform(.75,1.3)*A([g.uniform(.9,1.5),1,1])
        for k in range(17):   # tajuk membulat di puncak
            u=k/16; a=k*2.4+i; rr=R*math.sin(math.pi*min(.16+u*.80,1))*g.uniform(.72,1.); b=A([np.interp(.70+.24*u,t,P_[:,j]) for j in range(3)]); e=A([P_[-1,0]+math.cos(a)*rr,P_[-1,1]+math.sin(a)*rr,P_[-1,2]-R*1.55*(1-u)+.5+g.normal(0,.3)]); tabung(TB,[b,(b+e)/2+[0,0,-.3],e],[r*.30,r*.20,r*.06],A([.36,.25,.16]),6); daun(TD,e,R*g.uniform(.34,.48),hj*(.62+.55*u),int(170 if y<80 else 90),(.12,.22),.62)
    for i in range(26):   # akar yang mendorong keluar di bibir lubang
        x=g.uniform(-30,42); akar(TB,(x,g.uniform(24,38),g.uniform(-9,-4)),(g.uniform(-.8,.8),-.5,g.uniform(.3,.9)),g.uniform(7,14),.42,i+70,1,None,A([.36,.22,.13]))
    TB.jadi(); TD.jadi(); matahari((-.80,-.50,-.20),5.0,(1,.62,.34),.03); matahari((.3,1,-.6),.9,(.62,.74,1),.5); dunia((1.,.66,.44),(.66,.52,.62),(.20,.30,.60),.85); kamera((0,-6,33),-13.5,58,.0)
exec(_b.join(['globals()[nama]()\n','']))
