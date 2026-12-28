# Kode Sketsa Indonesia

Simpan tiap blok sesuai nama filenya. Taruh `SEMERU-DESAIN-FINAL.jpg` dua folder di atas `kode/adegan/`. Urutan pemakaiannya ada di CLAUDE.md bagian 10.

Kode tokoh (`kode/tokoh/`) dan gambar jadinya (`tokoh/`) cuma ada di `Sketsa-Indonesia.zip`, supaya file ini nggak terlalu panjang.

## kode/adegan/buat.sh

```sh
#!/bin/sh
# Bangun ulang video contoh Telaga Bening dari awal (sekitar 20-30 menit di 2 inti CPU)
# Siapkan: pip install bpy opencv-python-headless numpy scipy soundfile cairocffi playwright ; ffmpeg dan Chrome harus ada
set -e
for l in gunung desa kosong bukit rumputkaki rumputdepan; do [ -f $l.png ] || [ -f $l.webp ] || python3 alam.py $l 1.5 32; done
[ -f semeru.npz ] || python3 tokoh.py
python3 film.py 0 351 a.mp4 & python3 film.py 351 702 b.mp4 & wait
python3 bunyi.py   # butuh narasi.wav dari kode/suara/narator.py
ffmpeg -v error -y -i n2.wav -i latar.wav -filter_complex "[0]highpass=f=70,equalizer=f=220:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1:g=1.5,aecho=0.9:0.3:32:0.09,acompressor=threshold=-20dB:ratio=2.5:attack=10:release=180,volume=2.2,pan=stereo|c0=c0|c1=c0[a];[1]volume=1.15[b];[a][b]amix=2:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=12" -ar 44100 suara.wav
printf "file a.mp4\nfile b.mp4\n" > l.txt
ffmpeg -v error -y -f concat -i l.txt -i suara.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart hasil.mp4
```

## kode/adegan/alam.py

