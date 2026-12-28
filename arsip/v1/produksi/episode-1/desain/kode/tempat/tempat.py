"""Tempat 3D episode 1. Pakai: python3 tempat.py <nama> <skala, 1 = 1920x1080> <sampel>
Hasil: <nama>.png (transparan, tanpa langit) dan <nama>_z.exr (jarak, untuk kabut). Langit dan kabut ditambah oleh susun.py"""
import bpy,numpy as np,sys,math,time,os
from mathutils import Vector
nama=sys.argv[1]; S=float(sys.argv[2]); spp=int(sys.argv[3]); rng=np.random.default_rng(11)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def mat(n,rough=1.,tr=0,emit=0,spek=0):
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); out=t.nodes.new('ShaderNodeOutputMaterial'); a=t.nodes.new('ShaderNodeVertexColor'); a.layer_name='c'
    if emit: e=t.nodes.new('ShaderNodeEmission'); e.inputs[1].default_value=emit; t.links.new(a.outputs[0],e.inputs[0]); t.links.new(e.outputs[0],out.inputs[0]); return m
    d=t.nodes.new('ShaderNodeBsdfDiffuse'); t.links.new(a.outputs[0],d.inputs[0]); last=d
    if tr: l=t.nodes.new('ShaderNodeBsdfTranslucent'); t.links.new(a.outputs[0],l.inputs[0]); x=t.nodes.new('ShaderNodeMixShader'); x.inputs[0].default_value=tr; t.links.new(d.outputs[0],x.inputs[1]); t.links.new(l.outputs[0],x.inputs[2]); last=x
    if spek: g=t.nodes.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=rough; x=t.nodes.new('ShaderNodeMixShader'); x.inputs[0].default_value=spek; t.links.new(last.outputs[0],x.inputs[1]); t.links.new(g.outputs[0],x.inputs[2]); last=x
    t.links.new(last.outputs[0],out.inputs[0]); return m
class Tumpuk:   # kumpulkan banyak bentuk jadi satu mesh
    def __init__(s,m,halus=False): s.V=[];s.F=[];s.C=[];s.n=0;s.m=m;s.h=halus
    def tambah(s,v,f,c):
        v=np.asarray(v,float).reshape(-1,3); c=np.asarray(c,float); c=np.broadcast_to(c,(len(v),3)); s.V.append(v); s.C.append(c); s.F+= [[int(i)+s.n for i in q] for q in f]; s.n+=len(v)
    def jadi(s,n='m'):
        if not s.n: return
        me=bpy.data.meshes.new(n); me.from_pydata(np.concatenate(s.V).tolist(),[],s.F); a=me.color_attributes.new('c','FLOAT_COLOR','POINT'); C=np.concatenate(s.C); a.data.foreach_set('color',np.c_[C,np.ones(len(C))].astype(np.float32).ravel())
        if s.h: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
        o=bpy.data.objects.new(n,me); sc.collection.objects.link(o); me.materials.append(s.m); return o
BF=[[0,1,5,4],[2,3,7,6],[0,2,6,4],[1,3,7,5],[4,5,7,6],[0,1,3,2]]
def kotak(T,x,y,z,a,b,c,w,r=0,miring=0):   # pusat x,y; alas z; ukuran a,b,c
    v=np.array([[i*a/2,j*b/2,k*c] for k in(0,1) for j in(-1,1) for i in(-1,1)]); q=math.cos(r),math.sin(r)
    if miring: m=math.cos(miring),math.sin(miring); v=np.c_[v[:,0]*m[0]-v[:,2]*m[1],v[:,1],v[:,0]*m[1]+v[:,2]*m[0]]
    T.tambah(np.c_[v[:,0]*q[0]-v[:,1]*q[1]+x,v[:,0]*q[1]+v[:,1]*q[0]+y,v[:,2]+z],BF,w)
def tabung(T,p,r,w,n=10,lk=0,se=0):   # tabung mengikuti titik p dengan jari-jari r
    p=np.asarray(p,float); r=np.broadcast_to(r,len(p)); an=np.linspace(0,2*np.pi,n+1)[:-1]; V=[]
    for i in range(len(p)):
        d=p[min(i+1,len(p)-1)]-p[max(i-1,0)]; d=d/(np.linalg.norm(d)+1e-9); u=np.cross(d,[0,1,0] if abs(d[1])<.9 else [1,0,0]); u/=np.linalg.norm(u); v=np.cross(d,u); R=r[i]*(1+lk*np.sin(an*4+se+i*.4)*.5+lk*np.sin(an*7+se*3)*.5)
        V.append(p[i]+np.outer(np.cos(an)*R,u)+np.outer(np.sin(an)*R,v))
    V=np.concatenate(V); T.tambah(V,[[i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j] for i in range(len(p)-1) for j in range(n)]+[list(range((len(p)-1)*n,len(p)*n))],w)
PT=rng.random((256,256))
def ns(x,y):
    xi,yi=np.floor(x).astype(int),np.floor(y).astype(int); u,v=x-xi,y-yi; u=u*u*(3-2*u); v=v*v*(3-2*v); g=lambda a,b:PT[a%256,b%256]
    return (g(xi,yi)*(1-u)+g(xi+1,yi)*u)*(1-v)+(g(xi,yi+1)*(1-u)+g(xi+1,yi+1)*u)*v
def fbm(x,y,o=5):
    x=np.asarray(x,float);y=np.asarray(y,float); s=0;a=.5
    for i in range(o): s=s+a*ns(x+17*i,y+31*i); x=x*2.03;y=y*2.03;a*=.5
    return s
def lahan(x0,x1,y0,y1,nx,ny,fz,fc,m,pangkat=1.6,halus=True):
    X,Y=np.meshgrid(np.linspace(x0,x1,nx),y0+(y1-y0)*np.linspace(0,1,ny)**pangkat); Z=fz(X,Y); C=fc(X,Y,Z); T=Tumpuk(m,halus); i=np.arange((ny-1)*nx).reshape(ny-1,nx)[:,:-1].ravel()
    T.V=[np.c_[X.ravel(),Y.ravel(),Z.ravel()]]; T.C=[C.reshape(-1,3)]; T.F=np.c_[i,i+1,i+nx+1,i+nx].tolist(); T.n=nx*ny; return T.jadi('lahan')
def rumput(tx,ty,fz,tinggi,hij,ker,nb=14,lebar=.012,acak=.08):
    M=len(tx)*nb; bx=np.repeat(tx,nb)+rng.normal(0,acak,M); by=np.repeat(ty,nb)+rng.normal(0,acak,M); H=np.repeat(tinggi,nb)*rng.uniform(.55,1.25,M); bz=fz(bx,by); an=rng.uniform(0,6.28,M); ln=rng.uniform(.12,.75,M); w0=lebar*rng.uniform(.8,1.8,M)
    c=np.where(rng.random((M,1))<.68,np.array(hij),np.array(ker))*rng.uniform(.6,1.4,(M,1)); V=[];C=[]; s=(0,.35,.7,1.)
    for q in s: x=bx+np.cos(an)*ln*H*q**2; y=by+np.sin(an)*ln*H*q**2; z=bz-.03+H*q*(1-.25*ln*q); w=w0*(1-q*.92); V+=[np.c_[x-w,y-w*.25,z],np.c_[x+w,y+w*.25,z]]; C+=[c*(.45+.8*q)]*2
    b=np.arange(M); T=Tumpuk(mat('rp',tr=.5)); T.V=[np.concatenate(V)]; T.C=[np.concatenate(C)]; T.F=np.concatenate([np.c_[b+2*i*M,b+(2*i+1)*M,b+(2*i+3)*M,b+(2*i+2)*M] for i in range(3)]).tolist(); T.n=8*M; T.jadi('rumput')
