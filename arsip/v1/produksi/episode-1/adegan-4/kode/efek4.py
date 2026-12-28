"""Efek adegan 4: api, asap, bara, hujan, percikan, kilat, dan tinggi tanah tempat 3D. Dipakai adegan4.py."""
import numpy as np,cv2,math; from panggung import W,H,XX,YY,ss,A,f32
def per(n,b0,b1,seed):   # derau berulang, simpangan baku 1
    r=np.random.default_rng(seed); F=np.fft.fft2(r.normal(size=(n,n))); q=np.fft.fftfreq(n)*n; R=np.hypot(*np.meshgrid(q,q)); F*=np.exp(-((R-b0)/b1)**2); z=np.fft.ifft2(F).real; return ((z-z.mean())/z.std()).astype(f32)
NA,NB,NC=per(512,7,5,1),per(512,16,10,2),per(512,34,20,3)
def ambil(N,u,v):
    u,v=np.asarray(u,f32),np.asarray(v,f32); o=cv2.remap(N,np.atleast_2d(u%512).astype(f32),np.atleast_2d(v%512).astype(f32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); return o.reshape(u.shape)
# ---------- api bertepi tegas, empat warna seperti lembar desain
_T=np.linspace(-.2,1.2,2048,dtype=f32); LUT=np.zeros((2048,4),f32)
for th,c in((0.,(.90,.22,.05)),(.15,(1.,.48,.09)),(.33,(1.,.80,.28)),(.55,(1.,.96,.74))): m=ss(th,th+.030,_T)[:,None].astype(f32); LUT=LUT*(1-m)+A(*c,1.)*m
def api(I,px,py,w,h,t,sd,al=1.,sinar=None):
    """px,py: tengah bawah api di layar; w,h: ukuran piksel. sinar: peta cahaya kecil yang ikut ditambah"""
    HH,WW=I.shape[:2]; x0,x1,y0,y1=max(int(px-w*.85),0),min(int(px+w*.85),WW),max(int(py-h*1.25),0),min(int(py+h*.03)+2,HH)
    if sinar is not None: sinar.append((px,py-h*.4,w,h,al))
    if x1-x0<3 or y1-y0<3 or h<4: return I
    s=max(1.,h/200.); nx,ny=max(3,int((x1-x0)/s)),max(3,int((y1-y0)/s)); X=np.linspace(x0,x1-1,nx,dtype=f32)[None].repeat(ny,0); Y=np.linspace(y0,y1-1,ny,dtype=f32)[:,None].repeat(nx,1); u=(X-px)/(w*.5); v=np.clip((py-Y)/h,-.05,1.4); r=(h/w)**.5
    vp=np.maximum(v,0); u=u+ambil(NA,np.full_like(u,sd*37.),v*26*r+t*58+sd*11)*.17*vp**1.1+.05*np.sin(t*7+sd*3)*vp
    n1=ambil(NA,u*34+sd*61,v*46*r+t*92+sd*17); n2=ambil(NB,u*34+sd*23,v*44*r+t*128+sd*7); bt=1-np.abs(u)*(1+.55*np.exp(-vp/.045))-vp**1.2*(1.0+.33*n1+.27*n2)+.05*n2*(1-vp); bt=(bt-1.5*np.clip(1-v/np.maximum(.13+.05*n2,.05),0,1.6)**2*(.25+np.abs(u))-1.2*ss(.92,1.2,v)).astype(f32)
    b=cv2.resize(bt,(x1-x0,y1-y0),interpolation=cv2.INTER_LINEAR) if s>1 else bt; L=LUT[np.clip((b+.2)/1.4*2047,0,2047).astype(np.int32)]*al; q=np.s_[y0:y1,x0:x1]; I[q]=I[q]*(1-L[...,3:])+L[...,:3]*1.06; return I
def cahaya(I,S,ku=.32,warna=(.42,.13,.02)):   # pendar di sekitar api
    h,w=I.shape[0]//8,I.shape[1]//8; Y,X=np.mgrid[0:h,0:w].astype(f32)*8; G=np.zeros((h,w),f32)
    for px,py,a,b,al in S: G+=np.exp(-(((X-px)/(a*1.3))**2+((Y-py)/(b*1.05))**2))*al
    I+=cv2.resize(np.minimum(G,2.2),(I.shape[1],I.shape[0]),interpolation=cv2.INTER_LINEAR)[...,None]*A(*warna)*ku; return I
def asap(I,t,k,warna,seed=0,naik=26.,geser=9.,skala=1.,ambang=.1,rapat=1.):   # kabut atau asap bergerak. k: bobot (H/8 x W/8) atau angka
    h,w=I.shape[0]//8,I.shape[1]//8; Y,X=np.mgrid[0:h,0:w].astype(f32)*8*.09/skala; n=.62*ambil(NA,X+seed*71-t*geser,Y*1.35+t*naik+seed*39)+.38*ambil(NB,X*1.1+seed*17-t*geser*1.6,Y*1.5+t*naik*1.5); d=np.clip(ss(-1.2+ambang,1.6+ambang,n)*rapat*k,0,1).astype(f32)
    d=cv2.resize(d,(I.shape[1],I.shape[0]),interpolation=cv2.INTER_LINEAR)[...,None]; wr=A(*warna) if not isinstance(warna,np.ndarray) else warna; I*=1-d; I+=d*wr; return I
def bintik(I,x,y,r,c,a):   # titik cahaya lembut
    R=int(r*2.6)+2; x0,y0=int(x)-R,int(y)-R
    if a<=0 or x0<0 or y0<0 or x0+2*R+1>I.shape[1] or y0+2*R+1>I.shape[0]: return
    d=np.arange(-R,R+1); g=np.exp(-((d-(x-int(x)))/r)**2); gy=np.exp(-((d-(y-int(y)))/r)**2); I[y0:y0+2*R+1,x0:x0+2*R+1]+=(gy[:,None]*g[None]*a)[...,None]*A(*c)
_B=np.random.default_rng(3).random((260,6))
def bara(I,t,n=120,ku=1.,angin=70.,geser=0.,y0=1.08):   # bara beterbangan ke atas
    for a,b,c,d,e,g in _B[:n]:
        v=150+260*c; T=(H*y0+60)/v; s=(t+a*97)%T; x=(b*(W+500)-250+angin*s*(.5+d)+34*math.sin(s*(2+3*e)+a*20)-geser*(.4+.8*d))%(W+100)-50; y=H*y0-v*s; bintik(I,x,y,1.4+3.0*e**2.2,(1.,.50+.25*g,.10+.12*g),ku*(.55+.45*math.sin(t*9+a*40))*min(1,s*3)*(1-.6*s/T)*1.5)
# ---------- hujan
_H=[np.random.default_rng(20+i).random((n,4)) for i,n in enumerate((520,300,110,22))]; LP=((26,46,1500,70,1),(50,84,2100,105,1),(95,160,2900,150,2),(230,380,4300,150,5))   # panjang, laju, terang, tebal
def hujan(I,t,ku=1.,miring=-.20,lapis=(0,1,2,3),terang=1.,geser=0.):
    O=np.zeros((H,W),np.uint8)
    for i in lapis:
        l0,l1,v,c,tb=LP[i]; M=np.zeros((H,W),np.uint8) if i==3 else O; n=int(len(_H[i])*min(1,ku))
        for a,b,d,e in _H[i][:n]:
            L=l0+(l1-l0)*d; V=v*(.85+.3*e); T=(H+L+80)/V; s=(t+b*T*7)%T; k=int((t+b*T*7)/T); y=-L-40+V*s; x=((a+k*.6180339*(.3+a))%1)*(W+500)-60+miring*y*-1*-1-geser*(.3+.25*i); x=(x+100)%(W+560)-100; cv2.line(M,(int(x),int(y)),(int(x+miring*L),int(y+L)),int(c*(.6+.4*e)),tb,cv2.LINE_AA)
        if i==3: O=cv2.max(O,cv2.GaussianBlur(M,(0,0),2.4))
    I+=(O.astype(f32)*(1/255.))[...,None]*A(.72,.82,1.)*.78*terang; return I
def percik(I,t,titik_,n=46,ku=1.):   # cipratan hujan di tanah. titik_(a,b) -> x,y layar, skala piksel per meter
    O=np.zeros((H,W),np.uint8)
    for j in range(n):
        T=.22; q=t/T+j*.37; k=int(q); s=q-k; r=np.random.default_rng((j*7919+k*104729)%(2**31)); a,b,c=r.random(3); x,y,p=titik_(a,b)
        if not(-20<x<W+20 and 0<y<H+20): continue
        R=p*(.010+.035*s); cv2.ellipse(O,(int(x),int(y)),(max(1,int(R)),max(1,int(R*.32))),0,0,360,int(105*(1-s)),1,cv2.LINE_AA)
        for g in(-1,1): h_=p*(.028+.045*c)*4*s*(1-s); cv2.circle(O,(int(x+g*R*(.7+.5*a)),int(y-h_*(1 if g>0 else .6))),max(1,int(p*.005)),int(210*(1-s)),-1,cv2.LINE_AA)
    I+=(O.astype(f32)*(1/255.))[...,None]*A(.66,.77,.98)*.62*ku; return I
def kilat(t,W_):   # cahaya kilat: beberapa kedipan lalu padam
    o=0.
    for a,k in W_:
        s=t-a
        if 0<=s<1.1: o+=k*(math.exp(-s*13)+.75*math.exp(-abs(s-.17)*22)*(s>.10)+.30*math.exp(-s*3.4))
    return o
def goyang(t,ku,f=11.,seed=0):   # kamera bergetar
    return ku*(math.sin(t*f*2.1+seed)+.6*math.sin(t*f*3.7+seed*2+1)),ku*(math.sin(t*f*2.7+seed+2)+.6*math.sin(t*f*4.3+seed*3)),ku*.05*math.sin(t*f*1.9+seed)
# ---------- tinggi tanah, rumus yang sama dengan tempat4.py
PT=np.random.default_rng(11).random((256,256))
def ns(x,y): xi,yi=np.floor(x).astype(int),np.floor(y).astype(int); u,v=x-xi,y-yi; u=u*u*(3-2*u); v=v*v*(3-2*v); g=lambda a,b:PT[a%256,b%256]; return (g(xi,yi)*(1-u)+g(xi+1,yi)*u)*(1-v)+(g(xi,yi+1)*(1-u)+g(xi+1,yi+1)*u)*v
def fbm(x,y,o=5):
    x=np.asarray(x,float); y=np.asarray(y,float); s=0; a=.5
    for i in range(o): s=s+a*ns(x+17*i,y+31*i); x=x*2.03; y=y*2.03; a*=.5
    return s
def z_bakar(x,y): return float(.22*fbm(x*.25,y*.25,3)+.07*fbm(x*1.3,y*1.3,3)+max(y-14,0)*.045)
def z_lereng(x,y):
    u=min(x,30.); z=-.31*u-.0022*max(u,0)**2+.045*np.clip(y,0,60)*np.clip(1-x/14,0,1.6)-np.clip(y-6,0,60)*.055*np.clip(x/14,0,1); return float(max(z,-12.6)+.50*(fbm(x*.16+4,y*.13,4)-.45)*2+.15*np.abs(fbm(x*.9,y*.8,4)-.45)*2+.035*fbm(x*4,y*4,3))
def z_dahan(x,y): return float(.62*np.exp(-(((x-1.0)/2.6)**2+((y-9.2)/2.2)**2))+.30*(fbm(x*.22,y*.22,3)-.4)+.10*np.abs(fbm(x*.9,y*.9,4)-.45)*2+max(y-15,0)*.16)
def z_longsor(x,y): return float(.30*np.clip(y-7,0,99)+.40*(fbm(x*.16,y*.16,4)-.45)*2+.12*np.abs(fbm(x*.9,y*.9,3)-.45)*2+.012*np.clip(abs(x)-6,0,40)**1.5)
def muka_longsor(x,t): return float(47-9.6*t+3.2*(fbm(x*.13+2,t*.25,3)-.45)*2+1.1*(fbm(x*.6+7,t*.9,3)-.45)*2+.02*abs(x)**1.4)

def kerikil(I,x,y,r,c,sd):   # pecahan tanah bersudut
    r=max(1.2,r); a=np.arange(5)*1.2566+sd*9; q=r*(.7+.5*np.modf(np.sin(a*7+sd*50)*43.7)[0]); cv2.fillPoly(I,[np.c_[x+np.cos(a)*q,y+np.sin(a)*q].round().astype(np.int32)],c,cv2.LINE_AA)
def lumpur(I,S,t,yf,z0=.75,kabut=(.20,.25,.35)):   # tanah cair mengalir mendekat di antara pohon. yf: jarak tepi depannya
    k=4; X,Y=XX[::k,::k],YY[::k,::k]; tx,tz,ty=S.t3; n=math.radians(S.naik); u=((X-W/2)/S.zm+S.cx-S.uc)/FL_; q=-((Y-H/2)/S.zm+S.cy-S.vc)/FL_; d1=math.cos(n)-q*math.sin(n); d2=math.sin(n)+q*math.cos(n); s=(z0-S.p[2]-ty)/np.minimum(d2,-1e-3); s=np.where(d2<-.004,s,1e4); yw=S.p[1]+tz+s*d1; xw=S.p[0]+tx+s*u
    n1=ambil(NA,xw*13+3*np.sin(yw*.7),yw*15+t*62); n2=ambil(NB,xw*20,yw*24+t*100); e=yw-yf-1.3*ambil(NA,xw*16,np.full_like(xw,t*16)); m=ss(-.15,.15,e)*(yw<70); g=.95+.42*n1+.26*n2; bk=np.exp(-((e-.25)/.42)**2)*(1.1+.5*n2); kb=1-np.exp(-np.maximum(yw-9,0)/26)
    c=np.stack([.150*g+.13*bk,.120*g+.13*bk,.118*g+.15*bk],-1)*(1-kb[...,None])+A(*kabut)*.92*kb[...,None]; m=cv2.resize(m.astype(f32),(W,H),interpolation=cv2.INTER_LINEAR)[...,None]; c=cv2.resize(c.astype(f32),(W,H),interpolation=cv2.INTER_LINEAR); I*=1-m; I+=c*m
    for j,(a,b,d) in enumerate(np.random.default_rng(31).random((70,3))):   # batu dan patahan kayu yang ikut hanyut
        L=34*b; y=yf+.4+((L-t*(3.+1.5*d))%34); x=(a-.5)*(y*1.25)
        if y<40: px,py,p=S.titik(x,y,z0+.05+.07*math.sin(t*6+j)); r=p*(.07+.20*d*d); h_=1-math.exp(-max(y-9,0)/26); w=tuple(float(v) for v in(A(.075,.066,.070)*(1-h_)+A(*kabut)*.8*h_)); kerikil(I,px,py,r,w,a) if j%3 else cv2.line(I,(int(px-r*2.6),int(py)),(int(px+r*2.6),int(py-r*(b-.5)*2)),w,max(1,int(r*.8)),cv2.LINE_AA)
FL_=1884.