```python
# Alam 3D Telaga Bening. Pakai: python3 alam.py <gunung|desa|kosong|bukit|rumputkaki|rumputdepan> 1.5 32
import bpy,numpy as np,sys,time,math
lapis=sys.argv[1]; S=float(sys.argv[2]); spp=int(sys.argv[3]); rng=np.random.default_rng(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
def mesh(n,v,f,mat,smooth=False,col=None):
    m=bpy.data.meshes.new(n); m.from_pydata(v.tolist() if hasattr(v,'tolist') else v,[],f.tolist() if hasattr(f,'tolist') else f)
    if col is not None:
        a=m.color_attributes.new('c','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.c_[col,np.ones(len(col))].astype(np.float32).ravel())
    if smooth: m.polygons.foreach_set('use_smooth',[True]*len(m.polygons))
    o=bpy.data.objects.new(n,m); sc.collection.objects.link(o); m.materials.append(mat); return o
def mat(n,c=None,tr=0,rough=.9,emit=None,vc=False):
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); out=t.nodes.new('ShaderNodeOutputMaterial')
    if emit: e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*emit[0],1); e.inputs[1].default_value=emit[1]; t.links.new(e.outputs[0],out.inputs[0]); return m
    d=t.nodes.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=(*(c or (1,1,1)),1); last=d
    if vc: a=t.nodes.new('ShaderNodeVertexColor'); a.layer_name='c'; t.links.new(a.outputs[0],d.inputs[0])
    if tr:
        l=t.nodes.new('ShaderNodeBsdfTranslucent'); l.inputs[0].default_value=d.inputs[0].default_value
        if vc: t.links.new(a.outputs[0],l.inputs[0])
        x=t.nodes.new('ShaderNodeMixShader'); x.inputs[0].default_value=tr; t.links.new(d.outputs[0],x.inputs[1]); t.links.new(l.outputs[0],x.inputs[2]); last=x
    t.links.new(last.outputs[0],out.inputs[0]); return m
# derau halus
P=rng.random((256,256))
def ns(x,y):
    xi,yi=np.floor(x).astype(int),np.floor(y).astype(int); u,v=x-xi,y-yi; u=u*u*(3-2*u); v=v*v*(3-2*v); g=lambda a,b:P[a%256,b%256]
    return (g(xi,yi)*(1-u)+g(xi+1,yi)*u)*(1-v)+(g(xi,yi+1)*(1-u)+g(xi+1,yi+1)*u)*v
def fbm(x,y,o=5): 
    s=0;a=.5
    for i in range(o): s=s+a*ns(x+17*i,y+31*i); x=x*2.03;y=y*2.03;a*=.5
    return s
def grid(x,y,z):
    h,w=x.shape; v=np.c_[x.ravel(),y.ravel(),z.ravel()]; i=np.arange((h-1)*w).reshape(h-1,w)[:,:-1].ravel()
    return v,np.c_[i,i+1,i+w+1,i+w]
CAMZ=9.
def bukit(x,y): # punggung bukit di depan
    c=6.75+.9*np.clip(np.abs(x+1.0)/9,0,1.6)**1.6+.5*(fbm(x*.22+5,y*.22,3)-.45)
    return c-((y-15)/11)**2*np.where(y>15,5.5,.55)
if lapis=='gunung':
    def kerucut(cx,cy,H,R,se,n=520):
        t,r=np.meshgrid(np.linspace(-np.pi,0,n*2),np.linspace(.0,1,n)**1.25)
        ang=t*7+se; w=fbm(np.cos(t)*3.1+se+r*1.3,np.sin(t)*3.1+r*1.3,4)
        prof=np.exp(-3.1*r)-np.exp(-3.1)
        lekuk=np.abs(np.sin(ang*1.55+w*7+r*2.0))**.7; lek2=np.abs(np.sin(ang*4.1+w*15+r*5))
        z=H*(prof/(1-np.exp(-3.1)))*(1-.02*(r<.02)) - H*.16*(1-lekuk)*np.clip((r-.03)/.10,0,1)*np.sqrt(r)*np.exp(-2.2*r)*1.9 - H*.05*(1-lek2)*np.clip((r-.03)/.10,0,1)*np.sqrt(r)*np.exp(-2*r)*1.6 + H*.03*(fbm(r*30+se,t*22,4)-.5)
        z=np.where(r<.028,z.min(axis=1,keepdims=True)*0+np.minimum(z,H*.915+H*.03*w),z)
        X=cx+r*R*np.cos(t)*1.0; Y=cy+r*R*np.sin(t)
        return grid(X,Y,z)
    g=mat('g',(.10,.13,.10))
    v,f=kerucut(330,2700,650,2300,1.7); mesh('g1',v,f,g,True)
    v,f=kerucut(-1500,4300,560,2100,4.2,380); mesh('g2',v,f,g,True)
    v,f=kerucut(2500,4000,520,2100,8.4,380); mesh('g3',v,f,g,True)
if lapis in('desa','kosong'):
    X,Y=np.meshgrid(np.linspace(-520,520,1300),385+515*np.linspace(0,1,900)**1.25)
    d=(Y-400)/500; tepi=26*(fbm(X*.012+3,Y*0+1,3)-.5); e=np.clip((Y-400-tepi)/420,-.06,1)
    kanan=1/(1+np.exp(-(X-70)/38)); kiri=1/(1+np.exp((X+330)/40))
    Z=np.sign(e)*np.abs(e)**.75*(26+112*kanan+44*kiri)*(.62+.75*fbm(X*.0075+9,Y*.0075,2))
    st=7.5; q=Z/st; fq=q-np.floor(q); qq=np.floor(q)+np.clip((fq-.84)/.16,0,1); teras=kanan*(Z>3)*(Z<88); Zt=np.where((teras>.5)&(q>=1),qq*st-1.2,Z)
    n=fbm(X*.06,Y*.06,4); rata=(fq<.79); basah=(np.floor(q)%3==1)|(np.floor(q)%5==3)
    hij=np.stack([.085+.05*n,.17+.10*n,.035+.02*n],-1); sawah=np.where(rata[...,None],np.where(basah[...,None],np.array([.95,.62,.60]),np.stack([.30+.14*n,.52+.16*n,.08+.03*n],-1)),np.array([.05,.12,.03]))
    C=np.where((teras>.5)[...,None],sawah,hij)
    mati=lapis=='kosong'
    if mati: C=C*0+np.stack([.20+.12*n,.115+.06*n,.07+.03*n],-1)
    def teras_halus():
        xs=np.linspace(66,520,900); ix=np.searchsorted(X[0],xs).clip(1,X.shape[1]-1); a=(xs-X[0][ix-1])/(X[0][ix]-X[0][ix-1])
        ZZ=np.maximum.accumulate(Z[:,ix-1]*(1-a)+Z[:,ix]*a,0)+np.linspace(0,1e-3,len(Z))[:,None]; yy=Y[:,0]
        lv=[];zz=[];cc=[]
        for k in range(1,12):
            bs=(k%3==1)|(k%5==3); c=np.array([.95,.60,.60]) if bs else np.array([.30,.55,.09])*(1+.25*((k*7)%3-1))
            if mati: c=np.array([.27,.16,.09])*(1+.2*((k*7)%3-1))
            gl=np.array([.10,.20,.05]) if not mati else np.array([.17,.10,.06])
            for q_,dz,w_ in((0,0,gl),(.012,.0,gl),(.014,.95,gl*1.7),(.05,.95,gl*1.9),(.052,.15,c),(.4,.15,c*1.0),(.985,.15,c*.9),(1,.15,gl)): lv.append((k+q_)*st); zz.append(k*st+dz); cc.append(w_)
        lv=np.array(lv); YY=np.stack([np.interp(lv,ZZ[:,i],yy) for i in range(len(xs))],1); XX=np.repeat(xs[None],len(lv),0); H_=np.repeat(np.array(zz)[:,None],len(xs),1)
        lewat=lv[:,None]>ZZ[-1][None]; H_=np.where(lewat,ZZ[-1][None]-3,H_)
        nn=.8+.5*fbm(XX*.05,YY*.05,3); v,f=grid(XX,YY,H_-.4); mesh('ts',v,f,mat('ts',vc=True),False,(np.array(cc)[:,None,:]*nn[...,None]).reshape(-1,3))
    v,f=grid(X,Y,Zt-.4); mesh('tepi',v,f,mat('t',vc=True),True,C.reshape(-1,3))
    teras_halus()
    def zt(x,y): i=np.argmin(abs(X[0]-x)); j=np.argmin(abs(Y[:,0]-y)); return float(Zt[j,i])-.4
    # pohon rindang
    V=[];K=[]
    def daun(c,rr,wr,m):
        n=rng.normal(0,1,(m,3)); n/=np.linalg.norm(n,axis=1,keepdims=True); n[:,2]=np.abs(n[:,2])*.95-.25; p=c+n*rr*rng.uniform(.72,1.08,(m,1))*[1,1,.82]
        a=rng.normal(0,1,(m,3)); a/=np.linalg.norm(a,axis=1,keepdims=True); b=np.cross(a,n); b/=np.linalg.norm(b,axis=1,keepdims=True)+1e-6; q=rr*rng.uniform(.10,.19,(m,1))
        V.append(np.stack([p-a*q,p+b*q*.7,p+a*q,p-b*q*.7],1).reshape(-1,3)); K.append(np.repeat(wr*(.55+.6*(n[:,2:]+.3))*rng.uniform(.75,1.3,(m,1)),4,0))
    for _ in range(420 if mati else 2500):
        x=rng.uniform(-470,470); y=403+(rng.random()**1.5)*400
        if x>92 and zt(x,y)<84 and rng.random()<.955: continue
        if -240<x<-30 and y<468 and rng.random()<.93: continue
        z=zt(x,y)
        if z<.3: continue
        r_=rng.uniform(3.2,7.6); wr=np.array([.05,.15,.045])*rng.uniform(.75,1.5)+[rng.uniform(0,.05),rng.uniform(0,.03),0]
        if mati: wr=np.array([.13,.075,.045])*rng.uniform(.6,1.3)
        for b in range(3): daun(np.array([x,y,z+r_*.8])+rng.normal(0,.5,3)*r_*[1,1,.45],r_*rng.uniform(.6,.95),wr,26 if mati else 130)
    V=np.concatenate(V); mesh('pohon',V,np.arange(len(V)).reshape(-1,4),mat('ph',vc=True,tr=.35),False,np.clip(np.concatenate(K),.004,1))
if lapis=='desa':
    dd,at,lp,ky=mat('d',(.33,.20,.11)),mat('a',(.34,.12,.06)),mat('l',emit=((1,.60,.17),1.15)),mat('k',(.10,.06,.035))
    def rumah(x,y,w,s=1):
        z=max(zt(x,y),.2)+1.2; d=w*.8;h=w*.42
        box=lambda a,b,c,p,q,r:np.array([[a+i*p,b+j*q,c+k*r] for k in(0,1) for j in(-1,1) for i in(-1,1)],float)
        bf=np.array([[0,1,5,4],[2,3,7,6],[0,2,6,4],[1,3,7,5],[4,5,7,6],[0,1,3,2]])
        mesh('b',box(x,y,z,w/2,d/2,h),bf,dd)
        for i in(-1,1): mesh('tg',box(x+i*w*.42,y-d*.42,z-3,w*.025,w*.025,3),bf,ky)
        e=.72*w;ed=.68*d;t=h; a1=np.array([[x-e,y-ed,z+t*.86],[x+e,y-ed,z+t*.86],[x+e,y+ed,z+t*.86],[x-e,y+ed,z+t*.86],[x-e*.55,y-ed*.4,z+t*1.35],[x+e*.55,y-ed*.4,z+t*1.35],[x+e*.55,y+ed*.4,z+t*1.35],[x-e*.55,y+ed*.4,z+t*1.35],[x-e*.38,y,z+t*2.2],[x+e*.38,y,z+t*2.2]])
        mesh('at',a1,[[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7],[4,5,9,8],[6,7,8,9],[5,6,9],[7,4,8]],at)
        for i in(-.26,.26): mesh('j',np.array([[x+i*w-w*.085,y-d/2-.06,z+h*.3],[x+i*w+w*.085,y-d/2-.06,z+h*.3],[x+i*w+w*.085,y-d/2-.06,z+h*.72],[x+i*w-w*.085,y-d/2-.06,z+h*.72]]),[[0,1,2,3]],lp)
    for x,y,w in[(-205,428,15),(-182,418,17),(-158,432,15),(-136,416,19),(-110,428,16),(-88,417,17),(-66,431,14),(-170,452,14),(-122,450,15),(-94,449,14),(-44,424,13),(-226,440,13)]: rumah(x,y,w)
    # dermaga & perahu
    for i in range(9): 
        p=np.array([[-126+a*1.6,404-i*3.2-b*3.0,.9] for b in(0,1) for a in(-1,1)],float); mesh('dm',p,[[0,1,3,2]],ky)
def kelapa(x,y,z,H,mt,mb,se):
    r=np.random.default_rng(se); V=[];F=[];o=0; lean=r.uniform(-.28,.28); t=np.linspace(0,1,12); cx=x+lean*H*t**1.7; cz=z+H*t; R=H*.021*(1.25-.6*t)
    a=np.linspace(0,2*np.pi,8)[:-1]
    v=np.array([[cx[i]+R[i]*np.cos(b),y+R[i]*np.sin(b),cz[i]] for i in range(12) for b in a]); f=[[i*7+j,i*7+(j+1)%7,(i+1)*7+(j+1)%7,(i+1)*7+j] for i in range(11) for j in range(7)]
    mesh('bt',v,f,mb,True); top=np.array([cx[-1],y,cz[-1]])
    for k in range(17):
        an=k/17*2*np.pi*3+r.uniform(-.2,.2); up=r.uniform(-.15,1.0); L=H*r.uniform(.34,.46); s=np.linspace(0,1,24); dr=np.array([np.cos(an),np.sin(an)])
        hz=L*s*(1-.18*s); vz=L*(up*s-(.55+.5*up)*s**2.1); mid=np.c_[top[0]+dr[0]*hz,top[1]+dr[1]*hz,top[2]+vz]
        sd=np.array([-dr[1],dr[0],0])
        for i in range(1,23):
            ll=L*.30*np.sin(np.pi*(s[i]*.86+.12))**.7
            for g in(-1,1):
                p=mid[i]; tip=p+sd*g*ll*.75+np.array([dr[0]*ll*.45,dr[1]*ll*.45,-ll*.42]); w_=(mid[i]-mid[i-1])*.42
                V+= [p-w_,p+w_,tip]; F.append([o,o+1,o+2]); o+=3
    mesh('dn',np.array(V),F,mt)
if lapis in('desa','kosong'):
    mt,mb=mat('dn',(.075,.13,.035),tr=.45),mat('bt',(.13,.09,.06)); r=np.random.default_rng(3)
    tit=[(-240,412,27),(-196,409,31),(-149,408,28),(-102,408,33),(-78,410,27),(-52,412,31),(-24,411,26),(-8,414,30),(32,412,27),(-300,412,29),(-331,414,25),(-165,436,34),(60,415,24),(-270,430,33),(10,432,31),(95,411,24),(108,413,29)]
    for i,(x,y,H) in enumerate(tit):
        if lapis=='kosong' and i not in(0,7,13): continue
        kelapa(x,y,max(zt(x,y),0),H*1.42,mt,mb,i)
if lapis in('bukit','rumputdepan','rumputkaki'):
    if lapis in('bukit','rumputkaki'):
        X,Y=np.meshgrid(np.linspace(-26,26,400),np.linspace(1,34,240)); Z=bukit(X,Y); n=fbm(X*.5,Y*.5,4)
        v,f=grid(X,Y,Z); lapis=='bukit' and mesh('tn',v,f,mat('tn',vc=True),True,np.stack([.05+.05*n,.075+.05*n,.022+.01*n],-1).reshape(-1,3))
        N=15000; ty=rng.uniform(5.2,24,N); tx=rng.uniform(-1,1,N)*(ty*.62+2); lebat=fbm(tx*.35+2,ty*.35,3); keep=rng.random(N)<np.clip((lebat-.26)*4.0,.12,1)
        jalan=np.abs(tx-(-1.2+.9*np.sin(ty*.28)))<.55; keep&=~(jalan&(rng.random(N)<.8)); tx,ty=tx[keep],ty[keep]
        if lapis=='rumputkaki': kk=(ty>7.4)&(ty<10.7); tx,ty=tx[kk],ty[kk]
        tinggi=.42+.5*rng.random(len(tx))**1.5
    else:
        N=230; tx=rng.uniform(-1,1,N); ty=rng.uniform(2.0,3.4,N); tx=tx*(ty*.55+.2); tinggi=(.22+.5*rng.random(N))*(.35+1.1*np.abs(tx/(ty*.55))**1.5)
    nb=15; T=len(tx); bx=np.repeat(tx,nb)+rng.normal(0,.075,T*nb); by=np.repeat(ty,nb)+rng.normal(0,.075,T*nb); H=np.repeat(tinggi,nb)*rng.uniform(.55,1.25,T*nb)
    bz=bukit(bx,by) if lapis!='rumputdepan' else np.full(T*nb,CAMZ-1.12)
    an=rng.uniform(0,2*np.pi,T*nb); ln=rng.uniform(.12,.75,T*nb); ws=.011+.012*rng.random(T*nb); ws*=1 if lapis!='rumputdepan' else .6
    s=np.array([0,.35,.7,1.]); V=[];C=[]
    k=rng.random(T*nb)[:,None]; kg=np.repeat(rng.random(T),nb)[:,None]
    da=np.where(k*.55+kg*.45<.60,1,0); c0=da*np.array([.10,.17,.035])+(1-da)*np.array([.36,.23,.07]); c0=c0*rng.uniform(.65,1.35,(T*nb,1))
    for i,si in enumerate(s):
        x=bx+np.cos(an)*ln*H*si**2; y=by+np.sin(an)*ln*H*si**2; z=bz-.03+H*si*(1-.25*ln*si)
        w=ws*(1-si*.92); px,py=1,.25
        V+= [np.c_[x-w*px,y-w*py,z],np.c_[x+w*px,y+w*py,z]]; C+= [c0*(.45+.8*si)]*2
    M=T*nb; v=np.concatenate(V); b=np.arange(M); f=np.concatenate([np.c_[b+2*i*M,b+(2*i+1)*M,b+(2*i+3)*M,b+(2*i+2)*M] for i in range(3)])
    mesh('rp',v,f,mat('rp',vc=True,tr=.55),False,np.concatenate(C))
    # bunga alang-alang
    A=420 if lapis=='bukit' else 26; ay=rng.uniform(6.5,22,A) if lapis=='bukit' else rng.uniform(2.2,3.2,A); ax=rng.uniform(-1,1,A)*(ay*.62+1 if lapis=='bukit' else ay*.56)
    if lapis=='bukit': kk=fbm(ax*.35+2,ay*.35,3)>.42; ax,ay=ax[kk],ay[kk]
    V=[];F=[];C=[];o=0
    for x,y in zip(ax,ay):
        if lapis!='bukit': continue
        z=float(bukit(np.array(x),np.array(y))) if lapis=='bukit' else CAMZ-1.12; H=rng.uniform(.75,1.25) if lapis=='bukit' else rng.uniform(.55,1.0); l=rng.uniform(-.1,.32); q=np.linspace(0,1,7); sx=x+l*H*q**2; sz=z+H*q; w=.006
        for i in range(6): V+= [[sx[i]-w,y,sz[i]],[sx[i]+w,y,sz[i]],[sx[i+1]+w,y,sz[i+1]],[sx[i+1]-w,y,sz[i+1]]]; F.append([o,o+1,o+2,o+3]); C+=[[.3,.24,.1]]*4; o+=4
        L=H*.26
        for j in range(150):
            u=rng.random(); p=np.array([x+l*H*(1+u*.26)**2,y,z+H+u*L]); a=rng.uniform(0,2*np.pi); r=.075*np.sin(np.pi*(u*.85+.1))*rng.uniform(.6,1.2)*(1 if lapis=='bukit' else .8); e=p+np.array([np.cos(a)*r+l*.05,np.sin(a)*r,r*1.1]); w=.0032
            V+= [(p-[w,0,0]).tolist(),(p+[w,0,0]).tolist(),e.tolist()]; F.append([o,o+1,o+2]); C+=[[.86,.78,.66]]*3; o+=3
    if V: mesh('al',np.array(V),F,mat('al',vc=True,tr=.65),False,np.array(C))
# cahaya
W=bpy.data.worlds.new('w'); sc.world=W; W.use_nodes=True; nt=W.node_tree; bg=nt.nodes['Background']; tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); cr=nt.nodes.new('ShaderNodeValToRGB')
nt.links.new(tc.outputs['Generated'],sp.inputs[0]); nt.links.new(sp.outputs[2],cr.inputs[0]); nt.links.new(cr.outputs[0],bg.inputs[0]); e=cr.color_ramp.elements; e[0].position=0; e[0].color=(1.0,.42,.20,1); e[1].position=.75; e[1].color=(.20,.20,.52,1); m=e.new(.22); m.color=(.86,.36,.42,1); bg.inputs[1].default_value=1.25
sn=bpy.data.lights.new('s','SUN'); sn.energy=6.5; sn.color=(1,.50,.20); sn.angle=.02; so_=bpy.data.objects.new('s',sn); sc.collection.objects.link(so_)
from mathutils import Vector
so_.rotation_euler=Vector((.27,-1,-.17)).to_track_quat('-Z','Y').to_euler()   # matahari di kiri tengah, rendah
f2=bpy.data.lights.new('f','SUN'); f2.energy=1.5; f2.color=(.62,.55,1); f2.angle=.5; fo=bpy.data.objects.new('f',f2); sc.collection.objects.link(fo); fo.rotation_euler=Vector((-.3,1,-.7)).to_track_quat('-Z','Y').to_euler()
cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); sc.collection.objects.link(cam); sc.camera=cam; cam.location=(0,0,CAMZ); cam.rotation_euler=(math.pi/2,0,0); cd.angle=math.radians(50); cd.clip_end=20000; cd.clip_start=.05
cd.shift_y=.04*1080/1920
r=sc.render; r.engine='CYCLES'; r.resolution_x=int(1920*S); r.resolution_y=int(1080*S); r.film_transparent=True; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'; r.image_settings.color_depth='8'
sc.cycles.samples=spp; sc.cycles.use_denoising=(lapis!='gunung'); sc.cycles.max_bounces=4; sc.cycles.use_adaptive_sampling=True; sc.cycles.adaptive_threshold=.03
sc.view_settings.view_transform='Standard'
if lapis=='rumputdepan': cd.dof.use_dof=True; cd.dof.focus_distance=14; cd.dof.aperture_fstop=.9
import os; r.filepath=os.path.abspath(f'{lapis}.png'); a=time.time(); bpy.ops.render.render(write_still=True); print('OK',lapis,round(time.time()-a,1),'dtk',flush=True)
```