def daun(T,c,rr,w,m,uk=(.10,.19),gepeng=.8):
    n=rng.normal(0,1,(m,3)); n/=np.linalg.norm(n,axis=1,keepdims=True); p=np.asarray(c)+n*rr*rng.uniform(.45,1.05,(m,1))*[1,1,gepeng]; a=rng.normal(0,1,(m,3)); a/=np.linalg.norm(a,axis=1,keepdims=True); b=np.cross(a,n); b/=np.linalg.norm(b,axis=1,keepdims=True)+1e-6; q=rr*rng.uniform(*uk,(m,1))
    T.tambah(np.stack([p-a*q,p-a*q*.3+b*q*.55,p+a*q*.5+b*q*.45,p+a*q,p+a*q*.5-b*q*.45,p-a*q*.3-b*q*.55],1).reshape(-1,3),np.arange(6*m).reshape(-1,6),np.repeat(np.asarray(w)*(.6+.5*(n[:,2:]+.4))*rng.uniform(.7,1.35,(m,1)),6,0).clip(.004,1))
def jati(TB,TD,x,y,z,H,r,kulit,hijau,cabang=5,kepadatan=1.,se=0,bersih=.55,roboh=0):   # batang lurus beralur, cabang di atas, daun lebar
    g=np.random.default_rng(se+77); t=np.linspace(0,1,9); lx,ly=g.uniform(-.35,.35,2); lx+=roboh*H*g.uniform(.05,1.)*(1 if g.random()<.85 else -1); H=H*(1-.35*min(abs(lx)/H,1)); p=np.c_[x+lx*t**2,y+ly*t**2,z-.2+H*t]; tabung(TB,p,r*(1.35*np.exp(-t*9)+1-.55*t),kulit*np.array(g.uniform(.75,1.2)),12,.13,se)
    for i in range(cabang):
        u=g.uniform(bersih,.96); b=np.array([x+lx*u**2,y+ly*u**2,z+H*u]); a=g.uniform(0,6.28); L=H*g.uniform(.12,.22); e=b+np.array([math.cos(a)*L,math.sin(a)*L,L*g.uniform(.35,.9)]); m=(b+e)/2+[0,0,-.06*L]; tabung(TB,[b,m,e],[r*.38,r*.25,r*.10],kulit*.9,6)
        if kepadatan>0:
            for k in range(3): daun(TD,e+g.normal(0,.35,3)*L*.5,L*g.uniform(.42,.7),hijau*np.array(g.uniform(.75,1.3)),int(46*kepadatan),(.16,.30),.6)
def matahari(ar,en,w,sd=.02): l=bpy.data.lights.new('s','SUN'); l.energy=en; l.color=w; l.angle=sd; o=bpy.data.objects.new('s',l); sc.collection.objects.link(o); o.rotation_euler=Vector(ar).to_track_quat('-Z','Y').to_euler()
def titik(p,en,w,r=.1): l=bpy.data.lights.new('t','POINT'); l.energy=en; l.color=w; l.shadow_soft_size=r; o=bpy.data.objects.new('t',l); sc.collection.objects.link(o); o.location=p
def sorot(p,ke,en,w,sd=50,r=.2): l=bpy.data.lights.new('q','SPOT'); l.energy=en; l.color=w; l.spot_size=math.radians(sd); l.spot_blend=.5; l.shadow_soft_size=r; o=bpy.data.objects.new('q',l); sc.collection.objects.link(o); o.location=p; o.rotation_euler=(Vector(ke)-Vector(p)).to_track_quat('-Z','Y').to_euler()
def dunia(bw,tg,at,ku=1.):
    W=bpy.data.worlds.new('w'); sc.world=W; W.use_nodes=True; nt=W.node_tree; bg=nt.nodes['Background']; tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); cr=nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(tc.outputs['Generated'],sp.inputs[0]); nt.links.new(sp.outputs[2],cr.inputs[0]); nt.links.new(cr.outputs[0],bg.inputs[0]); e=cr.color_ramp.elements; e[0].position=0; e[0].color=(*bw,1); e[1].position=.75; e[1].color=(*at,1); m=e.new(.22); m.color=(*tg,1); bg.inputs[1].default_value=ku
def kamera(p,naik=0,sud=50,geser=.0,yaw=0):
    cd=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',cd); sc.collection.objects.link(o); sc.camera=o; o.location=p; o.rotation_euler=(math.pi/2+math.radians(naik),0,math.radians(yaw)); cd.angle=math.radians(sud); cd.clip_end=9000; cd.clip_start=.05; cd.shift_y=geser
A=np.array
SENJA=lambda k=1.2:dunia((1.,.45,.22),(.86,.36,.42),(.20,.20,.52),k)
KAYU=A([.23,.12,.06]); GELAP=A([.09,.05,.03]); GENTENG=A([.36,.13,.06]); TANAH=A([.25,.14,.075])
def tanah(fz,w=TANAH,hij=None,batas=.52,**k):
    def fc(X,Y,Z):
        n=fbm(X*.9,Y*.9,5)[...,None]; m=fbm(X*.25+7,Y*.25+3,4)[...,None]; c=w*(.55+.9*n)
        return c if hij is None else np.where(m>batas,A(hij)*(.5+n),c)
    return fc
def kelapa(TB,TD,x,y,z,H,se,hij=A([.085,.15,.04])):
    r=np.random.default_rng(se); t=np.linspace(0,1,12); ln=r.uniform(-.25,.25); p=np.c_[x+ln*H*t**1.7,np.full(12,y),z+H*t]; tabung(TB,p,H*.021*(1.25-.6*t),A([.15,.10,.065]),8); top=p[-1]
    for k in range(16):
        an=k/16*6.28*3+r.uniform(-.2,.2); up=r.uniform(-.15,1.); L=H*r.uniform(.34,.46); s=np.linspace(0,1,22); d=A([np.cos(an),np.sin(an)]); hz=L*s*(1-.18*s); vz=L*(up*s-(.55+.5*up)*s**2.1); m=np.c_[top[0]+d[0]*hz,top[1]+d[1]*hz,top[2]+vz]; sd=A([-d[1],d[0],0]); V=[]
        for i in range(1,21):
            ll=L*.30*np.sin(np.pi*(s[i]*.86+.12))**.7
            for g in(-1,1): w_=(m[i]-m[i-1])*.42; V+=[m[i]-w_,m[i]+w_,m[i]+sd*g*ll*.75+A([d[0]*ll*.45,d[1]*ll*.45,-ll*.42])]
        TD.tambah(V,np.arange(len(V)).reshape(-1,3),hij*r.uniform(.8,1.3))
