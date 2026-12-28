"""Tanah longsor bergerak. Pakai: KODE=... UKURAN=LxT python3 longsor4.py <lereng|bawah> <skala> <sampel> <frame awal> <frame akhir>. Hasil: <nama>/NNN.exr (warna dan jarak)"""
import sys; SEMUA=sys.argv[:]; sys.argv=sys.argv[:4]; import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tempat4.py')).read().split("if __name__=='__main__':")[0])
F0,F1=int(SEMUA[4]),int(SEMUA[5]); g=np.random.default_rng(12); V0=9.6; Y0=47.   # laju dan letak awal muka longsor
dekat=nama=='lereng'
def dasar(x,y): y=np.asarray(y,float); x=np.asarray(x,float); return .30*np.clip(y-7,0,99)+.40*(fbm(x*.16,y*.16,4)-.45)*2+.12*np.abs(fbm(x*.9,y*.9,3)-.45)*2+.012*np.clip(np.abs(x)-6,0,40)**1.5
def muka_(x,t): return Y0-V0*t+3.2*(fbm(x*.13+2,x*0+t*.25,3)-.45)*2+1.1*(fbm(x*.6+7,x*0+t*.9,3)-.45)*2+.02*np.abs(x)**1.4
def tebal(x,y,t):
    s=y-(muka_(x,t) if dekat else -30.); s=s+1.3*np.abs(fbm(x*.75+3,(y+V0*.5*t)*.35+t*.6,3)-.45)*2*np.clip(s/2+1,0,1); q=np.clip(s,0,99); h=3.1*(1-np.exp(-(q/2.7)**1.25))*(1+.45*np.exp(-((s-5.)/3.2)**2)); a=y+V0*.82*t; k=np.clip(s/2.2,0,1)
    return h+k*(1.7*(fbm(x*.32+3,a*.30,3)-.45)*2+1.15*(np.abs(fbm(x*.80,a*.70+t*.5,4)-.45)*2)+.40*(fbm(x*2.4,a*2.1,3)-.45)*2),k
wet=mat('tn',.42,spek=.045); TB=Tumpuk(mat('bt'),True); nx,ny=(430,400) if dekat else (300,300); xs=np.linspace(-46,46,nx) if dekat else np.linspace(-26,26,nx); ys=2.+(78 if dekat else 44)*np.linspace(0,1,ny)**1.45; X,Y=np.meshgrid(xs,ys); X=X*(np.clip(.22+Y/62,0,1.25) if dekat else 1.); L=lahan(-1,1,0,1,nx,ny,lambda x,y:x*0,lambda X,Y,Z:np.ones(X.shape+(3,)),wet,1.); DS=dasar(X,Y); me=L.data; WR=me.color_attributes['c']
def segarkan(t):
    h,k=tebal(X,Y,t); Z=DS+h; a=Y+V0*.82*t; n=fbm(X*.9,Y*.9,4); m=fbm(X*.8,a*.7,5); r=np.abs(fbm(X*.35+5,a*.9,4)-.45)*2; C=A([.150,.092,.058])*(.45+1.*n)[...,None]*(1-k[...,None])+A([.200,.118,.070])*(.25+1.25*m+.7*r)[...,None]*k[...,None]
    me.vertices.foreach_set('co',np.stack([X,Y,Z],-1).astype(np.float32).ravel()); WR.data.foreach_set('color',np.dstack([C,np.ones(C.shape[:2])]).astype(np.float32).ravel()); me.update()
def benda(f,*a):   # benda dengan pusat di (0,0,0)
    T=Tumpuk(BT,True); f(T,*a); return T.jadi('b')
BT=mat('bt'); P_=[]
if dekat:
    for _ in range(4000):
        y=12+g.random()**.9*50; x=g.uniform(-1,1)*(y*.60+2)
        if (abs(x+.10*y)<1.7 and y<30) or (x>2.6 and x<12 and y<21): continue
        if any((x-a)**2+(y-b)**2<(1.7+.02*y)**2 for a,b in P_): continue
        P_.append((x,y))
        if len(P_)>78: break
PH=[(benda(lambda T:jati(T,T,0,0,0,g.uniform(9,13),g.uniform(.17,.26),ARG*1.2,A([0,0,0]),4,0,i,.5,.10)),x,y,g.uniform(-.7,.7),g.uniform(.8,1.25)) for i,(x,y) in enumerate(P_)]
KY=[(benda(lambda T:tabung(T,[[-l/2,0,0],[-l/2+.01,0,0],[0,0,.05],[l/2-.01,0,0],[l/2,0,0]],[.01,r,r*.9,r*.65,.01],A([.10,.066,.046])*g.uniform(.7,1.5),12,.13,i)),g.uniform(-1,1),g.uniform(0,1),g.uniform(0,6.28),g.uniform(1.,2.6)) for i,(l,r) in enumerate(zip(g.uniform(2.2,6.,44),g.uniform(.11,.24,44)))]
BA=[(benda(lambda T:batu(T,s,i)),g.uniform(-1,1),g.uniform(0,1),g.uniform(0,6.28),g.uniform(2,5)) for i,s in enumerate(.2+.75*g.random(80)**2.2)]
def rumahdekat(TK,TA,TL,x,y,z,s,r,se):
    rumahkecil(TK,TA,TL,x,y,z,s,r,se,1); c,q=math.cos(r),math.sin(r); W,D,H=4.6*s,3.4*s,2.1*s; P=lambda u,v:(x+u*c-v*q,y+u*q+v*c); n=20
    for i in range(n):
        u=-W/2+(i+.5)*W/n
        if min(abs(u-W*.25),abs(u+W*.25))<.40*s: [kotak(TK,*P(u,-D/2-.03),z+a_*s,W/n*.95,.07,b_*s,KAYU*g.uniform(.75,1.35),r) for a_,b_ in((.7,.52),(2.08,.72))]
        else: kotak(TK,*P(u,-D/2-.03),z+.7*s,W/n*.95,.07,H,KAYU*g.uniform(.75,1.35),r)
    for g_ in(-1,1):
        [kotak(TK,*P(g_*W*.25+a_,-D/2-.09),z+1.22*s,.06,.06,.86*s,GELAP,r) for a_ in(-.4*s,0,.4*s)]; [kotak(TK,*P(g_*W*.25,-D/2-.09),z+a_*s,.9*s,.06,.07,GELAP,r) for a_ in(1.2,1.64,2.06)]
    for i in range(12): v=-D/2+(i+.5)*D/12; kotak(TK,*P(-W/2-.03,v),z+.7*s,.07,D/12*.94,H,KAYU*g.uniform(.7,1.2),r)