## kode/adegan/tokoh.py

```python
# Potong Semeru dari desain final, tambah mata kedip dan pensil besar. Hasil: semeru.npz
import cv2,numpy as np
im=cv2.imread('../../SEMERU-DESAIN-FINAL.jpg'); h,w=im.shape[:2]
P=260; R=200; W,H=w+2*P,h+2*R
hs=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); bg=((hs[...,0]>82)&(hs[...,0]<100)&(hs[...,1]>70)&(hs[...,2]>190)).astype(np.uint8)
n,l,st,_=cv2.connectedComponentsWithStats(bg,connectivity=4)
b2=np.zeros_like(bg)
for i in range(1,n):
    if st[i,4]>700: b2[l==i]=1
fg=1-b2; fg=cv2.morphologyEx(fg.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
n,l,st,_=cv2.connectedComponentsWithStats(fg,connectivity=8); k=1+np.argmax(st[1:,4]); fg=(l==k).astype(np.uint8)
print('potongan',st[1:,4][st[1:,4]>200])
C=np.full((H,W,3),(31,33,35),np.uint8); C[R:R+h,P:P+w]=im
A=np.zeros((H,W),np.uint8); A[R:R+h,P:P+w]=fg*255
INK=(23,20,20)
# topi terpotong di tepi kiri: tutup garisnya
y0=np.where(fg[:,2])[0]; print('tepi kiri',y0.min(),y0.max(),'tepi atas',np.where(fg[2])[0][[0,-1]] if fg[2].any() else None)
cv2.imwrite('tepi.png',im[380:780,0:300])
np.savez('mask.npz',A=A,C=C)
import cairocffi as ca, math
rng=np.random.default_rng(5)
def lukis(fn,W=W,H=H):
    s=ca.ImageSurface(ca.FORMAT_ARGB32,W,H); c=ca.Context(s); c.set_line_cap(ca.LINE_CAP_ROUND); c.set_line_join(ca.LINE_JOIN_ROUND); fn(c); return np.frombuffer(bytes(s.get_data()),np.uint8).reshape(H,W,4).astype(np.float32)/255
ink=(.10,.095,.09)
tp=cv2.dilate(255-A,np.ones((15,15),np.uint8))>0; cb=C.astype(int); bocor=tp&(A>0)&(cb[...,0]>cb[...,2]+12); C[bocor]=INK
base=np.dstack([C[...,:3].astype(np.float32)/255*(cv2.GaussianBlur(A,(5,5),0)/255.)[...,None],cv2.GaussianBlur(A,(5,5),0)/255.])
def goyang(pts,a=3,n=16):
    o=[]
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        m=max(2,int(math.hypot(x1-x0,y1-y0)/n))
        for i in range(m): t=i/m; o.append((x0+(x1-x0)*t+rng.normal(0,a*.35),y0+(y1-y0)*t+rng.normal(0,a*.35)))
    return o+[pts[-1]]
def jalur(c,p,tutup=False):
    c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; 
    if tutup: c.close_path()
# --- tambal tepi gambar yang terpotong
def tambal(c):
    c.set_source_rgb(*ink)
    c.set_line_width(40); jalur(c,goyang([(P+24,R+548),(P-2,R+572),(P+2,R+592),(P+30,R+612)],1)); c.stroke()
    # jerami kiri atas
    for w_,k in((62,ink),(28,(1.,.80,.33))): c.set_source_rgb(*k); c.set_line_width(w_); jalur(c,[(P+6,R+521),(P-46,R+508)]); c.stroke()
    c.set_source_rgb(*ink); c.set_line_width(34); jalur(c,goyang([(P+20,R+492),(P+34,R+520),(P+40,R+545)],1)); c.stroke()
def atas(c):
    c.set_source_rgb(*ink); c.set_line_width(17); jalur(c,goyang([(P+628,R+7),(P+710,R+3),(P+810,R+1),(P+900,R+3),(P+972,R+7)],1)); c.stroke()
def over(b,t): return b*(1-t[...,3:])+t
full=over(over(base,lukis(tambal)),lukis(atas))
# --- mata tertutup (kedip)
kulit=C[R+930,P+800][::-1]/255.
def kedip(c):
    s=w/1659
    for ex in(635,877):
        c.set_source_rgb(*kulit); c.save(); c.translate(P+ex*s,R+842*s); c.scale(56*s,60*s); c.arc(0,0,1,0,7); c.restore(); c.fill()
        c.set_source_rgb(*ink); c.set_line_width(20*s); jalur(c,goyang([(P+(ex-40)*s,R+856*s),(P+(ex-18)*s,R+868*s),(P+(ex+18)*s,R+868*s),(P+(ex+40)*s,R+856*s)],1,8)); c.stroke()
    c.set_line_width(42*s)
    for a,b in(((543,730),(690,790)),((824,790),(978,732))): jalur(c,goyang([(P+a[0]*s,R+a[1]*s),(P+b[0]*s,R+b[1]*s)],1.5,12)); c.stroke()
ke=over(full,lukis(kedip))
# --- pensil besar di punggung (kayu jati, ujung arang)
def pensil(c):
    s=w/1659; x0,y0=P+1395*s,R+1905*s; x1,y1=P+118*s,R-108*s; L=math.hypot(x1-x0,y1-y0); c.translate(x0,y0); c.rotate(math.atan2(y1-y0,x1-x0)); hw=78*s
    def poli(p,k,lw=26): 
        jalur(c,goyang(p+[p[0]],3),True); c.set_source_rgb(*k); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw*s); c.stroke()
    u=270*s
    poli([(0,-hw*.92),(95*s,-hw*.98),(95*s,hw*.98),(0,hw*.92),(-26*s,hw*.5),(-26*s,-hw*.5)],(.93,.47,.52))
    poli([(95*s,-hw*1.06),(210*s,-hw*1.06),(210*s,hw*1.06),(95*s,hw*1.06)],(.80,.62,.30))
    for q in(130,172): c.set_source_rgb(.55,.38,.15); c.set_line_width(12*s); jalur(c,goyang([(q*s,-hw*.85),(q*s,hw*.85)],1)); c.stroke()
    poli([(210*s,-hw),(L-u,-hw),(L-u,hw),(210*s,hw)],(.63,.37,.17))
    c.set_source_rgb(.74,.47,.23); c.rectangle(225*s,-hw*.30,L-u-240*s,hw*.52); c.fill()
    c.set_source_rgb(.42,.23,.10); c.set_line_width(9*s)
    for k in range(26):
        a=rng.uniform(240*s,L-u-160*s); q=rng.uniform(-.75,.75)*hw; jalur(c,goyang([(a,q),(a+rng.uniform(50,150)*s,q+rng.uniform(-4,4))],1)); c.stroke()
    poli([(L-u,-hw),(L-u+34*s,-hw*.62),(L-u+8*s,-hw*.33),(L-u+40*s,0),(L-u+8*s,hw*.33),(L-u+34*s,hw*.62),(L-u,hw),(L,0)],(.96,.80,.56),24)
    jalur(c,goyang([(L-u,-hw),(L,0),(L-u,hw)],2)); c.set_source_rgb(*ink); c.set_line_width(26*s); c.stroke()
    jalur(c,goyang([(L-92*s,-hw*.36),(L+4*s,0),(L-92*s,hw*.36),(L-76*s,0)],2),True); c.set_source_rgb(.17,.16,.17); c.fill_preserve(); c.set_line_width(14*s); c.stroke()
pn=lukis(pensil)
np.savez_compressed('semeru.npz',badan=(full*255).clip(0,255).astype(np.uint8),kedip=(ke*255).clip(0,255).astype(np.uint8),pensil=(pn*255).clip(0,255).astype(np.uint8))
def lihat(t,n):
    b=np.full((H,W,3),(.80,.62,.75),np.float32); q=over(pn,t); b=b*(1-q[...,3:])+q[...,:3]; cv2.imwrite(n,cv2.resize((b.clip(0,1)*255).astype(np.uint8),None,fx=.38,fy=.38,interpolation=cv2.INTER_AREA))
lihat(full,'s1.jpg'); lihat(ke,'s2.jpg')
a=cv2.imread('s1.jpg');b=cv2.imread('s2.jpg'); cv2.imwrite('s.jpg',np.hstack([a,b]))
```