def gentong(T,x,y,z,s,w): t=np.linspace(0,1,12); r=s*(.32+.42*np.sin(np.pi*t**.8)); r[-1]=s*.42; r[-2]=s*.34; tabung(T,np.c_[np.full(12,x),np.full(12,y),z+t*s*1.25],r,w,20)
# =================================================================== TEMPAT
def halaman():
    TK,TA,TL=Tumpuk(mat('kayu')),Tumpuk(mat('atap')),Tumpuk(mat('lampu',emit=1.)); TB,TD=Tumpuk(mat('bt'),True),Tumpuk(mat('dn',tr=.45)); hal=Tumpuk(mat('hal'),True)
    fz=lambda x,y:.05*fbm(x*.6,y*.6,3)+np.where(y>17,(y-17)**1.25*.13,0)
    lahan(-40,40,-3.5,75,420,380,fz,tanah(fz,A([.42,.24,.13]),(.09,.16,.04),.50),mat('tn'))
    X,Y,W,D,z=-2.9,11.4,8.4,4.8,.55
    for i in range(5):
        for j in(0,1): kotak(TK,X-W/2+.2+i*(W-.4)/4,Y-D/2-1.7+j*1.7,0,.32,.32,z,A([.30,.28,.26]))
    kotak(TK,X,Y-.85,z-.12,W+.3,D+1.9,.14,KAYU*1.15); 
    n=34
    for i in range(n):   # dinding papan
        x=X-W/2+(i+.5)*W/n; pt=abs(x-X)<.62; jd=min(abs(x-X-2.6),abs(x-X+2.6))<.62; c=KAYU*rng.uniform(.85,1.35)*A([1.25,1.12,1.])
        if pt: kotak(TK,x,Y-D/2,z+2.05,W/n*.96,.08,.75,c)
        elif jd: kotak(TK,x,Y-D/2,z,W/n*.96,.08,.95,c); kotak(TK,x,Y-D/2,z+1.95,W/n*.96,.08,.85,c)
        else: kotak(TK,x,Y-D/2,z,W/n*.96,.08,2.8,c)
    kotak(TK,X,Y+D/2,z,W,.1,2.8,KAYU); kotak(TK,X-W/2,Y,z,.1,D,2.8,KAYU); kotak(TK,X+W/2,Y,z,.1,D,2.8,KAYU*1.2)
    TL.tambah([[X-W*.45,Y+.4,z],[X+W*.45,Y+.4,z],[X+W*.45,Y+.4,z+2.7],[X-W*.45,Y+.4,z+2.7]],[[0,1,2,3]],[[.30,.10,.03],[.30,.10,.03],[.95,.46,.14],[.95,.46,.14]]); [kotak(TK,X+q,Y+.2,z,a_,.3,b_,GELAP) for q,a_,b_ in((-2.9,1.1,1.5),(2.2,1.3,1.35),(.42,.5,.8))]; 
    for g in(-1,1):
        kotak(TK,X+g*2.6-.98,Y-D/2-.12,z+.95,.62,.05,1.,A([.10,.26,.20]),0); kotak(TK,X+g*2.6+.98,Y-D/2-.12,z+.95,.62,.05,1.,A([.10,.26,.20]))
        for q in(-.62,0,.62): kotak(TK,X+g*2.6+q,Y-D/2-.02,z+.95,.05,.05,1.,GELAP)
    for q in(-.68,.68): kotak(TK,X+q,Y-D/2-.05,z,.12,.12,2.1,GELAP*1.5)
    kotak(TK,X,Y-D/2-.05,z+2.05,1.5,.12,.12,GELAP*1.5); kotak(TK,X,Y-D/2-2.35,0,1.7,.5,.24,KAYU); kotak(TK,X,Y-D/2-2.0,0,1.7,.5,.42,KAYU)
    for i in range(5): kotak(TK,X-W/2+.2+i*(W-.4)/4,Y-D/2-1.65,z,.15,.15,2.25,KAYU*1.2)
    kotak(TK,X,Y-D/2-1.65,z+2.2,W+.3,.14,.14,KAYU)
    def atap(y0,y1,z0,z1,x0,x1):   # bidang genteng
        nx,ny=46,13; a,b=np.meshgrid(np.linspace(0,1,nx),np.linspace(0,1,ny))
        for r_ in range(ny-1):
            t0,t1=r_/(ny-1),(r_+1.15)/(ny-1); q=np.linspace(0,1,nx*3); h=.05*np.abs(np.sin(q*np.pi*nx)); V=[]
            for t,up in((t0,.06),(t1,0)): hw=(x0*(1-t)+x1*t); V+=[np.c_[X+(q*2-1)*hw,np.full(len(q),y0*(1-t)+y1*t),z0*(1-t)+z1*t+h+up]]
            m=len(q); TA.tambah(np.concatenate(V),[[i,i+1,m+i+1,m+i] for i in range(m-1)],np.repeat(GENTENG[None]*rng.uniform(.8,1.25),2*m,0)*np.tile(np.repeat(rng.uniform(.8,1.2,nx),3),2)[:,None])
    zt=z+2.75; atap(Y-D/2-2.35,Y-D/2-.1,zt-.55,zt+.15,W/2+.8,W/2+.45); atap(Y-D/2-.35,Y,zt+.12,zt+2.35,W/2+.5,W/2-1.8); atap(Y+D/2+.35,Y,zt+.12,zt+2.35,W/2+.5,W/2-1.8)
    for g in(-1,1): TA.tambah([[X+g*(W/2+.5),Y-D/2-.35,zt+.12],[X+g*(W/2+.5),Y+D/2+.35,zt+.12],[X+g*(W/2-1.8),Y,zt+2.35]],[[0,1,2]],GENTENG*.9)
    kotak(TA,X,Y,zt+2.3,W-3.4,.22,.18,GENTENG*.7)
    # balai bambu, gentong, pagar, jemuran jerami
    bx,by=4.4,9.2
    for i in range(16): tabung(hal,[[bx-1.45,by-.62+i*.083,.55],[bx+1.45,by-.62+i*.083,.55]],.043,A([.52,.40,.18])*rng.uniform(.85,1.15),7)
    for a_ in(-1.3,0,1.3):
        for b_ in(-.55,.55): tabung(hal,[[bx+a_,by+b_,0],[bx+a_,by+b_,.55]],.05,A([.42,.31,.14]),7)
    gentong(hal,X+W/2+.7,Y-D/2-1.3,0,.75,A([.33,.15,.09])); gentong(hal,X+W/2+1.5,Y-D/2-.9,0,.55,A([.28,.13,.08]))
    for i in range(40):
        x=-15+i*.8
        if x<X+W/2+.8: continue
        tabung(hal,[[x,14.2,0],[x+rng.uniform(-.04,.04),14.2,1.05+rng.uniform(-.08,.08)]],.035,A([.45,.34,.15])*rng.uniform(.8,1.2),6)
    for h in(.4,.8): tabung(hal,[[X+W/2+.6,14.25,h],[17,14.25,h]],.03,A([.45,.34,.15]),6)
    for x,y,H,s in((8.6,16,9.5,3),(12.5,19,11,5),(-11.5,14,10,8),(6.6,21,10,12)): kelapa(TB,TD,x,y,.2,H,s)
    for i in range(150):   # hutan jati di belakang desa
        y=rng.uniform(26,72); x=rng.uniform(-1,1)*y*.62; jati(TB,TD,x,y,float(fz(x,y)),rng.uniform(7.5,11),.17,A([.30,.21,.14]),A([.13,.23,.06]),6,.45,i,.42)
    for i in range(26): x=rng.uniform(5,15) if i%3 else rng.uniform(-13,-8); y=rng.uniform(14.6,17); daun(TD,[x,y,.5],rng.uniform(.6,1.1),A([.08,.17,.045])*rng.uniform(.7,1.4),150)
    N=900; tx=rng.uniform(-14,14,N); ty=rng.uniform(1.,16,N); m=fbm(tx*.25+7,ty*.25+3,4)>.49; m&=~((abs(tx-X)<W/2+.5)&(ty>7.2)); m&=abs(tx+1-ty*.05)>1.1; rumput(tx[m],ty[m],fz,.10+.22*rng.random(m.sum()),(.12,.21,.045),(.34,.26,.08),12,.010,.09)
    [t.jadi() for t in(TK,TA,TL,TB,TD,hal)]; matahari((-.62,.72,-.34),4.6,(1,.58,.28)); matahari((.5,.8,-.6),.7,(.62,.55,1),.5); titik((X,Y-1,z+1.6),60,(1,.6,.25)); SENJA(1.15); kamera((-.7,-4.6,1.9),1.5,54,.045)