if dekat:   # satu rumah dengan jendela menyala di tepi desa
    TK,TA,TL=Tumpuk(mat('kayu')),Tumpuk(mat('atap')),Tumpuk(mat('lampu',emit=3.)); rumahdekat(TK,TA,TL,7.0,17.0,float(dasar(7.0,17.0))+.25,1.10,-.34,3); RM=[t.jadi() for t in(TK,TA,TL)]; lb=TL.m.node_tree.nodes; EM=[n for n in lb if n.type=='EMISSION'][0]; titik((5.7,13.8,4.6),170,(1.,.55,.22),.4); LP=sc.objects[-1].data
from mathutils import Euler
def gerak(t):
    for o,x,y,an,k in PH:
        th=(Y0-y)/V0; 
        for _ in range(3): th=(Y0+(muka_(A([x]),th)[0]-(Y0-V0*th))-y)/V0
        u=t-th-.05; z=float(dasar(x,y))
        if u<=0: gy=.018*math.exp(-abs(u)*1.2)*math.sin(t*23+x); o.location=(x,y,z-.2); o.rotation_euler=Euler((gy,gy,0)); continue
        yy=y-V0*.72*max(0,u-.12); q=min(1.62,(1.9*k*u)**1.75); h=float(tebal(A([x]),A([yy]),t)[0][0]); o.location=(x+math.sin(an)*u*1.2,yy,float(dasar(x,yy))+max(0,h-.5)*min(1,u*1.6)-.2); o.rotation_euler=Euler((q*math.cos(an),q*math.sin(an)*.9,an*u*.5))
    for L_,sp,naik in((KY,9.,.12),(BA,7.,.05)):
        for o,a,b,ph,w in L_:
            if dekat: x=a*(11+b*16); s=.2+((b*7919)%1)*sp; y=float(muka_(A([x]),t)[0])+s
            else: x=a*15; y=((b*46-V0*.72*t)%46)+1.5
            h=float(tebal(A([x]),A([y]),t)[0][0]); o.location=(x,y,float(dasar(x,y))+h+naik+.35*abs(math.sin(t*w+ph))); o.rotation_euler=Euler((-t*w*1.4+ph,.5*math.sin(t*w*.6+ph),ph+.4*math.sin(t*w*.5)))
    if dekat:
        th=(Y0-15.4)/V0; u=max(0,t-th); [setattr(o,'location',(-.4*u,-2.2*u,.5*u)) or setattr(o,'rotation_euler',Euler((.10*u,-.12*u,0))) for o in RM]; m=1. if u<.10 or .16<u<.2 else .0; EM.inputs[1].default_value=3.*m+.02; LP.energy=160*m
MALAM4(1.); (kamera((0,0,1.75),5.5,_sud(2120),.0) if dekat else kamera((0,1.,8.4),-24,_sud(2120),.0))
r=sc.render; r.engine='CYCLES'; UK=[int(v) for v in os.environ.get('UKURAN','1280x720').split('x')]; r.resolution_x=int(UK[0]*S); r.resolution_y=int(UK[1]*S); r.film_transparent=True; sc.view_layers[0].use_pass_z=True; im=r.image_settings; im.media_type='MULTI_LAYER_IMAGE'; im.file_format='OPEN_EXR_MULTILAYER'; im.color_depth='16'; im.exr_codec='ZIP'
c_=sc.cycles; c_.samples=spp; c_.use_denoising=True; c_.denoising_prefilter='FAST'; c_.denoising_quality='BALANCED'; c_.use_light_tree=False; c_.max_bounces=3; c_.use_adaptive_sampling=True; c_.adaptive_threshold=.06; c_.sample_clamp_indirect=6; c_.sample_clamp_direct=8; sc.view_settings.view_transform='Standard'; r.use_persistent_data=True; r.threads_mode='FIXED'; r.threads=int(os.environ.get('INTI','4')); os.makedirs(nama,exist_ok=True); a=time.time()
for f in range(F0,F1,int(os.environ.get('LANGKAH','1'))):
  if not os.path.exists(f'{nama}/{f:03d}.exr'): segarkan(f/30.); gerak(f/30.); r.filepath=os.path.abspath(f'{nama}/{f:03d}.exr'); bpy.ops.render.render(write_still=True)
print('OK',nama,F0,F1,round(time.time()-a,1),flush=True)