## kode/adegan/film.py

```python
# Gabungkan lapisan jadi video. Foto: python3 film.py foto 2 9.5 18 | Klip: python3 film.py 0 351 a.mp4
import cv2,numpy as np,sys,json,subprocess,math,cairocffi as ca
cv2.setNumThreads(1)
W,H,FPS=1920,1080,30; HOR,WL=583,634; SX,SY=560,372; K=1.5; DUR=23.4
f32=np.float32
def fbm(h,w,sx,sy,o=6,seed=1):
    r=np.random.default_rng(seed); out=np.zeros((h,w),f32); a=.5
    for i in range(o):
        gh,gw=max(3,int(h/sy)+3),max(3,int(w/sx)+3); out+=a*cv2.resize(r.random((gh,gw)).astype(f32),(w,h),interpolation=cv2.INTER_CUBIC); a*=.55; sx/=2.1; sy/=2.1
    return (out-out.min())/(out.max()-out.min())
def ss(a,b,x): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
# ---------- langit
lw,lh=int(W*K),int(H*K); MX=300  # margin awan
def langit():
    w,h=lw,lh; hor=HOR*K; sx,sy=SX*K,SY*K; Y0=np.arange(h,dtype=f32)/hor
    st=[(0,(38,44,104)),(.28,(92,72,150)),(.52,(190,98,150)),(.72,(246,134,104)),(.88,(255,178,92)),(1.,(255,214,130)),(3,(255,214,130))]
    b=np.stack([np.interp(Y0,[a for a,_ in st],[c[k]/255 for _,c in st]) for k in range(3)],-1).astype(f32)[:,None].repeat(w,1)
    X,Y=np.meshgrid(np.arange(w,dtype=f32),np.arange(h,dtype=f32)); d=np.hypot((X-sx)*.8,(Y-sy)*1.25)/K
    b+=np.exp(-d/430)[...,None]*np.array([.42,.24,.06],f32)+np.exp(-d/120)[...,None]*np.array([.5,.40,.20],f32)
    dd=np.hypot(X-sx,Y-sy)/K; q=np.clip((47-dd)/2,0,1)[...,None]; b=b*(1-q)+q*np.array([1.5,1.36,1.0],f32)
    W2=w+2*MX; X,Y=np.meshgrid(np.arange(W2,dtype=f32)-MX,np.arange(h,dtype=f32)); d=np.hypot((X-sx)*.8,(Y-sy)*1.25)/K; c=np.zeros((h,W2,3),f32); al=np.zeros((h,W2,1),f32); k=K
    for seed,sxk,syk,th,op in((3,520,95,.50,.92),(8,300,42,.55,.8)):
        n=fbm(h+40,W2,sxk*k,syk*k,7,seed); up=n[20:20+h]; n1=n[30:30+h]; lo=n[16:16+h]; tb=ss(th,th+.20,n1); tepi=np.clip((n1-lo)*8+.42,0,1)[...,None]
        near=np.exp(-d/620)[...,None]; ly=np.clip(Y/hor,0,1)[...,None]
        gel=(1-ly)*np.array([.30,.24,.46],f32)+ly*np.array([.62,.32,.42],f32); trg=(1-near)*np.array([1.06,.60,.50],f32)+near*np.array([1.30,.98,.56],f32)
        a=(tb*op*np.clip(1.15-ly[...,0]*.55,0,1)*np.clip((hor*.985-Y)/(hor*.12),0,1)*np.clip((d-34)/70,.25,1))[...,None]; c=c*(1-a)+(gel*(1-tepi)+trg*tepi)*a; al=al*(1-a)+a
    return b,np.dstack([c,al])
import os
def baca(f): f=f if os.path.exists(f) else f[:-3]+'webp'; a=cv2.imread(f,-1).astype(f32)/255; a=np.dstack([a[...,2::-1]*a[...,3:],a[...,3:]]); return a
S0,AW=langit()
Yg,Xg=np.mgrid[0:lh,0:lw].astype(f32)/K
near=np.exp(-np.hypot(Xg-SX,Yg-SY)/430)[...,None]; hangat=np.array([.93,.50,.44],f32)*(1-near)+np.array([1.,.70,.36],f32)*near
def gng():
    g=baca('gunung.png'); a=g[...,3:]; t=np.clip((Yg-150)/(HOR-150),0,1)[...,None]; mk=.36+.44*t**1.3
    return np.dstack([(g[...,:3]*np.array([.80,.64,1.02]))*(1-mk)+(hangat*np.array([.52,.48,.78])*(1-t)+hangat*t*.95)*a*mk,a]).astype(f32)
def tepi(f,mt):
    d=baca(f); a=d[...,3:]; k=.17 if not mt else .24; return np.dstack([d[...,:3]*(1-k)*(1.08 if not mt else 1.)+hangat*a*k*.8,a]).astype(f32)
def u8(a): return (np.clip(a,0,1)*255+.5).astype(np.uint8)
G=gng(); D=tepi('desa.png',0); M_=tepi('kosong.png',1)
BK=baca('bukit.png')*np.array([1.08,.98,.98,1],f32); RK=baca('rumputkaki.png')*np.array([1.05,.95,.95,1],f32); RD=baca('rumputdepan.png')*np.array([.55,.50,.55,1],f32)
del Yg,Xg,near
# riak: derau periodik
def per(n,b0,b1,seed):
    r=np.random.default_rng(seed); F=np.fft.fft2(r.normal(size=(n,n))); q=np.fft.fftfreq(n)*n; R=np.hypot(*np.meshgrid(q,q)); F*=np.exp(-((R-b0)/b1)**2); z=np.fft.ifft2(F).real; return (z/z.std()).astype(f32)
N1,N2=per(1024,22,14,1),per(1024,70,40,2)
def warp(L,z,F,pan,w=W,h=H,off=0,dx=0):
    s=z/K; M=np.array([[s,0,F[0]*(1-z)+pan[0]-dx*s],[0,s,F[1]*(1-z)+pan[1]+off]],f32); return cv2.warpAffine(L,M,(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT if L.shape[2]==4 else cv2.BORDER_REPLICATE)
def ov(b,t): return b*(1-t[...,3:])+t[...,:3]
def burung(t,seed,x0,y0,v):
    r=np.random.default_rng(seed); o=[]
    for i in range(9): o.append((x0+v*t+r.uniform(-150,150),y0-6*t+r.uniform(-55,55)+5*math.sin(t*1.3+i),r.uniform(9,17),math.sin(t*r.uniform(8,11)+i)))
    return o
def latar(t,z,F,pan,m,bur=None):
    """langit+gunung+tepian+air. z zoom, F titik fokus, m: 0 dulu, 1 sekarang"""
    k={'l':.10,'g':.30,'d':.60}; zz=lambda q:1+(z-1)*(.55+.45*q/.6); pp=lambda q:(pan[0]*(.35+.65*q/.6),pan[1])
    zd=zz(.6); wl=int(round(zd*(WL-F[1])+F[1]+pan[1])); hh=max(wl,H-wl)+40; off=hh-wl
    A=warp(S0,zz(.0),F,pp(0),W,hh,off); A=ov(A,warp(AW,zz(.0),F,pp(0),W,hh,off,dx=MX-(t*7)*K))
    if bur:
        for x,y,s,fl in bur:
            for sg in(-1,1): cv2.polylines(A,[np.array([[x,y+off],[x+sg*s*.55,y+off-s*(.35+.45*fl)],[x+sg*s*1.25,y+off-s*.25*fl]]).round().astype(np.int32)],False,(.16,.12,.22),2,cv2.LINE_AA)
    A=ov(A,warp(G,zz(.3),F,(pp(.3)[0],pan[1]),W,hh,off)); A=ov(A,warp(M_ if m else D,zd,F,pp(.6),W,hh,off))
    n=H-wl; p=(np.arange(n,dtype=f32)+1)/ (H*.45); q=p+.035; xs=(np.arange(W,dtype=f32)-W/2)
    u=(xs[None]*.055/q[:,None]**.8+t*7)%1024; v=(np.repeat((150*q**-.5)[:,None],W,1)+t*17)%1024
    a=cv2.remap(N1,u.astype(f32),v.astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); b=cv2.remap(N2,((u*1.3-t*21)%1024).astype(f32),((v*1.7+t*13)%1024).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    ka=np.clip(p*2.2,.06,1)[:,None]; nn=(a*.62+b*.38)
    my=hh-1-(np.arange(n,dtype=f32)[:,None]*1.0+2)+nn*(3+9*ka); mx=xs[None]+W/2+(a*2.5+b*1.5)*ka
    R=cv2.remap(A,np.broadcast_to(mx,(n,W)).astype(f32),np.clip(my,0,hh-1).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    pp_=np.clip(p,0,1)[:,None,None]; fr=(.93-.30*pp_) if not m else (.88-.34*pp_); dl=np.array([.09,.20,.33] if not m else [.42,.19,.09],f32)
    air=R*fr*(1 if not m else np.array([1.,.86,.80],f32))+dl*(1-fr)
    sxo=zz(0)*(SX-F[0])+F[0]+pp(0)[0]; kl=np.clip((nn-1.05)*2.2,0,1)*np.exp(-np.abs(xs[None]+W/2-sxo)/(50+330*np.clip(p,0,1)[:,None])); air+=kl[...,None]*np.array([1.,.74,.40],f32)*1.0
    O=np.empty((H,W,3),f32); O[:wl]=A[off:off+wl] if wl>0 else 0; O[wl:]=air
    tp=np.exp(-np.abs(np.arange(H)-wl)/5.)[:,None,None]*.18; return (O*(1-tp)+tp*np.array([1,.72,.5],f32)).astype(f32)
YY,XX=np.mgrid[0:H,0:W].astype(f32); GS=[fbm(H//4,W//4+400,90,70,3,s)-.5 for s in(5,6)]
def rumput(L,t,z,F,pan,amp):
    o=int((t*55)%400); g=cv2.resize(GS[0][:,o:o+W//4],(W,H)); ay=np.sin(t*2.1+XX*.006+g*9)*.5+np.sin(t*3.7+XX*.013+YY*.01)*.22+g*1.6
    d=amp*ay; s=K/z; mx=(XX-(F[0]*(1-z)+pan[0])+d)*s; my=(YY-(F[1]*(1-z)+pan[1])-np.abs(d)*.12)*s
    return cv2.remap(L,mx.astype(f32),my.astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
# ---------- Semeru
q=np.load('semeru.npz'); CS=.46; ov4=lambda b,t:b*(1-t[...,3:])+t
def siap(n):
    p=q['pensil'][...,[2,1,0,3]].astype(f32)/255; b=q[n][...,[2,1,0,3]].astype(f32)/255; r=[cv2.resize(i,None,fx=CS,fy=CS,interpolation=cv2.INTER_AREA) for i in(p,b)]; o=[]
    for i in r:
        a=i[...,3]; sh=cv2.GaussianBlur(cv2.warpAffine(a,np.array([[1,0,11],[0,1,8]],f32),(a.shape[1],a.shape[0])),(0,0),4); rim=np.clip(a*(1-sh),0,1)[...,None]
        h,w=a.shape; gx=np.linspace(0,1,w)[None,:,None]; tint=np.array([1.0,.86,.80])*(1-gx)+np.array([.80,.70,.86])*gx; gy=np.linspace(1.04,.84,h)[:,None,None]
        o.append(np.dstack([np.clip(i[...,:3]*tint*gy+rim*np.array([1.,.55,.18])*.95,0,a[...,None]),a]).astype(f32))
    return ov4(o[0],o[1]).astype(f32)
SM,SK=siap('badan'),siap('kedip'); ch,cw=SM.shape[:2]; cy,cx=np.mgrid[0:ch,0:cw].astype(f32); sk=1728/1659*CS; ox,oy=260*CS,200*CS
kx,ky=ox+1100*sk,oy+385*sk; wp=ss(0,1,np.clip((cx-kx)/(300*sk),0,1))*(cy<oy+505*sk)*(cy>oy+120*sk)*np.clip(1-ss(oy+455*sk,oy+505*sk,cy),0,1); lebih=np.clip((cx-kx)/(280*sk),0,1); wp=wp*np.where((cy>oy+340*sk)&(cx>ox+1330*sk),0,1)
wp=cv2.GaussianBlur(wp.astype(f32),(0,0),5)
hm=ss(oy+1480*sk,oy+1830*sk,cy)*np.clip(1-ss(oy+1840*sk,oy+1930*sk,cy),0,1); hm=hm*(ss(ox+600*sk,ox+300*sk,cx) if 0 else np.maximum(1-ss(ox+300*sk,ox+600*sk,cx),ss(ox+960*sk,ox+1180*sk,cx)*(1-ss(ox+1215*sk,ox+1260*sk,cx)))); hm=cv2.GaussianBlur(hm.astype(f32),(0,0),6)
def semeru(t,z,x,y,kd):
    T=SK if kd else SM; dx=wp*(7*np.sin(t*4.3+lebih*3))+hm*(5*np.sin(t*2.6+cy*.01)); dy=wp*(13*np.sin(t*5.1+lebih*4)); fy=oy+2100*sk; br=1+.0065*np.sin(t*2.2)
    s=z*.80; a=math.radians(.5*math.sin(t*1.1)); 
    L=cv2.remap(T,cx-dx,cy-dy,cv2.INTER_LINEAR); fx=ox+780*sk; co,si=math.cos(a)*s,math.sin(a)*s
    M=np.array([[co,-si*br,x-co*fx+si*br*fy],[si,co*br,y-si*fx-co*br*fy]],f32); return cv2.warpAffine(L,M,(W,H),flags=cv2.INTER_AREA if s<.7 else cv2.INTER_LINEAR)
# ---------- kuda-kuda lukisan
EW,EH=760,760; ink=(.10,.095,.09)
def kuda():
    r=np.random.default_rng(3); s=ca.ImageSurface(ca.FORMAT_ARGB32,EW,EH); c=ca.Context(s); c.set_line_join(ca.LINE_JOIN_ROUND); c.set_line_cap(ca.LINE_CAP_ROUND)
    def pl(p,k,lw=9):
        o=[]
        for (a,b),(d,e) in zip(p,p[1:]+p[:1]):
            m=max(2,int(math.hypot(d-a,e-b)/14)); o+=[(a+(d-a)*i/m+r.normal(0,.9),b+(e-b)*i/m+r.normal(0,.9)) for i in range(m)]
        c.move_to(*o[0]); [c.line_to(*i) for i in o]; c.close_path(); c.set_source_rgb(*k); c.fill_preserve(); c.set_source_rgb(*ink); c.set_line_width(lw); c.stroke()
    kay=(.55,.31,.17)
    pl([(362,20),(392,20),(398,600),(368,600)],(.42,.23,.13)); pl([(150,380),(182,384),(110,742),(76,738)],kay); pl([(580,384),(612,380),(690,738),(656,742)],kay)
    pl([(60,70),(700,58),(708,452),(66,466)],(.80,.45,.20),11); pl([(88,98),(673,87),(680,426),(94,438)],(.99,.96,.89),7); pl([(84,452),(690,440),(696,474),(88,488)],kay); pl([(335,34),(428,32),(430,84),(338,86)],(.30,.17,.52),8)
    return np.frombuffer(bytes(s.get_data()),np.uint8).reshape(EH,EW,4).astype(f32)/255
KD=kuda(); KD=np.dstack([KD[...,2::-1],KD[...,3]])
def isi():
    A=latar(2.,1.,(700,560),(0,0),0); c=A[250:790,20:950]; c=cv2.resize(np.clip(c,0,1),(585,339),interpolation=cv2.INTER_AREA); g=cv2.bilateralFilter((c*255).astype(np.uint8),9,60,9); g=np.round(g/255.*9)/9*.94+.05
    e=cv2.Canny(cv2.cvtColor((c*255).astype(np.uint8),cv2.COLOR_RGB2GRAY),50,120); e=cv2.GaussianBlur(cv2.dilate(e,np.ones((2,2),np.uint8)),(3,3),0)[...,None]/255.; g=g*(1-e*.75)+np.array(ink)*e*.75
    M=cv2.getPerspectiveTransform(np.array([[0,0],[585,0],[585,339],[0,339]],f32),np.array([[91,101],[670,90],[677,423],[97,435]],f32)); return cv2.warpPerspective(g.astype(f32),M,(EW,EH)),cv2.warpPerspective(np.ones((339,585),f32),M,(EW,EH))
LK,LM=isi(); NB=fbm(EH,EW,60,60,4,9)
CR=[cv2.resize(baca(f'coret{i}.png'),(190,190),interpolation=cv2.INTER_AREA) for i in(0,1)]
def tempel(L,x,y,s): return cv2.warpAffine(L,np.array([[s,0,x],[0,s,y]],f32),(W,H),flags=cv2.INTER_LINEAR)
VG=1-.30*ss(.55,1.15,np.hypot((XX-W/2)/(W/2),(YY-H/2)/(H/2)*.9))[...,None]; BN=fbm(H,W,240,240,6,31); RT=np.random.default_rng(4); DB=RT.random((46,5))
def debu(I,t,kuat=1):
    for a,b,c,d,e in DB:
        x=int((a*W+t*(14+30*c)+18*math.sin(t*.8+d*9))%W); y=int(H*(.42+.55*b)-t*(5+9*e)+14*math.sin(t*1.1+c*9)); r=int(3+6*c); al=kuat*(.35+.35*math.sin(t*2.3+d*20)); 
        if 20<x<W-20 and 20<y<H-20 and al>0: g=np.exp(-(np.hypot(*np.mgrid[-14:15,-14:15])/r)**2)[...,None]; I[y-14:y+15,x-14:x+15]+=g*al*np.array([1.,.78,.42],f32)
def akhir(I,kusam=0):
    s=cv2.resize(I,(W//4,H//4),interpolation=cv2.INTER_AREA); b=cv2.resize(cv2.GaussianBlur(np.clip(s-.80,0,1.2),(0,0),16)+.6*cv2.GaussianBlur(np.clip(s-.80,0,1.2),(0,0),5),(W,H)); I=(I+b*.62)*VG
    if kusam: l=I.mean(2,keepdims=True); I=I*(1-.45*kusam)+l*np.array([1.04,.93,.88],f32)*.45*kusam; I=I*(1-.12*kusam)
    return np.clip(I,0,1)**.96
def adegan1(t,m):
    z=1.025+.075*(t/6.8); F=(760,600); I=latar(t,z,F,(-10+t*3,0),m,burung(t,2,820,250,34)); I=ov(I,rumput(RD,t,1+(z-1)*2.6,(900,900),(0,40-t*6),6)*np.array([1,1,1,1],f32)); debu(I,t,.8); return akhir(I,m)
def adegan2(t):
    a=ss(0,6,t); I=latar(t+6,1.30+.05*a,(1050,560),(70-110*a,-215+22*a),0); debu(I,t,.6); I=akhir(I); return np.clip(I*np.array([1.05,.99,.93],f32),0,1)
def adegan3(t):   # t dari 0
    a=t/10.8; a=a*.6+ss(0,1,a)*.4; z=1.06+.10*a; F=(1010,560); pan=(18-38*a,-14*a); g=t+12.7
    I=latar(t+9,1+(z-1)*.5,F,(pan[0]*.4,pan[1]),1,burung(t,5,120,210,26)); I=ov(I,rumput(BK,t,z,F,pan,5))
    tr=lambda x,y,k=1.:(z*(x-F[0])+F[0]+pan[0]*k,z*(y-F[1])+F[1]+pan[1])
    es=.74*z; ex,ey=tr(268,452); 
    if g>19.75:
        u=g-19.75; b=ss(0,.45,u)+.16*math.sin(min(u,1.2)*9)*math.exp(-u*3.6); cxx,cyy=ex+es*560,ey+es*(70-172*b)+3*math.sin(t*3); I=ov(I,tempel(CR[1],cxx,cyy,es*.98))
    E=KD.copy(); rv=np.clip((g-16.6)/2.3,0,1.2); wd=(XX[:EH,:EW]-90)/590; mk=(ss(0,.05,rv*1.08-wd-(NB-.5)*.16)*LM)[...,None]; E[...,:3]=E[...,:3]*(1-mk)+LK*mk; E[...,:3]*=np.array([.98,.84,.80],f32)
    I=ov(I,tempel(E,ex,ey,es)); kd=any(abs(g-b)<.07 for b in(14.3,16.35,19.35,21.75,22.0))
    x,y=tr(1350,990,1.1); sh=np.exp(-(((XX-x)/(250*z))**2+((YY-y)/(34*z))**2))[...,None]*.55; I=I*(1-sh); I=ov(I,semeru(t,z,x,y,kd)); I=ov(I,rumput(RK,t+.4,z*1.02,F,(pan[0]*1.15,pan[1]+34),6)); I=ov(I,rumput(RD,t,1+(z-1)*2.4,(900,900),(pan[0]*2,46-10*a),8)); debu(I,t,1.); return akhir(I)
def bingkai(n):
    t=n/FPS
    if t<6.75:
        b=(t-4.35)/1.75
        if b<=0: I=adegan1(t,0)
        elif b>=1: I=adegan1(t,1)
        else:
            A,B=adegan1(t,0),adegan1(t,1); d=np.minimum.reduce([XX/W,1-XX/W,YY/H*1.0,1-YY/H])*2; mk=(BN*.55+(1-d)*.45+.0); th=1.02-b*1.0; lo,hi=mk.min(),mk.max(); th=hi+.02-(hi-lo+.12)*b
            o=ss(0,.012,mk-th)[...,None]; ed=np.exp(-((mk-th)/.012)**2)[...,None]; ar=np.exp(-np.clip(th-mk,0,1)/.035)[...,None]*(1-o); I=A*(1-.75*ar)*(1-o)+B*o; I=np.clip(I+ed*np.array([1.25,.55,.12],f32),0,1)
        if t>6.5: k=(t-6.5)/.25; I=I*(1-k)+k*np.array([1,.90,.76],f32)
    elif t<12.72:
        I=adegan2(t-6.75)
        if t<7.15: k=1-(t-6.75)/.4; I=I*(1-k)+k*np.array([1,.90,.76],f32)
        if t>12.3: k=ss(12.3,12.72,t); I=I*(1-k)+k*adegan3(max(0,t-12.7+.0) if t>12.7 else 0.)
    else: I=adegan3(t-12.7)
    if t<.5: I=I*ss(0,.5,t)
    if t>DUR-.7: I=I*(1-ss(DUR-.7,DUR-.05,t))
    return u8(I)
if __name__=='__main__':
    if sys.argv[1]=='foto':
        for n in sys.argv[2:]: cv2.imwrite(f'f_{n}.jpg',bingkai(int(float(n)*FPS))[...,::-1],[1,90])
    else:
        a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-g','60','tmp_'+o],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(bingkai(n).tobytes())
        p.stdin.close(); assert p.wait()==0; import os; os.rename('tmp_'+o,o); print(o,'jadi')
```

