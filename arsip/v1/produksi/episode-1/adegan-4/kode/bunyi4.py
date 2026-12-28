"""Suara adegan 4: narasi sesuai waktu gambar, api, kentongan, hujan, guntur, tanah retak, longsor, dan hampir tanpa musik. Hasil: narasi.wav, latar.wav, waktu.json"""
import numpy as np,soundfile as sf,json,os
from scipy.signal import butter,sosfilt,fftconvolve
os.chdir(os.path.dirname(os.path.abspath(__file__))); sr=44100; S=6.3; D=32.+S; n=int(D*sr); t=np.arange(n)/sr; r=np.random.default_rng(4); L=np.zeros((n,2))
C1,C2,C3,C4,C5,C6=(S+q for q in(4.7,9.5,17.2,20.9,27.0,29.2)); RT=S+16.05; KIL=[(S+a,b) for a,b in((9.62,.75),(13.9,.40),(16.07,.8),(17.26,1.),(18.75,.7),(19.9,.8),(21.15,.6),(23.7,.4),(25.9,.65),(29.9,.30))]; ROBOH=[S+q for q in(21.3,21.9,22.9,23.9,24.9,25.3)]   # sama dengan adegan4.py, S = GESER
MULAI=[.95,5.75,9.78]+[S+q for q in(10.25,12.25,17.55,21.05,27.35,29.6)]
BARU=(('Sampai pada suatu ketika, bencana melanda desa itu.','0'),('Malam pertama, kebakaran melahap seluruh desa.','4'),('Nggak ada yang tahu siapa yang membakar.','5'))   # rekam4b.py
v,s0=sf.read('adegan4.wav'); assert s0==sr; W=[(k,'baru',b) for k,b in BARU]+json.load(open('adegan4-waktu.json'))[2:]; N=np.zeros(n); O=[]
for i,((k,a,b),m) in enumerate(zip(W,MULAI)):
    if a=='baru': x=np.load(f'baru/{b}.npy').astype(float); x=x/np.sqrt((x[abs(x)>.02]**2).mean())*.09
    elif i==4: x=np.load('gundul.npy').astype(float); x=x/np.sqrt((x[abs(x)>.02]**2).mean())*.09   # rekaman ulang supaya kata gundul jelas
    else: x=v[int((a-.02)*sr):int((b+.04)*sr)].copy(); x=x/np.sqrt((x[abs(x)>.02]**2).mean())*.09
    q=int(.012*sr); x[:q]*=np.linspace(0,1,q); x[-q:]*=np.linspace(1,0,q); j=int((m-.02)*sr); N[j:j+len(x)]+=x*(1.06,1.14,1.12,1.08,1.05,1.,1.08,1.16,1.03)[i]; O.append([k,m,round(m-.02+len(x)/sr,2)])
for a,b in zip(O,O[1:]): assert a[2]<b[1],(a,b)
sf.write('narasi.wav',N,sr); json.dump(O,open('waktu.json','w'),ensure_ascii=False,indent=1)
bp=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],'band',fs=sr,output='sos'),x); lp=lambda x,f,o=2:sosfilt(butter(o,f,'low',fs=sr,output='sos'),x); hal=lambda a,b,x=t:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1)); nz=lambda m=n:r.normal(size=m)
kurva=lambda *p:np.interp(t,[a for a,_ in p],[b for _,b in p])
def taruh(x,at,g=1,pan=0.):
    i=int(at*sr); m=min(len(x),n-i)
    if m>0: L[i:i+m,0]+=x[:m]*g*(1-pan*.6); L[i:i+m,1]+=x[:m]*g*(1+pan*.6)
