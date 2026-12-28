"""Gabungkan tempat 3D dengan langit, kabut, api, dan tokoh 2D. Pakai: python3 susun.py <nama> ... (tanpa nama = semua). Hasil: jadi/<nama>.png"""
import os,OpenEXR   # pip install OpenEXR
import cv2,numpy as np,math,sys
f32=np.float32; A=lambda *c:np.array(c,f32); SINI=os.path.dirname(os.path.abspath(__file__)); TK=os.path.join(SINI,'../../tokoh/'); PS=os.path.join(SINI,'../tokoh/pose/'); os.makedirs('jadi',exist_ok=True)
ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
def fbm(h,w,sx,sy,o=5,seed=1):
    r=np.random.default_rng(seed); out=np.zeros((h,w),f32); a=.5
    for i in range(o): out+=a*cv2.resize(r.random((max(3,int(h/sy)+3),max(3,int(w/sx)+3))).astype(f32),(w,h),interpolation=cv2.INTER_CUBIC); a*=.55; sx/=2.1; sy/=2.1
    return (out-out.min())/(out.max()-out.min())
hx=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)],f32)/255
class Bingkai:
    def __init__(s,n):
        n=os.path.join(os.environ.get('SUMBER','.'),n); a=cv2.imread(n+'.png',-1).astype(f32)/255; s.H,s.W=a.shape[:2]; s.a=a[...,3:]; s.rgb=a[...,2::-1]*s.a; z=list(OpenEXR.File(n+'_z.exr').channels().values())[0].pixels; s.z=(z[...,0]/np.maximum(z[...,3],.02)).astype(f32); s.z=np.where(s.a[...,0]>.02,s.z,1e5).astype(f32); s.Y,s.X=np.mgrid[0:s.H,0:s.W].astype(f32); s.Y/=s.H; s.X/=s.W; s.u=s.W/1920
    def langit(s,warna,hor,mth=None,sinar=(.42,.24,.06),awan=None,gel=(.30,.24,.46),trg=(1.06,.60,.50),op=.85,seed=3,bintang=0):
        t=np.linspace(0,1,len(warna)); y=np.clip(s.Y/hor,0,1); b=np.stack([np.interp(y,t,[hx(c)[k] for c in warna]) for k in range(3)],-1).astype(f32); d=np.hypot((s.X-mth[0])*1.6,(s.Y-mth[1])*1.4) if mth else np.full(s.X.shape,9.,f32)
        if bintang:
            r=np.random.default_rng(2); 
            for _ in range(260): x,y_=int(r.random()*s.W),int(r.random()**1.4*hor*s.H*.9); b[y_:y_+1+int(r.random()>.8),x:x+1]+=r.uniform(.15,.7)*bintang
        b+=np.exp(-d/.38)[...,None]*A(*sinar)+np.exp(-d/.10)[...,None]*A(*sinar)*1.2
        for sd,sx,sy,th in((seed,.27,.09,.50),(seed+5,.16,.04,.55)):
            if not op: break
            n=fbm(s.H+16,s.W,sx*s.W,sy*s.H,6,sd); n1,lo=n[12:12+s.H],n[4:4+s.H]; tb=ss(th,th+.2,n1); tp=np.clip((n1-lo)*8+.42,0,1)[...,None]; ly=np.clip(s.Y/hor,0,1)[...,None]; nr=np.exp(-d/.5)[...,None]; tr=(1-nr)*A(*trg)+nr*np.minimum(A(*trg)*1.35,1.3)
            q=(tb*op*np.clip((hor-s.Y)/(hor*.12),0,1))[...,None]; b=b*(1-q)+((A(*gel)*(1-ly*.4)+A(*trg)*ly*.35)*(1-tp)+tr*tp)*q
        s.L=b; return s
    def gunung(s,x,y,sk,warna,tebal=.7,balik=0):   # gunung Telaga Bening sebagai latar jauh
        g=cv2.imread(os.path.join(SINI,'../adegan/gunung.webp'),-1).astype(f32)/255; g=g[:,::-1] if balik else g; k=sk*s.W/g.shape[1]; g=cv2.warpAffine(np.dstack([g[...,2::-1]*g[...,3:],g[...,3:]]),np.array([[k,0,x*s.W],[0,k,y*s.H]],f32),(s.W,s.H),flags=cv2.INTER_AREA); a=g[...,3:]; k=np.clip(tebal+.25*(s.Y[...,None]-y),0,.97); s.L=s.L*(1-a)+(g[...,:3]*(1-k)+A(*warna)*a*k); return s
    def kabut(s,dekat,jauh,warna,mx=.9,rendah=0,seed=8):   # kabut dari jarak, ditambah kabut rendah
        n=fbm(s.H,s.W,.35*s.W,.10*s.H,5,seed); k=ss(math.log(dekat),math.log(jauh),np.log(np.maximum(s.z,.1)))*mx
        if rendah: k=np.clip(k+rendah*ss(dekat*.8,dekat*2.5,s.z)*(n-.35)*1.6,0,mx)
        k=k[...,None]; w=A(*warna) if not callable(warna) else warna(s); s.rgb=s.rgb*(1-k)+w*k*s.a; return s
    def gabung(s): s.I=s.L*(1-s.a)+s.rgb; return s
    def kam(s,p,naik,sud,geser): s.k=(np.array(p,float),math.radians(naik),s.W/2/math.tan(math.radians(sud/2)),geser); return s
    def pr(s,x,y,z):
        p,n,f,g=s.k; d=np.array([x,y,z])-p; dl=d[1]*math.cos(n)+d[2]*math.sin(n); at=-d[1]*math.sin(n)+d[2]*math.cos(n); return s.W/2+f*d[0]/dl,s.H/2-f*at/dl+g*s.W,f/dl,float(np.linalg.norm(d))
    def tokoh(s,n,x,y,z,m,arah=1,rim=(1.,.55,.18),tint=(1,.90,.84),kuat=.85,balik=0,bayang=.5,depan=0,tutup=.35,putar=0,muka=0,siluet=None):
        """n: nama di tokoh/ (webp) atau pose/ (png); x,y,z: posisi kaki dalam meter; m: tinggi gambar dalam meter; arah: 1 cahaya dari kiri, -1 dari kanan"""
        f=PS+n+'.png' if os.path.exists(PS+n+'.png') else TK+n+'.webp'; a=cv2.imread(f,-1).astype(f32)/255; ys=np.where((a[...,3]>.1).any(1))[0]; xs=np.where((a[...,3]>.1).any(0))[0]; a=a[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]; a=a[:,::-1] if balik else a; a=np.dstack([a[...,2::-1]*a[...,3:],a[...,3:]])
        px,py,sk,jr=s.pr(x,y,z); t=m*sk; k=t/a.shape[0]; a=cv2.resize(a,(max(2,round(a.shape[1]*k)),max(2,round(t))),interpolation=cv2.INTER_AREA); h,w=a.shape[:2]; P=int(20*s.u)+4; a=cv2.copyMakeBorder(a,P,P,P,P,cv2.BORDER_CONSTANT); al=a[...,3]
        o=max(1.2,t*.011); sh=cv2.GaussianBlur(cv2.warpAffine(al,np.array([[1,0,o*arah],[0,1,o*.75]],f32),(al.shape[1],al.shape[0])),(0,0),max(.6,o*.40)); rm=np.clip(al*(1-sh),0,1)[...,None]; gy=np.linspace(1.04,.84,a.shape[0])[:,None,None]; gx=np.linspace(0,1,a.shape[1])[None,:,None]; gx=gx if arah>0 else 1-gx; tt=A(*tint)*(1-gx)+A(*tint)*A(.82,.80,.98)*gx
        c=np.clip(a[...,:3]*tt*gy+rm*A(*rim)*kuat,0,al[...,None]) if siluet is None else A(*siluet)*al[...,None]
        if putar: R=cv2.getRotationMatrix2D((a.shape[1]/2,a.shape[0]-P),putar,1); c=cv2.warpAffine(c,R,(a.shape[1],a.shape[0])); al=cv2.warpAffine(al,R,(a.shape[1],a.shape[0]))
        if bayang: e=np.exp(-(((s.X*s.W-px-arah*w*.10)/(w*.42))**2+((s.Y*s.H-py)/(max(3,w*.055)))**2))*bayang; e=e*(s.z<jr*1.6)*(s.z>jr*.55); s.I*=1-e[...,None]
        x0,y0=int(round(px-a.shape[1]/2)),int(round(py-a.shape[0]+P+t*.012)); X0,Y0,X1,Y1=max(x0,0),max(y0,0),min(x0+a.shape[1],s.W),min(y0+a.shape[0],s.H)
        if X1<=X0 or Y1<=Y0: print('di luar bingkai',n); return s
        q=np.s_[Y0:Y1,X0:X1]; v=np.s_[Y0-y0:Y1-y0,X0-x0:X1-x0]; tp=1. if depan else (s.z[q]>jr-tutup).astype(f32); tp=cv2.GaussianBlur(tp,(0,0),.7) if not depan else np.ones(al[v].shape,f32); tp=tp[...,None]; s.I[q]=s.I[q]*(1-al[v][...,None]*tp)+c[v]*tp; return s
    def api(s,L,seed=1):   # api 2D bertepi: (x,y,z,lebar m,tinggi m)
        for i,(x,y,z,lb,tg) in enumerate(sorted(L,key=lambda q:-q[1])):
            px,py,sk,jr=s.pr(x,y,z); w,h=int(lb*sk),int(tg*sk); 
            if w<4 or h<4: continue
            Y,X=np.mgrid[0:h,0:w].astype(f32); v=1-Y/h; n=fbm(h,w,w*.22,h*.45,4,seed+i); n2=fbm(h,w,w*.09,h*.22,3,seed+90+i); u=(X/w-.5)*2+(n-.5)*.75*v; bt=1-np.abs(u)-v**1.25*(.55+.9*n2); O=np.zeros((h,w,4),f32)
            for th,c in((.0,(.93,.27,.06)),(.16,(1.,.52,.10)),(.34,(1.,.83,.32)),(.55,(1.,.97,.78))): m=ss(th,th+.035,bt)*ss(0,.05,v); O=O*(1-m[...,None])+np.dstack([np.broadcast_to(A(*c),(h,w,3)),np.ones((h,w),f32)])*m[...,None]
            x0,y0=int(px-w/2),int(py-h); X0,Y0,X1,Y1=max(x0,0),max(y0,0),min(x0+w,s.W),min(y0+h,s.H)
            if X1<=X0 or Y1<=Y0: continue
            q=np.s_[Y0:Y1,X0:X1]; o=O[Y0-y0:Y1-y0,X0-x0:X1-x0]*cv2.GaussianBlur((s.z[q]>jr-.2).astype(f32),(0,0),.8*s.u+.4)[...,None]; s.I[q]=s.I[q]*(1-o[...,3:])+o[...,:3]*1.05
            g=np.exp(-(((s.X*s.W-px)/(w*1.1))**2+((s.Y*s.H-py+h*.35)/(h*.9))**2))[...,None]; s.I+=g*A(.42,.13,.02)*(.42 if jr<30 else .22)
        return s
    def lampu(s,x,y,z,l):   # silau lampu sorot dan berkasnya ke bawah
        px,py,_,_=s.pr(x,y,z); d=np.hypot(s.X-px/s.W,(s.Y-py/s.H)*s.H/s.W); s.I+=(np.exp(-d/l*2.2)*.75+np.exp(-(d/(l*.25))**2)*.6)[...,None]*A(1.,.95,.82); v=s.Y-py/s.H; s.I+=(np.exp(-((s.X-px/s.W-(.5-px/s.W)*v*.6)/(.012+.22*np.clip(v,0,1)))**2)*(v>0)*np.exp(-v*3.2)*.20)[...,None]*A(.92,.93,.90); return s
    def titik(s,n,warna,seed=4,r=(1.2,3.6),y0=.1,y1=.95):   # debu, bara, atau percikan mengambang
        g=np.random.default_rng(seed)
        for _ in range(n):
            x,y=g.random()*s.W,(y0+(y1-y0)*g.random())*s.H; q=g.uniform(*r)*s.u*1.5+.4; R=int(q*3)+1; X0,Y0=int(x)-R,int(y)-R
            if X0<0 or Y0<0 or X0+2*R+1>s.W or Y0+2*R+1>s.H: continue
            Y,X=np.mgrid[-R:R+1,-R:R+1]; s.I[Y0:Y0+2*R+1,X0:X0+2*R+1]+=np.exp(-(X*X+Y*Y)/(q*q))[...,None]*A(*warna)*g.uniform(.3,.9)
        return s
    def sinar(s,x0,x1,lb,warna,ku=.25,mir=.35,seed=2):   # berkas cahaya miring
        r=np.random.default_rng(seed); O=np.zeros((s.H,s.W),f32)
        for i in range(7): c=x0+(x1-x0)*(i+r.random()*.6)/7; w=lb*r.uniform(.5,1.4); O+=np.exp(-((s.X-c-mir*(s.Y))/w)**2)*r.uniform(.5,1.)
        s.I+=(O*np.clip(1.05-s.Y*.95,0,1))[...,None]*A(*warna)*ku; return s
    def akhir(s,n,vg=.30,gm=.96,cerah=1.,bloom=.62,warna=(1,1,1)):
        I=s.I*cerah*A(*warna); q=cv2.resize(I,(s.W//4,s.H//4),interpolation=cv2.INTER_AREA); t=np.clip(q-.80,0,1.2); b=cv2.resize(cv2.GaussianBlur(t,(0,0),16*s.u+.3)+.6*cv2.GaussianBlur(t,(0,0),5*s.u+.3),(s.W,s.H)); v=1-vg*ss(.55,1.15,np.hypot((s.X-.5)*2,(s.Y-.5)*1.8))[...,None]; I=np.clip((I+b*bloom)*v,0,1)**gm; cv2.imwrite(f'jadi/{n}.png',(I[...,::-1]*255+.5).astype(np.uint8)); print('jadi',n,flush=True)
SENJA=('#262C68','#5C4896','#BE6296','#F68668','#FFD682')
TP=dict(semerukecil=1.27,ibu=1.6,bapak=1.7,karso=1.66)
def halaman():
    b=Bingkai('halaman').langit(SENJA,.62,(.86,.45)).kabut(20,170,(.98,.60,.46),.62).gabung().kam((-.7,-4.6,1.9),1.5,54,.045)
    b.tokoh('ib_panggil',-2.5,8.55,.56,1.62,-1,tint=(1,.90,.82),bayang=.3); b.tokoh('bw_tidur',4.5,9.0,.62,.98,-1,bayang=0); b.tokoh('sk_gambar',2.2,5.6,.05,1.24,-1); b.tokoh('lt_coret',-.55,8.2,.56,1.12,-1,bayang=.3); b.titik(46,(1.,.72,.36)); b.akhir('halaman')
def hutan():
    b=Bingkai('hutan').langit(('#CFE3C0','#E6E7B8','#FFE9AE','#FFE2A0'),.70,(.44,.40),(.25,.20,.08),op=0).kabut(13,70,(.93,.90,.62),.86,.25).gabung().kam((0,0,1.6),4,54,.04)
    b.sinar(-.15,.85,.035,(1.,.90,.55),.30,.32); b.tokoh('kr_raba',-1.42,11.6,.12,1.75,1,(1.,.86,.45),(1.,.97,.86)); b.titik(60,(1.,.92,.55)); b.akhir('hutan',cerah=1.06)
def hutan_bakar():
    b=Bingkai('hutan_bakar').langit(('#160F1E','#3B1420','#8E2A16','#F0701E'),.70,(.5,.62),(.42,.14,.02),op=.8,gel=(.10,.06,.08),trg=(.50,.17,.08)).kabut(12,60,(.60,.19,.06),.74,.35).gabung().kam((0,0,1.6),4,54,.04)
    b.api([(-9,24,.6,5,6.5),(6,30,.8,6,9),(-2.5,40,1.2,8,10),(13,26,.6,5,7.5),(-15,30,.8,6,9),(-4.6,13,.2,1.8,2.6),(6.8,15,.2,2.2,3.4),(2.0,46,1.4,7,8),(20,42,1.4,9,11),(-24,44,1.4,9,11),(1.8,24,.6,2.2,2.6)])
    b.tokoh('sk_takut',.85,10.2,.16,1.45,-1,(1.,.46,.10),(.86,.62,.56),1.); b.titik(120,(1.,.45,.08),5,(1.,3.)); b.akhir('hutan_bakar',vg=.4)
def _hujan(b,n,ku=.16,seed=3):   # garis hujan miring, dua lapis
    r=np.random.default_rng(seed); O=np.zeros((b.H,b.W),np.uint8)
    for _ in range(n): x,y=r.random()*b.W*1.15,r.random()*b.H; l=r.uniform(.03,.11)*b.H; cv2.line(O,(int(x),int(y)),(int(x-l*.22),int(y+l)),int(r.uniform(70,255)),max(1,int(round(1.6*b.u))),cv2.LINE_AA)
    b.I+=(O.astype(f32)/255)[...,None]*A(.72,.82,1.)*ku*2.2; return b
MALAM=('#0B1020','#151D33','#26314A','#3A465E')
def hutan_hujan():   # tempat yang sama dengan hutan_bakar, apinya padam disiram hujan
    b=Bingkai('hutan_bakar'); b.rgb=(b.rgb.mean(2,keepdims=True)*.65+b.rgb*.35)*A(.72,.90,1.35)*1.15+b.a*A(.012,.018,.034); b.langit(MALAM,.70,None,op=.8,gel=(.05,.07,.12),trg=(.17,.21,.30)).kabut(9,52,(.20,.26,.37),.88,.35).gabung().kam((0,0,1.6),4,54,.04)
    b.tokoh('kr_angkat',-.62,9.8,.12,3.3,-1,(.70,.84,1.),(.66,.72,.92),.8,bayang=.3); _hujan(b,900); b.akhir('hutan_hujan',vg=.40,cerah=1.12)
def hutan_longsor():
    b=Bingkai('hutan_longsor').langit(MALAM,.62,None,op=.8,gel=(.06,.08,.13),trg=(.22,.26,.35)).kabut(11,70,(.24,.29,.39),.86,.3).gabung(); _hujan(b,650,.13,5); b.akhir('hutan_longsor',vg=.36,cerah=1.15)
def satu_pohon():
    b=Bingkai('satu_pohon').langit(('#8FA3C2','#C3BFCB','#EBCFBE','#F8DCC0'),.70,(.22,.52),(.20,.13,.06),op=.55,gel=(.62,.62,.72),trg=(1.,.88,.80)).gunung(-.12,.03,1.15,(.88,.80,.80),.80).kabut(9,75,(.93,.83,.78),.95,.45).gabung().kam((0,0,1.7),4,52,.05)
    k=fbm(b.H,b.W,.5*b.W,.07*b.H,5,21)*np.exp(-((b.Y-.72)/.07)**2)*.75*(b.z>14); b.I=b.I*(1-k[...,None])+A(.95,.87,.82)*k[...,None]
    b.tokoh('sk_arang',-1.0,10.6,.30,1.40,1,(1.,.74,.48),(.97,.92,.92),.6,bayang=.4); b.titik(30,(1.,.9,.75)); b.akhir('satu_pohon',vg=.22)
def jalan():
    b=Bingkai('jalan').langit(SENJA,.60,(.12,.57)).gunung(-.045,.055,1.09,(.90,.50,.46),.62).kabut(14,130,(.98,.62,.46),.80,.2).gabung().kam((0,0,1.65),0,54,.05)
    b.tokoh('truk',4.6,21,.30,3.7,1,balik=0,tutup=3.5); b.tokoh('papan',-2.5,7.4,.05,1.55,1,bayang=.35); b.tokoh('bot_b',.35,8.6,.02,1.85,1); b.titik(40,(1.,.76,.40)); b.akhir('jalan')
def dalam_truk():
    b=Bingkai('dalam_truk').langit(SENJA,.75,(.40,.40)).gabung().kam((0,-2.2,1.55),0,56,.0)
    b.tokoh('butum',-1.2,4.7,0,1.55,1,(1.,.62,.28),(1.,.94,.88),.6); b.tokoh('kaki_telanjang',.75,3.6,0,1.80,-1,(1.,.62,.28),(1.,.94,.88),.7); b.akhir('dalam_truk',cerah=.97,bloom=.5)
def tambang():
    b=Bingkai('tambang').langit(('#070A18','#10162C','#232A42','#4A4E5E'),.30,None,op=.55,gel=(.06,.07,.12),trg=(.22,.24,.32),bintang=1.).kabut(80,330,(.30,.32,.38),.62,.22).gabung().kam((0,0,20.2),-13.5,54,0)
    [b.lampu(x,y,z,l) for x,y,z,l in((-52,151,21.5,.05),(6,151,24.5,.055),(64,151,21.5,.05),(-84,84,19.5,.04),(96,88,19.5,.04))]; b.tokoh('nisan',-4.3,14.6,14.6,.95,1,(1.,.72,.40),(.86,.82,.86),.5,bayang=.45,tutup=1.2); b.tokoh('kaki_telanjang' if 0 else 'semeru',-1.7,14.0,14.6,1.80,1,(1.,.72,.40),(.80,.78,.88),.75,tutup=1.2); b.titik(60,(.60,.62,.68),6,(1.,2.4)); b.akhir('tambang',vg=.34,cerah=1.08)
def tambang_tertimbun():
    b=Bingkai('tambang_tertimbun').langit(('#5E7FB4','#A6AFCB','#F3C3A2','#FFDDA6'),.27,(.78,.20),(.30,.20,.08),op=.7,gel=(.60,.56,.68),trg=(1.05,.80,.66)).kabut(90,360,(1.,.80,.66),.52,.12).gabung().kam((0,0,20.2),-13.5,54,0)
    b.tokoh('nisan',-4.3,14.6,14.6,.95,-1,(1.,.72,.40),(1.,.93,.88),.6,bayang=.45,tutup=1.2); b.tokoh('mandor',9,46,-1.5,2.3,-1,bayang=.4,tutup=8); b.titik(90,(1.,.80,.32),6,(1.2,3.4)); b.akhir('tambang_tertimbun')
def gua():
    b=Bingkai('gua').langit(('#000000','#000000'),1.,None,op=0).kabut(14,40,(.10,.13,.22),.55).gabung().kam((0,-.6,1.7),5,58,0)
    k=np.exp(-((b.X-.515+.02*(b.Y-.5))/(.055+.07*b.Y))**2)*(b.z>10)*np.clip(1.05-b.Y*.85,0,1); b.I+=k[...,None]*A(.40,.50,.66)*.55
    b.tokoh('semeru',.25,9.5,.33,1.80,1,(.75,.86,1.),(.78,.80,.92),.8); b.titik(70,(.62,.70,.85),7,(1.,2.6)); b.akhir('gua',vg=.42,cerah=1.15)
def fajar():
    b=Bingkai('fajar').langit(('#35508F','#7F86B8','#F0A58E','#FFD08A'),.58,(.80,.46),(.45,.28,.08),op=.7,gel=(.52,.46,.62),trg=(1.10,.74,.58)).kabut(500,5200,(.93,.66,.64),.62).gabung().kam((0,0,1.6),-3,54,.02)
    b.tokoh('semeru',-.5,16.6,-2.9,2.6,-1,(1.,.66,.30),(1.,.93,.88),.9,bayang=0,depan=0,tutup=1.6); b.titik(60,(1.,.84,.40),5); b.akhir('fajar')
if __name__=='__main__': [globals()[n]() for n in(sys.argv[1:] or 'halaman hutan hutan_bakar hutan_hujan hutan_longsor satu_pohon jalan dalam_truk tambang tambang_tertimbun gua fajar'.split())]