## kode/adegan/bunyi.py

```python
# Musik lembut, angin, air, jangkrik, dan efek. Hasil: latar.wav, n2.wav
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
sr=44100; D=23.4; n=int(D*sr); t=np.arange(n)/sr; r=np.random.default_rng(2); L=np.zeros((n,2))
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x); ss=lambda a,b:np.clip((t-a)/(b-a),0,1)
def taruh(x,at,g=1,pan=0):
    i=int(at*sr); m=min(len(x),n-i); L[i:i+m,0]+=x[:m]*g*(1-pan*.5); L[i:i+m,1]+=x[:m]*g*(1+pan*.5)
# angin & air
for c in(0,1):
    w=r.normal(size=n); L[:,c]+=bp(w,180,700)*(.035+.02*np.sin(t*.7+c))+bp(w,900,2600)*.010*(1+np.sin(t*.45+1+c)); L[:,c]+=bp(r.normal(size=n),350,1100)*.012*(1+np.sin(t*2.1+c*2))
# jangkrik halus
for f,p,s in((4300,-.7,0),(4750,.7,.37)):
    e=(np.sin(2*np.pi*(t+s)*1.35)>.25)*(.5+.5*np.sin(2*np.pi*t*31)); e=np.convolve(e,np.ones(300)/300,'same'); x=np.sin(2*np.pi*f*t)*e*.0045; L[:,0]+=x*(1-p*.5); L[:,1]+=x*(1+p*.5)
hz=lambda m:440*2**((m-69)/12)
# bantalan nada: Am9 - F - C - G - Am - F
ak=[(0,[57,64,67,71]),(4.2,[53,60,64,69]),(6.9,[60,64,67,74]),(9.9,[55,62,66,71]),(12.7,[57,60,64,71]),(16.6,[53,60,65,69]),(19.6,[57,64,67,72])]
for i,(a,ch) in enumerate(ak):
    b=ak[i+1][0] if i+1<len(ak) else D; m=int((b-a+1.6)*sr); u=np.arange(m)/sr; e=np.clip(u/1.3,0,1)*np.clip((b-a+1.6-u)/1.6,0,1)
    for k,nt in enumerate(ch):
        for d in(-.07,.07): x=sum(np.sin(2*np.pi*hz(nt+d)*h*u+k)/h**2.1 for h in(1,2,3,4))*e*.016; taruh(x,a,1,d*8)
def mar(m,d=1.6): u=np.arange(int(d*sr))/sr; f=hz(m); return (np.sin(2*np.pi*f*u)*np.exp(-u*3.6)+.35*np.sin(2*np.pi*f*3.93*u)*np.exp(-u*13)+.12*np.sin(2*np.pi*f*9.2*u)*np.exp(-u*32))*np.clip(u/.003,0,1)
for a,m,g in[(.35,76,.8),(.85,79,.7),(1.35,83,.6),(2.6,81,.55),(3.4,76,.6),(7.0,79,.8),(7.45,84,.7),(7.9,86,.6),(8.7,83,.6),(9.95,81,.7),(10.4,78,.6),(10.9,74,.55),(12.75,76,.7),(13.5,72,.55),(14.9,71,.55),(16.65,72,.7),(17.1,76,.6),(17.55,77,.6),(18.0,81,.7),(18.9,79,.55),(20.1,84,.5),(21.6,76,.7),(22.1,72,.6),(22.6,69,.6)]:
    for q,(dt,gg) in enumerate(((0,1),(.36,.28),(.72,.11))): taruh(mar(m),a+dt,g*.060*gg,(-.6,.6,-.3)[q])
# terbakar
e=ss(4.3,4.9)*(1-ss(5.7,6.5)); x=bp(r.normal(size=n),120,900)*e*.10; cr=np.zeros(n); k=r.integers(int(4.4*sr),int(6.1*sr),260); cr[k]=r.uniform(-1,1,260); x+=bp(cr,1200,6000)*2.2; L+=x[:,None]
bm=np.arange(int(1.4*sr))/sr; taruh(np.sin(2*np.pi*(62*bm-9*bm**2))*np.exp(-bm*3),4.35,.16)
# goresan pensil
g=sum(np.exp(-((t-c)/.085)**2) for c in np.arange(16.7,18.9,.21)); L+=(bp(r.normal(size=n),1800,5200)*g*.030)[:,None]
u=np.arange(int(.16*sr))/sr; taruh(np.sin(2*np.pi*(320*u+1900*u**2))*np.exp(-u*17),19.78,.10,-.3)
v,s2=sf.read('narasi.wav'); v=np.r_[v,np.zeros(max(0,n-len(v)))][:n]; en=np.convolve(np.abs(v),np.ones(8820)/8820,'same'); dk=1-.42*np.clip(en/.03,0,1)
L*=(dk*np.clip(t/.5,0,1)*np.clip((D-t)/.9,0,1))[:,None]; sf.write('latar.wav',L,sr); sf.write('n2.wav',v,sr); print(np.abs(L).max())
```