def _hutan(bakar=0,longsor=0):
    TB,TD=Tumpuk(mat('bt'),True),Tumpuk(mat('dn',tr=.5)); fz=lambda x,y:.22*fbm(x*.25,y*.25,3)+.07*fbm(x*1.3,y*1.3,3)+np.maximum(y-14,0)*.045
    if longsor: fz=lambda x,y:-.24*x-np.clip(x,-6,3)*.10+1.5*np.abs(fbm(x*.16+4+y*.05,y*.10,4)-.45)*2+.45*fbm(x*.9,y*.45,4)+np.maximum(y-14,0)*.10-1.0
    lahan(-45,45,.6,95,420,340,fz,tanah(fz,A([.26,.15,.07]) if not bakar else (A([.055,.04,.035]) if not longsor else A([.23,.125,.065])),(.085,.13,.03) if not bakar else None,.55),mat('tn') if not longsor else mat('tn',.30,spek=.14))
    tt=[]
    for i in range(3000):
        y=3.5+rng.random()**.8*78; x=rng.uniform(-1,1)*(y*.62+3)
        if abs(x-.02*y)<1.9+.02*y and y<34: continue
        if any((x-a)**2+(y-b)**2<(1.75+.018*y)**2 for a,b in tt): continue
        tt.append((x,y))
        if len(tt)>190: break
    for i,(x,y) in enumerate(tt):
        jati(TB,TD,x,y,float(fz(A(x),A(y))),rng.uniform(13,17),rng.uniform(.17,.27),A([.40,.29,.19]) if not bakar else A([.045,.035,.03]),A([.16,.29,.06]),7 if not bakar else 4,(.75 if y<40 else .4) if not bakar else 0,i,.48,.75 if longsor else 0)
    M=5200 if not longsor else 40; x=rng.uniform(-1,1,M)*22; y=1.5+rng.random(M)**1.3*30; z=fz(x,y)+.025; a=rng.uniform(0,6.28,M); s=rng.uniform(.07,.17,M)   # daun kering di tanah
    d=np.c_[np.cos(a),np.sin(a),rng.uniform(-.25,.25,M)]*s[:,None]; e=np.c_[-np.sin(a),np.cos(a),rng.uniform(-.2,.2,M)]*s[:,None]*.55; p=np.c_[x,y,z]; c=(A([.42,.23,.08]) if not bakar else A([.05,.04,.035]))*rng.uniform(.5,1.4,(M,1)); TD.tambah(np.stack([p-d,p+e,p+d,p-e],1).reshape(-1,3),np.arange(4*M).reshape(-1,4),np.repeat(c,4,0))
    if not bakar:
        N=1500; tx=rng.uniform(-1,1,N)*18; ty=rng.uniform(2.4,28,N); m=(fbm(tx*.3+2,ty*.3,3)>.44)&(abs(tx-.02*ty)>1.2); rumput(tx[m],ty[m],fz,.18+.4*rng.random(m.sum()),(.13,.24,.05),(.30,.26,.08),12,.012,.1)
        matahari((.35,-1,-.62),6.5,(1,.80,.48)); matahari((-.3,1,-.7),1.5,(.75,.85,1),.6); dunia((.95,.80,.50),(.55,.70,.55),(.30,.46,.62),1.1)
    elif longsor:
        for i in range(150):
            q=np.random.default_rng(i+900); y_=q.uniform(5,45); x_=q.uniform(-1,1)*(y_*.6+2); s=q.uniform(.12,.75); zz=float(fz(A(x_),A(y_))); tabung(TB,[[x_,y_,zz-.15],[x_+q.uniform(-.2,.2)*s,y_,zz+s*q.uniform(.6,1.)]],[s,s*.55],A([.19,.14,.11])*q.uniform(.7,1.25),7,.22,i)
        for i in range(34):
            q=np.random.default_rng(i+1500); y_=q.uniform(6,40); x_=q.uniform(-1,1)*(y_*.6+2); L=q.uniform(2.5,7); an=q.uniform(-.5,.5); zz=float(fz(A(x_),A(y_))); x2=x_+L*math.cos(an); y2=y_+L*math.sin(an); tabung(TB,[[x_,y_,zz+.15],[x2,y2,float(fz(A(x2),A(y2)))+q.uniform(.1,.9)]],[.24,.15],A([.10,.065,.045])*q.uniform(.7,1.3),9,.13,i)
        matahari((-.55,.75,-.42),2.2,(.62,.74,1.),.15); matahari((.6,1,-.5),.5,(1,.62,.40),.5); dunia((.20,.24,.33),(.10,.13,.20),(.05,.07,.13),.9)
    else:
        bar=Tumpuk(mat('bara',emit=5)); 
        for _ in range(900): x_=rng.uniform(-1,1)*20; y_=rng.uniform(4,40); q=rng.uniform(.015,.05); kotak(bar,x_,y_,float(fz(A(x_),A(y_)))+.01,q,q,q,A([1.,.28,.04]))
        bar.jadi(); [titik((x_,y_,1.3),e,(1,.36,.08),.6) for x_,y_,e in((-6,11,900),(7,14,1100),(-3,24,1700),(5,30,2000),(-13,26,2200),(14,28,2200),(0,46,4500))]; dunia((.9,.25,.06),(.22,.06,.05),(.03,.03,.07),.45); matahari((-.3,1,-.7),.35,(.45,.5,1),.6)
    TB.jadi(); TD.jadi(); kamera((0,0,1.6 if not longsor else 2.6),4 if not longsor else 1,54,.04)
def hutan_longsor(): _hutan(1,1)
def hutan(): _hutan(0)
def hutan_bakar(): _hutan(1)
def satu_pohon():
    TB,TD=Tumpuk(mat('bt'),True),Tumpuk(mat('dn',tr=.4)); fz=lambda x,y:.5*fbm(x*.12,y*.12,3)+.16*np.abs(fbm(x*.8,y*.8,4)-.45)*2+.06*np.sin(y*1.3+fbm(x*.3,y*.3,2)*6)*.5
    lahan(-70,70,.6,160,520,420,fz,tanah(fz,A([.30,.185,.115])),mat('tn',.35,spek=.10),1.7)
    x,y,H,g=1.6,15.5,8.6,np.random.default_rng(4); z=float(fz(A(x),A(y))); t=np.linspace(0,1,12); p=np.c_[x+.5*np.sin(t*2.2)*t,np.full(12,y),z-.3+H*t]; tabung(TB,p,.42*(1.5*np.exp(-t*8)+1-.62*t),A([.26,.18,.12]),14,.14,2)
    def cab(b,d,L,r,n):
        e=b+d*L; m=(b+e)/2+g.normal(0,.05,3)*L; tabung(TB,[b,m,e],[r,r*.78,r*.55],A([.25,.175,.12]),8)
        if n==0: [daun(TD,e+g.normal(0,.25,3),g.uniform(.35,.6),A([.20,.24,.06]) if g.random()<.6 else A([.34,.20,.06]),16,(.26,.42),.7) for _ in range(2)]; return
        for _ in range(3 if n>1 else 2): q=d+g.normal(0,.55,3)+[0,0,.18]; q/=np.linalg.norm(q); cab(e,q,L*g.uniform(.58,.78),r*.55,n-1)
    for u,a in((.45,2.75),(.55,.25),(.66,3.5),(.74,-.5),(.84,2.2),(.97,1.2)): b=p[int(u*11)]; d=A([math.cos(a),math.sin(a)*.5,.42+.3*u]); cab(b,d/np.linalg.norm(d),H*.25*(1.25-.5*u),.17*(1.3-u),2)
    for i in range(44):   # batang patah dan akar terseret longsor
        a=g.uniform(0,3.14); q=g.uniform(5,60); w=g.uniform(-1,1)*(q*.6+1); 
        if abs(w-x)<1.6 and abs(q-y)<3: continue
        L=g.uniform(.8,3.2); zz=float(fz(A(w),A(q))); tabung(TB,[[w,q,zz+.05],[w+math.cos(a)*L,q+math.sin(a)*L,zz+g.uniform(0,.5)]],[.13,.09],A([.15,.10,.07])*g.uniform(.6,1.2),8,.15,i)
    for i in range(60): q=g.uniform(4,50); w=g.uniform(-1,1)*(q*.6+1); s=g.uniform(.1,.45); daun_=0; tabung(TB,[[w,q,float(fz(A(w),A(q)))-.1],[w+.1*s,q,float(fz(A(w),A(q)))+s*.55]],[s,s*.6],A([.27,.21,.17])*g.uniform(.7,1.1),7,.2,i)
    TB.jadi(); TD.jadi(); matahari((.5,-.8,-.32),2.6,(1,.80,.62),.12); dunia((.92,.80,.72),(.70,.68,.74),(.46,.52,.66),1.05); kamera((0,0,1.7),4,52,.05)