def lambat(f,s): x=lp(np.random.default_rng(s).normal(size=n//200+3),f,1) if 0 else np.interp(np.arange(n),np.arange(0,n+400,int(sr/f)),np.random.default_rng(s).random(len(np.arange(0,n+400,int(sr/f))))); return x   # naik turun acak pelan
# api
api=kurva((1.1,.0),(2.6,.12),(5.,.30),(C1-.05,.62),(C1+.05,1.),(C2-.4,1.),(C2+.15,.10),(C2+1.1,0)); dekat=kurva((C1-.05,0),(C1+.05,1),(C2-.2,1),(C2+.1,0))
for c in(0,1):
    L[:,c]+=bp(nz(),45,240)*api*(.22+.16*lambat(6,10+c)); L[:,c]+=bp(nz(),300,1500)*api*(.020+.038*lambat(9,20+c)); L[:,c]+=bp(nz(),2500,8000)*dekat*.012*lambat(12,30+c)
for a in np.cumsum(r.exponential(.034,400)):   # letupan kayu
    if a<C2+.2:
        i=int(a*sr); g=api[min(i,n-1)]*(.25+.75*r.random()**2.5); m=int((.012+.05*r.random())*sr); f=r.uniform(900,4200); x=bp(nz(m+200),f*.7,min(f*1.8,9000))[200:]*np.exp(-np.arange(m)/sr*r.uniform(60,220)); taruh(x,a,g*(.17 if a>C1 else .10),r.uniform(-.8,.8))
# jangkrik: malam masih tenang sebelum api kelihatan
for c in(0,1):
    q=t+c*.13; L[:,c]+=np.sin(2*np.pi*(4150+60*c)*t)*(np.sin(2*np.pi*23*q)>0)*np.clip(np.sin(2*np.pi*1.35*q)*3,0,1)*kurva((.1,.0),(.6,1.),(2.2,.8),(4.6,0))*.0042
# kentongan: tanda bahaya dari desa, jauh
def tong(f): u=np.arange(int(.22*sr))/sr; return (np.sin(2*np.pi*f*u)*np.exp(-u*30)+.45*np.sin(2*np.pi*f*2.63*u)*np.exp(-u*55)+.2*bp(nz(len(u)),700,2500)*np.exp(-u*130))*np.clip(u/.0015,0,1)
G=np.zeros(n)
for i,a in enumerate(np.arange(4.95,C1+3.2,.168)): x=tong(392*(1+.012*r.normal())); j=int((a+.012*r.normal())*sr); G[j:j+len(x)]+=x*(.8+.35*r.random())*(1 if i%7 else .35)
u=np.arange(int(1.3*sr))/sr; ir=bp(np.random.default_rng(8).normal(size=len(u)),250,3000)*np.exp(-u*4.4)*.035; ir[0]=1.; G=fftconvolve(G,ir)[:n]*kurva((4.9,.8),(5.6,.8),(5.9,.45),(9.2,.45),(9.4,.7),(9.8,.4),(C1+.1,.25),(S+7.6,.15),(S+8.2,0)); L+=np.c_[G*1.15,G*.8]*.040
# langkah berlari
def langkah(k=1.): m=int(.12*sr); u=np.arange(m)/sr; return bp(nz(m),500,3200)*np.exp(-u*42)*.7+np.sin(2*np.pi*(105*u-160*u*u))*np.exp(-u*36)*k
for j,(v0,tg) in enumerate(((2.32,5.4),(2.8,6.0),(2.16,6.2),(2.48,7.2),(2.64,8.7),(2.4,9.7))):   # tiap warga di tepi dekat, paling keras waktu lewat di tengah
    for a in np.arange(tg-1.7,min(tg+1.8,C1),1/(2*v0)): taruh(langkah(),a,.040*np.clip(1-abs(a-tg)/2.,.05,1),-(a-tg)*.5)
for i,a in enumerate(np.arange(C1+.06,C1+1.98,.185)): taruh(langkah(1.2),a,.115,-.6+a*0+.55*(a-C1)/2)
m=int(.45*sr); u=np.arange(m)/sr; taruh(bp(nz(m),700,4200)*np.exp(-u*7)*np.clip(u/.03,0,1),C1+1.98,.10,0)   # berhenti mendadak
# dahan jatuh
def patah(f=1.): m=int(.35*sr); u=np.arange(m)/sr; e=np.exp(-u*48)+.6*np.exp(-np.abs(u-.055)*90)*(u>.05)+.45*np.exp(-np.abs(u-.13)*80)*(u>.12); return bp(nz(m),350*f,5200*f)*e
def debum(f=52,d=1.1): m=int(d*sr); u=np.arange(m)/sr; return (np.sin(2*np.pi*(f*u+f*.5*np.exp(-u*18)/18*-1))*np.exp(-u*5.5)+lp(nz(m),160)*2.2*np.exp(-u*7))*np.clip(u/.004,0,1)
taruh(patah(),C1+1.62,.34,.4); m=int(.4*sr); u=np.arange(m)/sr; taruh(bp(nz(m),250,1400)*np.sin(np.pi*u/.4)**2,C1+1.74,.16,.4); taruh(debum(58),C1+2.08,.42,.3); taruh(patah(.7),C1+2.09,.26,.3)
# hujan
hj=kurva((C2-1.3,0),(C2-.1,.35),(C2+.05,.95),(RT,1.),(C3,.80),(C4,.60),(C4+.4,.62),(C5-.05,.66),(C5+.05,.36),(C6,.36),(C6+.1,.70),(D,.70))
for c in(0,1): L[:,c]+=bp(nz(),900,7500,1)*hj*(.040+.008*lambat(3,40+c))+bp(nz(),250,900)*hj*(.026+.012*lambat(2,50+c)); L[:,c]+=bp(nz(),320,760)*kurva((C2,0),(C2+1,.9),(RT,1.),(C3+.2,.0))*(.018+.040*lambat(7,60+c))
for a in np.cumsum(r.exponential(.0135,1700)):
    if C2-.9<a+C2-.9<D-.2: a=a+C2-.9; m=int(.022*sr); u=np.arange(m)/sr; f=r.uniform(900,3800); taruh(np.sin(2*np.pi*f*u*(1+4*u))*np.exp(-u*r.uniform(180,420)),a,hj[int(a*sr)]*.050*r.random()**2,r.uniform(-1,1))
# guntur
def guntur(k,s): 
    q=np.random.default_rng(s); d=3.2; m=int(d*sr); u=np.arange(m)/sr; e=sum(q.uniform(.4,1)*np.exp(-np.clip(u-a,0,9)*q.uniform(1.6,3.4))*(u>a)*np.clip((u-a)/.03,0,1) for a in(0,.12,.34,.7,1.1)); x=lp(q.normal(size=m),150)*2.6*e+bp(q.normal(size=m),150,620)*.8*np.exp(-u*3.0)*np.clip(u/.02,0,1); return x+k*bp(q.normal(size=m),700,5000)*np.exp(-u*11)*(1+q.random(m))*.55
for i,(a,k) in enumerate(KIL): taruh(guntur(k,70+i),a+.10+.25*(1-k),.26*k*(.55 if a>C5 else 1.),(-.4,.4,0,.3,-.3)[i%5])
# tanah retak
for a in RT+np.array([0,.05,.13,.22,.36,.47,.66,.80,1.02]): taruh(patah(r.uniform(.35,.8)),a,.30*r.uniform(.55,1),r.uniform(-.7,.7))
taruh(debum(40,1.6),RT,.55); taruh(debum(34,1.8),RT+.42,.42)
# longsor: gemuruh, batu, kayu patah
gm=kurva((RT-.7,0),(RT,.28),(C3-.05,.55),(C3+.05,.72),(C4-.3,1.06),(C4-.02,1.08),(C4+.15,.40),(C5-.45,.44),(C5-.05,.60),(C5+.08,.22),(C6-.02,.26),(C6+.1,.46),(S+31.,.50),(D,.30))
for c in(0,1): L[:,c]+=lp(nz(),75,2)*gm*(1.5+.9*lambat(5,80+c)); L[:,c]+=bp(nz(),75,300)*gm*(.16+.16*lambat(8,90+c)); L[:,c]+=bp(nz(),300,1800)*gm**1.6*(.020+.060*lambat(11,100+c))
for a in np.cumsum(r.exponential(.050,400))+RT:
    if a<C5: i=int(a*sr); f=r.uniform(120,520); m=int(.16*sr); u=np.arange(m)/sr; taruh((np.sin(2*np.pi*f*u)*np.exp(-u*32)+.8*bp(nz(m),f*1.5,f*7)*np.exp(-u*45)),a,gm[i]**1.5*.095*r.random()**1.6,r.uniform(-.9,.9))
for a in(17.5,17.95,18.3,18.62,19.05,19.3,19.62,19.95,20.2,20.55,20.7): taruh(patah(r.uniform(.45,.9)),S+a,.20*r.uniform(.6,1.),r.uniform(-.8,.8))
taruh(patah(.5),S+20.48,.42,.6); taruh(debum(46),S+20.52,.38,.6)   # rumah tersapu
def derit(d,f0,f1): m=int(d*sr); u=np.arange(m)/sr; f=f0+(f1-f0)*(u/d)**2; ph=np.cumsum(f)/sr; x=np.sign(np.sin(2*np.pi*ph))*np.exp(-((ph%1)*6)); return bp(x+.4*nz(m)*np.exp(-((ph%1)*9)),260,2200)*np.sin(np.pi*np.clip(u/d,0,1))**.7
for i,a in enumerate(ROBOH): p=(-.8,.5,-.3,.8,-.8,.3)[i]; taruh(derit(1.1,38,70+8*i),a-.1,.036,p); taruh(patah(.6),a+.75,.09,p); taruh(debum(48),a+1.48,.22,p)
# Mbah Karso berlari, mengangkat, Semeru memegang dahan
for a in np.arange(C4+.1,S+22.3,.30): taruh(langkah(1.6),a,.10,-.4+.3*(a-C4))
gs=lambda d,a,b:bp(nz(int(d*sr)),a,b)*np.sin(np.pi*np.arange(int(d*sr))/int(d*sr))**2
taruh(gs(.5,500,2600),S+22.72,.05,.1); taruh(gs(.35,700,3200),S+23.6,.06,.1); taruh(patah(.9)*.4,S+24.55,.12,.1); taruh(gs(.6,1800,6500),S+24.4,.045,-.1)
for a in(29.25,30.15,31.0): taruh(derit(.8,52,64),S+a,.030,.3)
# angin di atas dahan
L+=np.c_[bp(nz(),220,900)*(.02+.05*lambat(1.5,120)),bp(nz(),220,900)*(.02+.05*lambat(1.5,121))]*kurva((C4,0),(C4+1,.5),(C5,.4),(C6,1.),(D,1.))[:,None]
# hampir tanpa musik: dengung rendah di awal, lalu satu bantalan nada pelan waktu Mbah Karso tersenyum
hz=lambda q:440*2**((q-69)/12)
def nada(ch,a,b,g,naik=1.2,turun=1.2):
    m=int((b-a)*sr); u=np.arange(m)/sr; e=np.clip(u/naik,0,1)*np.clip((b-a-u)/turun,0,1)
    for k,q in enumerate(ch):
        for d in(-.07,.07): taruh(sum(np.sin(2*np.pi*hz(q+d)*h*u+k)/h**2.2 for h in(1,2,3))*e,a,g,d*8)
nada([33,40],1.6,S+9.4,.020,3.,1.5); nada([53,57,60,64],S+26.7,S+29.9,.017,.9,1.0); nada([50,57,60,65],S+29.2,S+31.9,.017,.9,1.1)
def mar(q,d=1.9): u=np.arange(int(d*sr))/sr; f=hz(q); return (np.sin(2*np.pi*f*u)*np.exp(-u*2.8)+.25*np.sin(2*np.pi*f*3.93*u)*np.exp(-u*14))*np.clip(u/.004,0,1)
for a,q,g in((.12,79,.55),(.48,76,.5),(.86,72,.5),(1.7,69,.42),(2.75,64,.38),(S+27.12,76,.6),(S+28.9,72,.55),(S+29.25,69,.5),(S+31.05,64,.45)):   # lima nada pertama: sisa marimba adegan 3 yang turun lalu berhenti
    for dt,gg,p in((0,1,-.3),(.42,.25,.4),(.84,.10,-.2)): 
        if a+dt<D: taruh(mar(q),a+dt,g*.055*gg,p)
en=np.convolve(np.abs(N),np.ones(8820)/8820,'same'); dk=1-kurva((C2-.3,.68),(C2+.2,.52))*np.clip(en/.03,0,1); tg=np.clip(en/.03,0,1)[:,None]*np.maximum(hal(S+16.8,S+17.3),1-hal(C2-.2,C2+.2))[:,None]; L-=np.c_[bp(L[:,0],900,3800,1),bp(L[:,1],900,3800,1)]*.45*tg; L*=(dk*np.clip(t/.5,0,1)*np.clip((D-t)/.95,0,1))[:,None]; L=np.tanh(L*1.15)/1.15; sf.write('latar.wav',L,sr); print('puncak latar',np.abs(L).max()); [print(o) for o in O]
for a,b,k in((0,C1,'desa'),(C1,C2,'hutan'),(C2,RT,'hujan'),(C3,C4,'longsor'),(C4,C5,'pohon'),(C5,C6,'wajah'),(C6,D-.5,'dahan')): print(k,round(20*np.log10(np.sqrt((L[int(a*sr):int(b*sr)]**2).mean())),1),'dB')