## kode/suara/narator.py

```python
"""Suara Coret, narator (suara A, sudah disetujui Aden). Gratis, jalan di CPU.
Siapkan: pip install sherpa-onnx soundfile numpy pyworld ; ffmpeg harus ada
curl -LO https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2 && tar xjf sherpa-onnx-supertonic-3*.tar.bz2
Pakai:  python3 narator.py contoh-naskah.json
Naskah: {"nama":"adegan1","awal":1.3,"baris":[["Kalimat.","tenang",0.55],["Kalimat!","tarung",0.25],["Jurus X!","jurus",0.5]]}
Angka terakhir = jeda sesudah kalimat (detik). Hasil: <nama>.wav, <nama>.mp3, <nama>-waktu.json"""
import sherpa_onnx as so, numpy as np, soundfile as sf, pyworld as pw, glob, sys, json, subprocess
SID=9; SR=44100
#        tempo, naik (seminada), lebar ayunan nada, keras
MODE={'tenang':(.89,0,1,1.),'sedih':(.84,0,1,.92),'tarung':(1.08,1.6,1.4,1.1),'jurus':(1.0,2.2,1.45,1.28)}
def mesin():
    D=glob.glob('sherpa-onnx-supertonic-3*/')[0]
    m=so.OfflineTtsSupertonicModelConfig(duration_predictor=D+'duration_predictor.int8.onnx',text_encoder=D+'text_encoder.int8.onnx',vector_estimator=D+'vector_estimator.int8.onnx',vocoder=D+'vocoder.int8.onnx',tts_json=D+'tts.json',unicode_indexer=D+'unicode_indexer.bin',voice_style=D+'voice.bin')
    return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=m,num_threads=2)))
def ucap(t,k,tempo):
    g=so.GenerationConfig(); g.sid=SID; g.speed=tempo; g.num_steps=24; g.extra={'lang':'id'}; a=t.generate(k,g); x=np.array(a.samples,np.float32)
    e=np.sqrt(np.convolve(x*x,np.ones(441)/441,'same')); i=np.where(e>.012)[0]; return x[max(0,i[0]-int(.03*SR)):i[-1]+int(.06*SR)]
def nada(x):
    y=x.astype(np.float64); f,t=pw.harvest(y,SR,f0_floor=60,f0_ceil=420); return y,pw.stonemask(y,f,t,SR),t
def ayun(x): f=nada(x)[1]; f=f[f>0]; return float(np.std(np.log2(f))) if len(f) else 0
def hidupkan(x,naik,lebar):
    y,f,t=nada(x); sp=pw.cheaptrick(y,f,t,SR); ap=pw.d4c(y,f,t,SR); v=f>0; m=np.exp(np.log(f[v]).mean()); g=f.copy(); g[v]=m*np.clip(f[v]/m,.6,1.8)**lebar*2**(naik/12); return pw.synthesize(g,sp,ap,SR).astype(np.float32)
def rekam(N,ambil=4):
    t=mesin(); out=[np.zeros(int(N.get('awal',.3)*SR),np.float32)]; n0=len(out[0]); W=[]; seru=any(m in('tarung','jurus') for _,m,_ in N['baris'])
    for k,m,j in N['baris']:
        tp,nk,lb,vol=MODE[m]; x=max((ucap(t,k,tp) for _ in range(ambil)),key=ayun).copy()   # ambil rekaman yang nadanya paling hidup
        if nk: x=hidupkan(x,nk,lb)
        n=int(.015*SR); x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n); x=x/np.sqrt((x[abs(x)>.02]**2).mean())*.09*vol
        z=np.zeros(max(0,int((j-.09)*SR)),np.float32); W.append([k,round(n0/SR,2),round((n0+len(x))/SR,2)]); out+=[x,z]; n0+=len(x)+len(z)
    f=N['nama']; sf.write(f+'.wav',np.concatenate(out),SR); json.dump(W,open(f+'-waktu.json','w'),ensure_ascii=False,indent=1)
    af='highpass=f=75,equalizer=f=220:t=q:w=1:g=1,equalizer=f=3000:t=q:w=1:g=2.5,aecho=0.9:0.25:28:0.07,acompressor=threshold=-22dB:ratio=3:attack=6:release=140,loudnorm=I=-15:TP=-1.5:LRA=9' if seru else 'highpass=f=70,equalizer=f=220:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1:g=1.5,aecho=0.9:0.3:32:0.09,acompressor=threshold=-20dB:ratio=2.5:attack=10:release=180,loudnorm=I=-16:TP=-1.5:LRA=11'
    subprocess.run(['ffmpeg','-v','error','-y','-i',f+'.wav','-af',af,'-ar','44100','-b:a','192k',f+'.mp3'],check=True)
    for w in W: print(w)
if __name__=='__main__': rekam(json.load(open(sys.argv[1])))
```