def jalan():
    TB,TD=Tumpuk(mat('bt'),True),Tumpuk(mat('dn',tr=.45)); pj=lambda y:.6+2.4*np.sin(y*.045)
    def fz(x,y): d=np.abs(x-pj(y)); al=.19*np.exp(-((d-.95)/.26)**2); return .16*fbm(x*.5,y*.5,4)-al+.10*np.exp(-((d-1.5)/.3)**2)+np.clip(d-2.2,0,3)*.13+np.where(x>pj(y)+4,(x-pj(y)-4)*.24,0)-np.where(x<pj(y)-4.5,np.clip(-(x-pj(y)+4.5),0,8)*.22,0)
    def fc(X,Y,Z): d=np.abs(X-pj(Y))[...,None]; n=fbm(X*1.1,Y*1.1,5)[...,None]; m=np.clip((d-2.2)/.8,0,1); return A([.24,.135,.075])*(.5+.95*n)*(1-m)+A([.115,.13,.045])*(.5+n)*m
    lahan(-60,60,.6,170,620,420,fz,fc,mat('tn',.28,spek=.16),1.7)
    lahan(-9,12,1,70,60,60,lambda x,y:x*0-.045,lambda X,Y,Z:np.ones(X.shape+(3,))*A([.10,.06,.045]),mat('air',.02,spek=.82),1.,False)
    lahan(-260,-6,8,420,60,60,lambda x,y:x*0-1.15,lambda X,Y,Z:np.ones(X.shape+(3,))*A([.30,.13,.07]),mat('danau',.05,spek=.7),1.,False)
    N=4200; ty=2.2+rng.random(N)**1.3*48; tx=pj(ty)+rng.uniform(-1,1,N)*(ty*.62+4); d=abs(tx-pj(ty)); m=(d>2.35)&(tx>pj(ty)-8)&(fbm(tx*.3,ty*.3,3)>.36); rumput(tx[m],ty[m],fz,.28+.55*rng.random(m.sum())**1.4,(.12,.19,.04),(.38,.25,.08),14,.013,.09)
    for i,(x,y,H) in enumerate(((9.5,16,9),(13,24,11),(17,30,10),(-9,34,9),(24,44,12),(11.5,40,10))): kelapa(TB,TD,x,y,float(fz(A(x),A(y))),H,i+20)
    for i in range(50): y=rng.uniform(16,90); x=pj(y)+rng.uniform(6,40); daun(TD,[x,y,float(fz(A(x),A(y)))+.6],rng.uniform(.8,2.2),A([.09,.15,.045])*rng.uniform(.6,1.3),120)
    TB.jadi(); TD.jadi(); matahari((.45,-1,-.24),5.5,(1,.52,.22)); matahari((-.3,1,-.7),1.7,(.72,.6,1),.5); SENJA(1.2); kamera((0,0,1.65),0,54,.05)
def dalam_truk():
    T,TE=Tumpuk(mat('ruang')),Tumpuk(mat('lampu',emit=1.5)); K,G=Tumpuk(mat('logam',.25,spek=.35),True),Tumpuk(mat('kaca',.05,tr=.5,spek=.25),True); U,KN,TS=A([.23,.10,.42]),A([.80,.48,.07]),A([.05,.36,.33])
    L,D,H=8.4,4.4,3.
    for i in range(30): kotak(T,0,.6+i*.2,-.05,L+3,.19,.05,A([.34,.18,.08])*rng.uniform(.75,1.25))
    Y=6.4
    for i in range(42): x=-L/2+(i+.5)*L/42; jd=-2.9<x<1.2; c=U*rng.uniform(.9,1.12); (kotak(T,x,Y,0,.195,.08,1.12,KN*rng.uniform(.9,1.1)),kotak(T,x,Y,2.32,.195,.08,H-2.32,c)) if jd else (kotak(T,x,Y,0,.195,.08,1.12,KN*rng.uniform(.9,1.1)),kotak(T,x,Y,1.12,.195,.08,H-1.12,c))
    kotak(T,0,Y-.07,1.08,L,.08,.10,TS); kotak(T,-.85,Y-.10,2.28,4.3,.12,.10,KAYU*1.6); kotak(T,-.85,Y-.10,1.10,4.3,.14,.08,KAYU*1.6); [kotak(T,x,Y-.08,1.12,.09,.1,1.2,KAYU*1.6) for x in(-2.95,-.85,1.25)]
    for g in(-1,1):
        for i in range(28): 
            y=.6+i*.21
            if g>0 and 3.3<y<4.9: kotak(T,g*L/2,y,2.42,.08,.2,H-2.42,U); continue
            kotak(T,g*L/2,y,0,.08,.2,1.12,KN*rng.uniform(.9,1.1)); kotak(T,g*L/2,y,1.12,.08,.2,H-1.12,U*rng.uniform(.9,1.12))
    for y in(3.25,4.95): kotak(T,L/2-.05,y,0,.16,.12,2.5,TS)
    kotak(T,L/2-.05,4.1,2.42,.16,1.8,.12,TS); kotak(T,0,3.5,H,L+.4,D+4,.08,A([.55,.50,.38])); [kotak(T,x,3.5,H-.12,.12,D+4,.12,TS) for x in(-3.2,-1.1,1.1,3.2)]
    # meja masak dan rak
    kotak(T,-.85,5.75,0,4.6,.75,.86,KAYU*1.5); kotak(T,-.85,5.7,.86,4.8,.95,.08,KAYU*2.2)
    for i in range(12): kotak(T,-3.0+i*.392,5.36,.08,.03,.02,.72,GELAP*2)
    tabung(K,[[-2.2,5.65,.94],[-2.2,5.65,1.36]],.32,A([.62,.63,.66]),24); tabung(K,[[-2.2,5.65,1.36],[-2.2,5.65,1.40]],[.35,.28],A([.7,.7,.73]),24); tabung(K,[[-1.25,5.65,.94],[-1.25,5.65,1.0],[-1.25,5.65,1.14]],[.12,.30,.42],A([.10,.10,.11]),24)
    for i,(x,c) in enumerate(zip(np.arange(-.35,1.4,.24),(A([.30,.04,.02]),A([.10,.32,.05]),A([.80,.45,.05]),A([.30,.04,.02]),A([.85,.82,.72]),A([.10,.32,.05]),A([.80,.45,.05])))): tabung(G,np.c_[np.full(6,x),np.full(6,5.85),[.94,1.22,1.28,1.34,1.42,1.44]],[.075,.075,.05,.028,.028,.034],c,14)
    for x,r_ in((2.35,0),(3.3,0)): 
        for zz in(1.55,2.1): kotak(T,2.8,Y-.22,zz,2.3,.36,.05,KAYU*2.)
    for zz in(1.6,2.15):
        for i in range(8): x=1.8+i*.28; h=rng.uniform(.2,.34); tabung(G,[[x,Y-.22,zz],[x,Y-.22,zz+h]],.10,[A([.75,.30,.06]),A([.80,.60,.20]),A([.12,.35,.10]),A([.65,.18,.30]),A([.85,.80,.65])][i%5],14); tabung(K,[[x,Y-.22,zz+h],[x,Y-.22,zz+h+.04]],.105,TS*1.4,14)
    # meja dan bangku pelanggan
    for x in(-2.7,2.55): 
        kotak(T,x,3.95,.72,1.7,.8,.07,A([.55,.28,.11])); [kotak(T,x+a,3.95+b,0,.08,.08,.72,KAYU*1.4) for a in(-.7,.7) for b in(-.3,.3)]
        for a in(-.5,.5): tabung(K,[[x+a,3.15,0],[x+a,3.15,.42]],[.13,.13],A([.45,.45,.47]),12); tabung(K,[[x+a,3.15,.42],[x+a,3.15,.50]],.21,[A([.75,.25,.42]),TS*1.5][int(a>0)],20)
        tabung(G,[[x-.1,4.05,.79],[x-.1,4.05,.95]],.06,A([.85,.6,.2]),12); tabung(G,[[x+.16,4.1,.79],[x+.16,4.1,1.02]],.05,A([.35,.05,.02]),12)
    # lampu gantung
    s=np.linspace(-L/2,L/2,60); kb=lambda x:2.86-.30*np.abs(np.sin((x+L/2)/L*np.pi*4)); tabung(T,np.c_[s,np.full(60,4.7),kb(s)],.013,GELAP,5)
    for i,x in enumerate(np.arange(-3.8,4,.52)): z=float(kb(x))-.10; tabung(TE,np.c_[np.full(5,x),np.full(5,4.7),z+A([-.07,-.05,0,.05,.07])],[.02,.05,.065,.045,.02],[A([1,.72,.28]),A([.35,1,.85]),A([1,.45,.62])][i%3],10); titik((x,4.6,z-.05),9,[(1,.72,.35),(.5,1,.85),(1,.55,.65)][i%3],.06)
    [titik((x,3.0,2.45),85,(1,.72,.42),.25) for x in(-2.4,0,2.4)]; [t.jadi() for t in(T,TE,K,G)]
    matahari((.2,-1,-.2),2.,(1,.5,.25)); SENJA(.9); kamera((0,-2.2,1.55),0,56,.0)
def _tambang(timbun=0):
    T,TE=Tumpuk(mat('bj')),Tumpuk(mat('lp',emit=14)); TB=Tumpuk(mat('bt'),True); cx,cy,a,b=6,84,84,64; TG=5.; DS=4
    def fz(x,y):
        d=np.maximum(np.abs(x-cx)/a,np.abs(y-cy)/b); q=np.clip((1-d)*11.,0,DS); f=q-np.floor(q); z=-(np.floor(q)+np.clip(f/.18,0,1)*(q<DS))*TG; z=np.where(d>=1,0,z+0); n=fbm(x*.35,y*.35,4)
        z=np.where(d<1,z,0)+(n-.45)*.7; 
        if timbun: z=np.maximum(z,-6+11*fbm(x*.035+3,y*.035,4)-5*np.clip(1-d,0,1)+1.0*fbm(x*.4,y*.4,3))
        tb=1/(1+np.exp((y-18.2-.9*np.sin(x*.35)+1.2*fbm(x*.5,y*.1,3))*4.))/(1+np.exp((x-1.4-1.1*np.sin(y*.5)-.8*fbm(x*.1+3,y*.9,3))*3.)); z=np.maximum(z,-30+44.4*tb+.35*n)   # tebing tempat tiga nisan
        return z+np.where(d>1,np.clip(d-1.05,0,2)*np.where(y>cy,34,5)*fbm(x*.03+5,y*.03,3),0)
    ab=A([.27,.262,.262]) if not timbun else A([.23,.135,.075])
    def fc(X,Y,Z): n=fbm(X*.6,Y*.6,5)[...,None]; p=(fbm(X*.02,Z*1.1,3)>.5)[...,None]; return ab*(.45+.9*n)*np.where(p,1.18,.85)
    lahan(-150,160,2.5,230,1000,820,fz,fc,mat('tn'),1.5,False)
    def menara(x,y,z,h,ke,en,ukur=1.):
        for i in(-1,1):
            for j in(-1,1): tabung(T,[[x+i*1.1*ukur,y+j*1.1*ukur,z],[x+i*.35*ukur,y+j*.35*ukur,z+h]],.09*ukur,A([.22,.23,.25]),5)
        for q in np.linspace(.12,.95,7): w=(1.1*(1-q)+.35*q)*ukur; [tabung(T,[[x-w,y+j*w,z+h*q],[x+w,y+j*w,z+h*q]],.05*ukur,A([.22,.23,.25]),4) for j in(-1,1)]
        kotak(T,x,y,z+h,3.4*ukur,.5,1.5*ukur,A([.12,.12,.13]))
        for i in range(3):
            for j in range(2): kotak(TE if not timbun else T,x+(i-1)*1.05*ukur,y-.3,z+h+.15*ukur+j*.68*ukur,.85*ukur,.1,.52*ukur,A([1.,.94,.78]) if not timbun else A([.3,.3,.3]))
        if not timbun: sorot((x,y-.8,z+h+.5),ke,en,(1,.93,.80),75,.6)
    menara(-52,151,0,20,(-20,90,-20),170000,1.8); menara(6,151,0,23,(6,90,-20),210000,1.9); menara(64,151,0,20,(34,90,-20),170000,1.8); menara(-84,84,0,18,(-20,84,-20),100000,1.7); menara(96,88,0,18,(40,84,-20),100000,1.7); menara(-46,26,0,13,(-14,60,-18),50000,1.3)
    if not timbun:
        lb=-TG*DS; kotak(T,44,86,lb+7,3.4,74,1.6,A([.36,.37,.39]),.30); [kotak(T,44-math.sin(.30)*i,86+math.cos(.30)*i,lb,.8,.8,7,A([.25,.26,.28])) for i in range(-32,34,9)]
        for x,y,q in((-22,72,.15),(-4,80,.12),(14,88,.10),(-30,100,3.2),(-8,106,3.15),(16,112,3.1),(30,68,1.4),(-40,84,1.2),(2,62,.3)):
            z=float(fz(A(x),A(y)))+.3; kotak(T,x,y,z+.7,6.2,2.7,2.2,A([.17,.175,.19]),q); kotak(T,x,y,z+2.9,5.6,2.2,.7,A([.09,.09,.10]),q); [tabung(T,[[x+a_*math.cos(q)-s*math.sin(q),y+a_*math.sin(q)+s*math.cos(q),z],[x+a_*math.cos(q)-(s+.5)*math.sin(q),y+a_*math.sin(q)+(s+.5)*math.cos(q),z]],.85,A([.05,.05,.055]),12) for a_ in(-2.,3.6) for s in(-1.6,1.2)]; kotak(T,x+3.9*math.cos(q),y+3.9*math.sin(q),z+.5,1.9,2.5,2.5,A([.24,.25,.27]),q); [kotak(TE,x+4.95*math.cos(q),y+4.95*math.sin(q)+s,z+1.,.12,.5,.4,A([1.,.85,.45]),q) for s in(-.8,.8)]; sorot((x+5.2*math.cos(q),y+5.2*math.sin(q),z+1.6),(x+18*math.cos(q),y+18*math.sin(q),z-1),1500,(1,.85,.5),60)
        sorot((-11,9,24),(-4,14,14.5),1500,(1,.80,.55),70,.5); matahari((-.3,1,-.8),.40,(.50,.60,1.),.6); dunia((.10,.11,.15),(.05,.06,.10),(.015,.02,.045),.8)
    else:
        for i in range(70): g=np.random.default_rng(i); x=g.uniform(-60,70); y=g.uniform(30,140); s=g.uniform(.5,2.6); z=float(fz(A(x),A(y))); tabung(TB,[[x,y,z-.6],[x+.2*s,y,z+s*.7]],[s,s*.55],ab*g.uniform(.7,1.2),7,.22,i)
        for i in range(34): g=np.random.default_rng(i+300); x=g.uniform(-52,60); y=g.uniform(36,130); z=float(fz(A(x),A(y))); an=g.uniform(0,6.28); L=g.uniform(4,11); q=np.linspace(0,1,8); tabung(TB,np.c_[x+np.cos(an)*L*q,y+np.sin(an)*L*q,z-.5+L*.20*np.sin(q*np.pi)+g.normal(0,.05*L,8)*q],.34*(1.1-q*.9),A([.21,.13,.08]),7,.12,i)
        matahari((-.75,-.45,-.30),6.2,(1,.70,.42),.03); matahari((-.3,1,-.7),.6,(.7,.75,1),.5); dunia((1.,.72,.50),(.72,.62,.70),(.36,.46,.68),.75)
    [t.jadi() for t in(T,TE,TB)]; kamera((0,0,20.2),-13.5,54,.0)