## kode/suara/contoh-naskah.json

```json
{"nama":"contoh","awal":0.3,"baris":[
["Sayangnya, desa ini sudah nggak ada.","sedih",0.65],
["Dulu airnya jernih sekali.","tenang",0.4],
["Tanah terbelah, dan dia jatuh ke perut gunung!","tarung",0.6],
["Jurus Gambar Ulang! Hutan Jati!","jurus",0.5]]}
```

## kode/musik/musik.py

```python
import numpy as np, wave
sr=48000; N=sr*10; o=np.zeros(N+sr); rng=np.random.default_rng(5); F=lambda f:int(f/30*sr)
def add(t,s,g=1.): 
    i=int(t); o[i:i+len(s)]+=g*s[:len(o)-i]
def env(n,a,d): t=np.arange(n)/sr; return np.minimum(t/a,1)*np.exp(-t/d)
def marimba(f,d=.28): n=int(sr*.7); t=np.arange(n)/sr; return env(n,.002,d)*(np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*3.93*f*t)*np.exp(-t/.05)+.12*np.sin(2*np.pi*9.2*f*t)*np.exp(-t/.02))
def bp(x,lo,hi): X=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/sr); X*=np.exp(-((np.log(np.maximum(q,1))-np.log((lo*hi)**.5))/(np.log(hi/lo)/2))**2); return np.fft.irfft(X,len(x))
def kendang(f0,g=.12): n=int(sr*.3); t=np.arange(n)/sr; return env(n,.001,g)*np.sin(2*np.pi*(f0*t+f0*.25*(1-np.exp(-t/.03))*.1))
def noise(d): return rng.normal(0,1,int(sr*d))
# musik riang, pelog-ish, berhenti di frame 126
sk=[392,440,493.9,587.3,659.3,784,880]; pola=[0,2,4,2,5,4,2,1,0,2,4,5,6,4,3,1]
st=60/126/2
k=0; t=0.0
while t<126/30-.1:
    add(t*sr,marimba(sk[pola[k%16]]),.16); 
    if k%4==0: add(t*sr,marimba(sk[[0,3,1,2][(k//8)%4]]/4,.5),.26)
    if k%8 in (0,3,6): add(t*sr,kendang(105),.34)
    if k%8 in (2,5,7): add(t*sr,kendang(210,.06),.2)
    k+=1; t+=st
o[F(126):]=0
# goresan pensil
n=F(108)-F(18); g=bp(noise(n/sr),1500,6000); g/=np.abs(g).max(); tt=np.arange(n)/sr
o[F(18):F(108)]+=.13*g*(.35+.65*np.abs(np.sin(2*np.pi*3.1*tt+1.3*np.sin(5*tt))))*np.minimum(1,np.minimum(tt/.05,(n/sr-tt)/.05))
# Coret mendarat
def boing(f0,f1,d): m=int(sr*d); t=np.arange(m)/sr; f=f0+(f1-f0)*t/d+24*np.sin(2*np.pi*13*t)*np.exp(-t/.15); return env(m,.004,d*.4)*np.sin(2*np.pi*np.cumsum(f)/sr)
add(F(13),boing(230,420,.35),.34); add(F(20),boing(300,470,.2),.16)
# hening: bunyi pensil bergetar pelan
n=F(144)-F(128); t=np.arange(n)/sr; o[F(128):F(144)]+=.05*(t/t[-1])**1.5*np.sin(2*np.pi*62*t)*(1+.9*np.sin(2*np.pi*19*t))
# tujuh tangan
nada=[220,246.9,261.6,293.7,329.6,349.2,415.3]
for i,f in enumerate([144,156,167,177,186,194,201]):
    w=bp(noise(.13),500,3500); w=w/np.abs(w).max()*np.linspace(0,1,len(w))**2; add(F(f)-0,w,.28)
    b=1.5 if i==6 else 1
    m=int(sr*.45); t=np.arange(m)/sr; add(F(f+4),env(m,.001,.11*b)*np.sin(2*np.pi*(58*t+3.2*(1-np.exp(-t/.02)))),.62*b); q=bp(noise(.09),900,5000); add(F(f+4),q/np.abs(q).max()*np.exp(-np.arange(len(q))/sr/.018),.4)
    m=int(sr*.5); t=np.arange(m)/sr; s=sum(np.sign(np.sin(2*np.pi*nada[i]*h*t))*.3/h for h in (1,1.5)); add(F(f+4),bp(env(m,.004,.12*b)*s,180,2600),.3*b)
m=int(sr*.8); t=np.arange(m)/sr; add(F(205),env(m,.003,.24)*sum(np.sin(2*np.pi*f*t) for f in (207.7,293.7,415.3,440)),.075)
# Coret jadi tanda tanya
m=int(sr*.42); t=np.arange(m)/sr; add(F(207),np.sin(np.pi*t/.42)**.6*np.sin(2*np.pi*np.cumsum(420+900*(t/.42)**1.6)/sr),.13); add(F(219),marimba(1174.7,.12),.2)
# kibasan kamera
w=bp(noise(.42),300,2400); w=w/np.abs(w).max()*np.sin(np.pi*np.linspace(0,1,len(w)))**2; add(F(225),w,.55)
for f in (241,248): add(F(f),marimba(1568,.03),.2)
w=bp(noise(.4),250,1400); w=w/np.abs(w).max()*np.sin(np.pi*np.linspace(0,1,len(w)))**2; add(F(251),w,.26)
for f,x in ((255,392),(260,493.9),(266,698.5)): add(F(f),marimba(x,.35),.34); add(F(f),kendang(120),.36)
add(F(266),marimba(698.5/2,.5),.24)
o=o[:N]; f=int(.12*sr); o[-f:]*=np.linspace(1,0,f); o=np.tanh(o*1.25); o*=.86/np.abs(o).max()
w=wave.open('musik.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.repeat(o[:,None],2,1)*32767).astype('<i2').tobytes()); w.close()
```