def tambang(): _tambang(0)
def tambang_tertimbun(): _tambang(1)
def gua():
    TB=Tumpuk(mat('akar'),True); n1,n2=420,300; ph,yy=np.meshgrid(np.linspace(0,2*np.pi,n1),1.0+30*np.linspace(0,1,n2)**1.3); R=(6.2+.055*yy)*(.72+.75*fbm(np.cos(ph)*2.2+4+yy*.02,np.sin(ph)*2.2+yy*.33,5)); lk=np.abs(fbm(np.cos(ph)*7+yy*.7,np.sin(ph)*7+yy*.9,4)-.47); R=R-1.3*np.exp(-(lk/.05)**2)*.35
    X=np.cos(ph)*R*1.25+.2; Z=np.sin(ph)*R*.82+3.6; Zd=np.where(Z<.45,.12+.42*fbm(X*.5,yy*.5,4)+.12*(Z-.45),Z); lub=((X-.6)**2/3.4+(yy-14.5)**2/9<1)&(Z>3.6)
    n=fbm(X*1.4+yy,Z*1.4+yy*.6,5)[...,None]; C=A([.27,.215,.18])*(.45+.95*n); i=np.arange((n2-1)*n1).reshape(n2-1,n1)[:,:-1].ravel(); buang=lub.ravel()[i]|lub.ravel()[i+n1+1]; i=i[~buang]
    T=Tumpuk(mat('bt',.4,spek=.05)); T.V=[np.c_[X.ravel(),yy.ravel(),Zd.ravel()]]; T.C=[C.reshape(-1,3)]; T.F=np.c_[i,i+1,i+n1+1,i+n1].tolist(); T.n=n1*n2; T.jadi(); B=Tumpuk(mat('batu'))
    kotak(B,0,32,-6,40,.5,30,A([.10,.08,.07]))
    for k in range(90):
        g=np.random.default_rng(k); y=g.uniform(3.5,26); x=g.uniform(-1,1)*(4.5+y*.12); s=g.uniform(.10,.62)*(1.6 if abs(x)>3 else .8)
        if abs(x-.3)<1.7 and y<11: continue
        v=g.normal(0,1,(26,3)); v/=np.linalg.norm(v,axis=1,keepdims=True); v*=A([s,s,s*.75])*g.uniform(.82,1.12,(26,1)); import bmesh; bm=bmesh.new(); [bm.verts.new(q) for q in v]; r=bmesh.ops.convex_hull(bm,input=bm.verts); bm.verts.index_update(); B.tambah(A([w.co[:] for w in bm.verts])+[x,y,.35+s*.35],[[w.index for w in f.verts] for f in bm.faces],A([.30,.235,.19])*g.uniform(.7,1.25)); bm.free()
    def akar(p0,ar,L,r,se,n=2):
        g=np.random.default_rng(se); p=[A(p0,float)]; d=A(ar,float); d/=np.linalg.norm(d); m=16
        for k in range(m):
            d=d+g.normal(0,.20,3)*[1,1,.7]; d/=np.linalg.norm(d); p.append(p[-1]+d*L/m)
            if n and k in(5,9,12) : akar(p[-1],d+g.normal(0,.75,3),L*.42,r*.5,se*7+k,n-1)
        tabung(TB,p,r*np.linspace(1,.22,m+1),A([.50,.31,.17])*g.uniform(.8,1.15),9,.10,se)
    for k,(p,a_,L,r) in enumerate((((6.4,9,6.6),(-.35,-.25,-1),6.6,.30),((6.9,11.5,7.),(-.5,-.1,-1),7.4,.36),((6.6,7.2,5.4),(-.25,.15,-1),5.2,.20),((-6.4,12,6.8),(.55,-.1,-1),6.4,.26),((-6.6,16,7.),(.5,-.1,-.8),7,.28),((3.4,13.5,8.2),(-.1,-.1,-1),4.4,.20),((-2.6,15,8.4),(.15,0,-1),4.2,.18),((7.,14.5,5.6),(-1,-.15,-.35),6.,.24))): akar(p,a_,L,r,k+3)
    B.jadi(); TB.jadi(); sorot((.6,14.6,17),(.3,13.6,0),16000,(.70,.82,1.),34,.4); titik((.3,12,3.2),190,(.55,.68,1.),1.5); titik((-1.5,1.6,3.4),170,(1,.66,.36),.6); titik((5.2,7.,3.2),150,(1,.68,.38),.5); titik((-4.5,18,2.),420,(.4,.5,.9),1.); titik((3.5,24,3.),520,(.45,.55,.9),1.2); dunia((.02,.022,.035),(.02,.022,.035),(.02,.022,.035),1.5); kamera((0,-.6,1.7),5,58,.0)
def fajar():
    TB,TD=Tumpuk(mat('bt'),True),Tumpuk(mat('dn',tr=.45)); 
    def gn(cx,cy,H,R,se,n=300):
        t,r=np.meshgrid(np.linspace(-np.pi,0,n*2),np.linspace(0,1,n)**1.25); ang=t*7+se; w=fbm(np.cos(t)*3.1+se+r*1.3,np.sin(t)*3.1+r*1.3,4); pr=(np.exp(-3.1*r)-np.exp(-3.1))/(1-np.exp(-3.1)); lk=np.abs(np.sin(ang*1.55+w*7+r*2))**.7; z=H*pr-H*.16*(1-lk)*np.clip((r-.03)/.1,0,1)*np.sqrt(r)*np.exp(-2.2*r)*1.9; z=np.where(r<.028,np.minimum(z,H*.915+H*.03*w),z); T=Tumpuk(mat('gn'),True); m=n*2; i=np.arange((n-1)*m).reshape(n-1,m)[:,:-1].ravel(); T.V=[np.c_[(cx+r*R*np.cos(t)).ravel(),(cy+r*R*np.sin(t)).ravel(),z.ravel()-40]]; T.C=[np.ones((n*m,3))*A([.13,.16,.17])]; T.F=np.c_[i,i+1,i+m+1,i+m].tolist(); T.n=n*m; T.jadi()
    gn(-520,2300,640,1900,1.7); gn(1500,3400,560,1900,4.2); gn(-2400,3900,520,1900,7.)
    fb=lambda x,y:-26+26*fbm(x*.010+3,y*.014,5)+9*fbm(x*.045,y*.06,4)-np.clip((90-y)/90,0,1)*16
    lahan(-1500,1500,14,2200,900,700,fb,lambda X,Y,Z:np.ones(X.shape+(3,))*A([.98,.84,.82]),mat('kabut',tr=.35),2.4)
    lahan(-900,900,40,1500,300,300,lambda x,y:-30+46*np.abs(fbm(x*.006+9,y*.006,5)-.42)*2+np.abs(x)*.03,lambda X,Y,Z:np.ones(X.shape+(3,))*A([.10,.17,.08]),mat('bk'),2.)
    g=np.random.default_rng(5)
    def tajuk(x,y,zt,s,n=26):
        tabung(TB,[[x,y,zt-22*s],[x+.2*s,y,zt-3*s],[x,y,zt]],[.55*s,.36*s,.12*s],A([.30,.20,.13]),9,.12)
        for _ in range(n): a=g.uniform(0,6.28); u=g.random(); r=(1.2+4.2*np.sin(np.pi*min(u*.75+.18,1)))*s*g.uniform(.4,1); c=A([x+math.cos(a)*r,y+math.sin(a)*r,zt-u*8.5*s]); daun(TD,c,g.uniform(1.,1.7)*s,A([.17,.30,.07])*g.uniform(.7,1.35),70,(.20,.36),.55); tabung(TB,[[x,y,c[2]-1.2*s],c],[.13*s,.04*s],A([.30,.20,.13]),5)
    tajuk(-.5,17,-2.9,1.05,34)
    for _ in range(150):
        y=30+g.random()**1.5*190; x=g.uniform(-1,1)*y*.62
        if abs(x)<4 and y<42: continue
        tajuk(x,y,g.uniform(-15,-6)-y*.02,g.uniform(.9,1.5),12)
    TB.jadi(); TD.jadi(); matahari((-.72,-.75,-.20),5.2,(1,.66,.36),.03); matahari((.2,1,-.6),1.4,(.70,.78,1),.5); dunia((1.,.70,.45),(.80,.62,.66),(.28,.42,.72),1.1); kamera((0,0,1.6),-3,54,.02)
# ---------- adegan 2: tempat yang sama dengan bingkai lebih lebar supaya kamera bisa bergerak. Ukuran lewat UKURAN=LxT, 1884 = jarak lensa halaman() dalam piksel
def _sud(px): return math.degrees(2*math.atan(px/2/1884))
def halaman_lebar(): halaman(); kamera((-.7,-4.6,1.9),1.5,_sud(2160),.1326)
def hutan_lebar(): hutan(); kamera((0,0,1.6),4,_sud(2240),.0343)
def papan(T,x,y,z,w,h,c,nx=9,nz=70,tegak=1):   # papan kayu berserat; tegak=1 menghadap -y, 0 menghadap +x
    a,b=np.meshgrid(np.linspace(-.5,.5,nx),np.linspace(0,1,nz)); q=x*7.3+y*3.1; u=a*w; s=fbm((u+q)*26,b*h*.9+q,4); m=fbm((u+q)*5,b*h*2.2+q*3,3); k=np.exp(-(((u-.05*math.sin(q*9))/.028)**2+((b*h-(.5+.5*math.sin(q*5))*h*.9)/.05)**2)); r=.55+.62*s+.30*m-.38*k; r=r*np.where(np.abs(a)>.46,.55,1)
    V=np.c_[x+u.ravel(),np.full(u.size,y),z+(b*h).ravel()] if tegak else np.c_[np.full(u.size,x),y+u.ravel(),z+(b*h).ravel()]; i=np.arange((nz-1)*nx).reshape(nz-1,nx)[:,:-1].ravel(); T.tambah(V,np.c_[i,i+1,i+nx+1,i+nx].tolist(),np.asarray(c)*r.reshape(-1,1))
def balai():
    halaman(); T=Tumpuk(mat('sisi')); [papan(T,1.36,9.0+(i+.5)*.27,.55,.265,2.78,KAYU*rng.uniform(.95,1.42)*A([1.3,1.15,1.]),tegak=0) for i in range(18)]; T.jadi(); kamera((4.35,4.1,1.62),-5,_sud(2240),0)
def dinding_rumah():   # dinding samping rumah, tempat Semeru Kecil menggambar
    TK,hal=Tumpuk(mat('kayu')),Tumpuk(mat('hal'),True); TA=Tumpuk(mat('atap')); TB,TD=Tumpuk(mat('bt'),True),Tumpuk(mat('dn',tr=.45)); TL=Tumpuk(mat('lampu',emit=1.))
    fz=lambda x,y:.05*fbm(x*.6,y*.6,3); lahan(-9,9,-4.6,.6,360,160,fz,tanah(fz,A([.42,.24,.13]),(.09,.16,.04),.50),mat('tn'),1.)
    for i in range(26): w=.62; kotak(TK,-8+i*w+(.0),0,-.1,w*.94,.34,.48+rng.uniform(-.02,.02),A([.30,.28,.26])*rng.uniform(.75,1.2))   # pondasi batu
    n=64; b=.27; kotak(TK,-7,.07,.3,3.6,.03,3.,GELAP*.5); kotak(TK,3.2,.07,.3,13.4,.03,3.,GELAP*.5); kotak(TK,0,.2,-.1,18,.03,.5,GELAP*.5)
    for i in range(n):
        x=-8.6+(i+.5)*b; c=KAYU*rng.uniform(.95,1.42)*A([1.3,1.15,1.])
        if -5.0<x<-3.5: kotak(TK,x,0,.38,b*.97,.08,.95,c); kotak(TK,x,0,2.45,b*.97,.08,.9,c); papan(TK,x,-.045,.38,b*.97,.95,c); papan(TK,x,-.045,2.45,b*.97,.9,c)
        else: kotak(TK,x,0,.38,b*.97,.08,2.95,c); papan(TK,x,-.045,.38,b*.97,2.95,c)
    kotak(TK,0,-.06,.36,17.4,.10,.13,GELAP*1.6); kotak(TK,-4.25,-.07,1.28,1.8,.14,.10,GELAP*1.6); kotak(TK,-4.25,-.07,2.42,1.8,.14,.10,GELAP*1.6)
    for q in(-5.1,-4.25,-3.4): kotak(TK,q,-.06,1.33,.08,.10,1.12,GELAP*1.4)
    for g in(-1,1): kotak(TK,-4.25+g*1.28,-.11,1.33,.78,.05,1.1,A([.10,.26,.20]))
    TL.tambah([[-5.2,.5,1.2],[-3.3,.5,1.2],[-3.3,.5,2.6],[-5.2,.5,2.6]],[[0,1,2,3]],[[.50,.20,.06],[.50,.20,.06],[.95,.50,.16],[.95,.50,.16]])
    kotak(TA,0,-.55,3.12,17.6,1.35,.07,GENTENG*.8); [kotak(TK,-8.3+i*1.4,-.5,3.0,.10,1.2,.12,KAYU*.9) for i in range(13)]
    gentong(hal,5.1,-.75,0,.72,A([.33,.15,.09])); gentong(hal,-1.95,-.55,0,.42,A([.28,.13,.08]))
    N=420; tx=rng.uniform(-8,8,N); ty=-.32-rng.random(N)**2*2.6; m=(fbm(tx*.7+7,ty*.7+3,4)>.47); rumput(tx[m],ty[m],fz,.08+.17*rng.random(m.sum()),(.12,.21,.045),(.34,.26,.08),12,.007,.06)
    for i,x in enumerate((-4.6,-1.2,2.6,5.6)): kelapa(TB,TD,x-11.6,-12.6-i%2,0,7.2+.5*(i%3),20+i)   # di luar bingkai, bayangannya jatuh di dinding
    [t.jadi() for t in(TK,TA,TB,TD,TL,hal)]; matahari((.78,.86,-.36),4.8,(1,.60,.30),.012); matahari((-.5,.8,-.6),.8,(.62,.55,1),.5); SENJA(1.1); kamera((.75,-5.2,1.32),0,_sud(3000),.0)
globals()[nama]()
r=sc.render; r.engine='CYCLES'; UK=[int(v) for v in os.environ.get('UKURAN','1920x1080').split('x')]; r.resolution_x=int(UK[0]*S); r.resolution_y=int(UK[1]*S); r.film_transparent=True; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'; sc.cycles.samples=spp; sc.cycles.use_denoising=True; sc.cycles.max_bounces=5; sc.cycles.use_adaptive_sampling=True; sc.cycles.adaptive_threshold=.03; sc.cycles.sample_clamp_indirect=6; sc.view_settings.view_transform='Standard'; r.use_persistent_data=True
r.threads_mode='FIXED'; r.threads=int(os.environ.get('INTI','4'))
a=time.time(); r.filepath=os.path.abspath(f'{nama}.png'); bpy.ops.render.render(write_still=True); b=time.time()
m=bpy.data.materials.new('z'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); o=t.nodes.new('ShaderNodeOutputMaterial'); e=t.nodes.new('ShaderNodeEmission'); c=t.nodes.new('ShaderNodeCameraData'); t.links.new(c.outputs['View Distance'],e.inputs[1]); t.links.new(e.outputs[0],o.inputs[0]); sc.view_layers[0].material_override=m
sc.cycles.samples=4; sc.cycles.use_denoising=False; sc.cycles.max_bounces=0; sc.view_settings.view_transform='Raw'; r.image_settings.file_format='OPEN_EXR'; r.image_settings.color_depth='32'; r.filepath=os.path.abspath(f'{nama}_z.exr'); bpy.ops.render.render(write_still=True); print('OK',nama,round(b-a,1),round(time.time()-b,1),flush=True)
