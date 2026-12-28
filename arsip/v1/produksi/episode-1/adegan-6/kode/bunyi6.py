"""Suara adegan 6: narasi sesuai waktu gambar, bantalan nada, marimba (tema pembuka kembali utuh waktu dia pulang), angin, arang, pisau, goresan pensil, sebelas tahun lewat, telaga. Hasil: narasi.wav, latar.wav, waktu.json"""
import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt
sr=44100; D=32.; n=int(D*sr); t=np.arange(n)/sr; r=np.random.default_rng(6); L=np.zeros((n,2))
C1,C2,C3,C4,C5,C6,C7,C8,C9=1.9,4.75,7.6,10.7,13.2,17.3,18.6,23.9,29.2; PATAH=.92; RAUT=(4.95,5.50,6.03,6.52,6.96); KLIK=9.52; DAUN=11.95; G1,G2,S1,S2=13.32,15.30,15.42,15.84; LEPAS,LURUS=15.88,16.14; SENTUH=21.45; DORONG,JATUH=24.18,24.66; T1,T2=24.86,26.56; PAS=27.74   # sama dengan adegan6.py
MLM1,MLM2=T1+(T2-T1)*.25,T1+(T2-T1)*.75
NARASI=[(0,1.95),(1,7.72),(2,10.85),(3,13.35),(4,16.56),(5,18.22),(6,25.35),(7,27.75),(8,29.45)]   # nomor kalimat di adegan6.json, detik mulai
AMBIL={1:'b1z',2:'b2z',3:'b3x',4:'b4'}   # kalimat yang direkam ulang supaya tetap jelas di atas musik (rekam6b.py), sisanya k<nomor>
TEKS=json.load(open('adegan6.json')); N=np.zeros(n); O=[]; kr=lambda x:np.sqrt((x[abs(x)>.02]**2).mean()); V=[]
for k,m in NARASI:
    x,s0=sf.read(f'ambil/{AMBIL.get(k,"k%d"%k)}.wav'); assert s0==sr; x=x if x.ndim==1 else x.mean(1); a=np.where(abs(x)>.012)[0]; V.append(x[max(a[0]-int(.03*sr),0):a[-1]+int(.09*sr)])
rata=np.median([kr(x) for x in V])
for (k,m),x in zip(NARASI,V):   # semua kalimat disamakan kerasnya
    x=x/kr(x)*rata; q=int(.012*sr); x[:q]*=np.linspace(0,1,q); x[-q:]*=np.linspace(1,0,q); j=int((m-.02)*sr); N[j:j+len(x)]+=x; O.append([TEKS['baris'][k][0],m,round(m-.02+len(x)/sr,2)])
for a,b in zip(O,O[1:]): assert a[2]<b[1],(a,b)
sf.write('narasi.wav',N,sr); json.dump(O,open('waktu.json','w'),ensure_ascii=False,indent=1)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x); ss=lambda a,b,x=t:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1)); der=lambda:r.normal(size=n)
def taruh(x,at,g=1,pan=0): i=int(at*sr); m=min(len(x),n-i); L[i:i+m,0]+=x[:m]*g*(1-pan*.5); L[i:i+m,1]+=x[:m]*g*(1+pan*.5)
antara=lambda a,b,q=.06:ss(a-q,a+q)*(1-ss(b-q,b+q))
dekat=antara(-1,C1)+antara(C5,C6); rapat=ss(20.4,22.8)*(1-ss(C8-.05,C8+.15)); lama=antara(T1,T2,.25); telaga=ss(C9-.15,C9+.25)
hari=np.where((t>T1)&(t<T2),.5+.5*np.cos(4*np.pi*(t-T1)/(T2-T1)),1.)
for c in(0,1):   # angin
    w=der(); L[:,c]+=(bp(w,170,620)*(.036+.018*np.sin(t*.62+c*.8))+bp(w,700,1500)*.007*(1+np.sin(t*.41+2+c))+bp(w,2200,5600)*(.004+.003*np.sin(t*.9+c)))*(1-.55*dekat)*(1-.75*rapat)*(1+.9*lama)
    w=der(); L[:,c]+=bp(w,2600,7000)*(.010+.006*np.sin(t*1.1+c*2))*telaga+bp(w,1800,5200)*.010*antara(C1+.05,C2,.25)*(1+.6*np.sin(t*3.1+c))   # rumput telaga, daun di dahan
    w=der(); L[:,c]+=bp(w,280,900)*.030*telaga*(.5+.5*np.sin(t*2.4+c*.9))**2   # air di tepi
def jangkrik(f,ku,mod): return np.sin(2*np.pi*f*t)*(np.clip(np.sin(2*np.pi*27*t),0,1)**2)*(np.sin(2*np.pi*2.1*t+mod)>-.2)*ku
L+=(jangkrik(4300,.0085,0)*(1-hari)**1.5)[:,None]; L+=(jangkrik(4150,.0030,1)*telaga)[:,None]*[1,.6]; L+=(jangkrik(4620,.0022,2)*telaga)[:,None]*[.5,1]
def kicau(f,pj=2):
    o=np.zeros(int(.5*sr))
    for i in range(pj): u=np.arange(int(.09*sr))/sr; x=np.sin(2*np.pi*(f*u+(1800*(1 if i%2 else -1))*u**2*2))*np.sin(np.pi*u/.09)**2; j=int(i*.16*sr); o[j:j+len(x)]+=x
    return o
for a,f,p,k in((3.6,3000,.7,.010),(8.6,3300,-.7,.010),(T1+.03,3500,.6,.018),((T1+T2)/2-.07,3200,-.6,.020),(26.62,3400,.5,.016),(29.35,3200,-.5,.013),(30.5,3500,.7,.013),(31.05,3000,.2,.010)): taruh(kicau(f,3),a,k,p)
hz=lambda m:440*2**((m-69)/12)
#   detik, nada, lama masuk, keras
ak=[(.0,[45,57,64],.6,.8),(C1,[53,57,64,69],1.0,.95),(C2,[48,55,64,67],.6,.9),(C3,[50,57,65,69],.7,.95),(KLIK,[55,59,62,67],.25,.95),(C4,[53,60,64,69],.6,.85),(C5,[48,55,60,64],.5,.8),(LURUS,[43,55,58],.08,.35),(C6+.1,[45,57,64],.6,.40),(C7,[45,57,60,64],.9,.85),(20.9,[41,53,60,63],1.2,.95),(C8,[53,60,64,69],.5,.85),(T1,[50,57,62,65],.4,1.),((T1+T2)/2,[55,59,62,67],.4,1.1),(T2,[48,55,60,64,67],.25,1.25),(PAS,[45,57,60,64,67],.6,1.05),(C9,[53,60,64,69],.5,1.15),(30.6,[57,60,64,72],.6,1.1)]
for i,(a,ch,ms,kk) in enumerate(ak):
    b=ak[i+1][0] if i+1<len(ak) else D; ek=.12 if b==LURUS else 1.3; m=int((b-a+ek)*sr); u=np.arange(m)/sr; e=np.clip(u/ms,0,1)*np.clip((b-a+ek-u)/ek,0,1)
    for k,nt in enumerate(ch):
        for d in(-.07,.07): taruh(sum(np.sin(2*np.pi*hz(nt+d)*h*u+k)/h**2.1 for h in(1,2,3,4))*e*.0175*kk*(.8 if nt<50 else 1),a,1,d*8)
def mar(m,d=1.7): u=np.arange(int(d*sr))/sr; f=hz(m); return (np.sin(2*np.pi*f*u)*np.exp(-u*3.3)+.30*np.sin(2*np.pi*f*3.93*u)*np.exp(-u*13)+.08*np.sin(2*np.pi*f*9.2*u)*np.exp(-u*34))*np.clip(u/.003,0,1)
nada=[(.12,72,.5),(.47,76,.45),(.82,79,.4),   # sambungan dari gambar buku di adegan 5, terputus waktu arangnya patah
 (2.1,81,.45),(2.6,76,.45),(3.1,72,.45),(3.65,69,.5),(4.2,64,.45)]
nada+=[(a+.24,m,.5) for a,m in zip(RAUT,(67,72,71,76,79))]+[(7.35,84,.45)]   # tiap serutan satu nada naik
nada+=[(7.65,65,.55),(8.35,69,.45),(8.9,72,.45),(KLIK,79,.7),(KLIK+.12,83,.55),(10.1,74,.4)]
nada+=[(C4+.03+i*.085,m,.42) for i,m in enumerate((69,72,76,79,81,84,88))]+[(11.62,91,.40),(DAUN+.02,72,.4),(12.6,69,.45)]
nada+=[(G1+i*.35,m,g) for i,(m,g) in enumerate(((72,.55),(76,.4),(79,.45),(76,.4),(72,.45),(79,.45)))]+[(S1,84,.5),(S2,88,.45)]
nada+=[(17.62,57,.45),(18.02,52,.5)]   # muka datar: dua nada pendek
nada+=[(C7+.05,69,.5),(19.35,72,.4),(20.1,76,.4),(20.9,60,.55),(SENTUH+.02,53,.75),(22.2,63,.35),(22.9,65,.35),(23.45,68,.38)]
nada+=[(C8+.05,76,.45),(DORONG+.12,81,.45),(JATUH+.13,57,.5)]+[(T1+i*.1417,m,.40+.018*i) for i,m in enumerate((62,65,69,74,77,74,79,83,86,83,79,83))]   # tahun-tahun lewat
nada+=[(T2+.02,60,.7),(T2+.02,84,.65),(T2+.42,79,.5),(27.35,76,.5),(PAS+.02,72,.5),(28.12,88,.55),(28.5,84,.45)]
nada+=[(C9+.02,65,.8),(C9+.02,76,.8),(C9+.42,79,.7),(C9+.82,83,.7),(30.45,81,.7),(30.85,76,.7),(30.85,57,.7),(31.3,84,.45)]   # tema pembuka, utuh lagi
for a,m,g in nada:
    for q,(dt,gg) in enumerate(((0,1),(.36,.28),(.72,.12))):
        if a+dt<D and not(q and a<PATAH): taruh(mar(m),a+dt,g*.060*gg,(-.5,.5,-.3)[q])
tuk=lambda f,c=26,d=.35:(lambda u:np.sin(2*np.pi*f*u)*np.exp(-u*c)*np.clip(u/.002,0,1))(np.arange(int(d*sr))/sr)
def bising(d,a,b,c,ms=.002): u=np.arange(int(d*sr))/sr; return bp(r.normal(size=len(u)),a,b)*np.exp(-u*c)*np.clip(u/ms,0,1)
def desir(d,a,b,puncak=.5): u=np.arange(int(d*sr))/sr/d; return bp(r.normal(size=len(u)),a,b)*np.where(u<puncak,(u/puncak)**2,((1-u)/(1-puncak))**1.6)
def gores(a,b,jarak,ku,lo=1600,hi=5400,lb=.066): g=sum(np.exp(-((t-c)/lb)**2) for c in np.arange(a+.05,b,jarak))*ss(a-.02,a+.04)*(1-ss(b-.02,b+.05)); L[:]+=(bp(der(),lo,hi)*g*ku)[:,None]
gores(.10,PATAH,.17,.050); taruh(bising(.05,1800,9000,90),PATAH,.42); taruh(tuk(980,60,.12),PATAH,.10); [taruh(bising(.03,2500,8000,140),PATAH+.05+.045*i+.02*r.random(),.13*.8**i,r.uniform(-.4,.4)) for i in range(7)]; taruh(desir(.5,400,1900),PATAH+.42,.045,.4)   # arang patah
taruh(desir(.9,1500,6500,.6),2.05,.035); taruh(desir(1.1,1200,6000,.35),3.35,.050,.3)   # ingatan datang dan pergi
for i,a in enumerate(RAUT):   # pisau meraut kayu
    u=np.arange(int(.27*sr))/sr; x=bp(r.normal(size=len(u)),900+120*i,4600)*np.sin(np.pi*np.clip(u/.27,0,1))**.7*(1+.5*np.sign(np.sin(2*np.pi*(38+4*i)*u))*.6); taruh(x,a-.01,.15,.15); taruh(tuk(310+25*i,40,.16),a+.23,.09,.15); [taruh(bising(.03,1500,6000,120),a+.62+.05*j+.03*r.random(),.040,r.uniform(0,.7)) for j in range(4)]
taruh(desir(.45,700,3000,.7),KLIK-.62,.04,.3); taruh(tuk(420,34,.3)+.5*tuk(1260,50,.3),KLIK,.24,.2); taruh(bising(.10,900,5200,50),KLIK,.20,.2); taruh(bising(.4,1500,6000,9,.02),KLIK+.03,.035,.3)
taruh(desir(.95,350,2600,.45),C4-.02,.11); u=np.arange(int(1.2*sr))/sr; taruh(sum(np.sin(2*np.pi*f*u)*np.exp(-u*k)*a for f,k,a in((2637,5,.5),(3951,7,.3),(5274,9,.2))),11.60,.028,.3); taruh(bising(.09,700,3800,45,.006),DAUN,.10,.3)
gores(G1,G2,.165,.055); gores(S1,S2,.42,.075,1400,4800,.15); taruh(desir(.6,350,1700,.4),LEPAS-.02,.06,.5)
u=np.arange(int(.42*sr))/sr; f=470*np.exp(-u*3.1)+26*np.sin(2*np.pi*13*u)*np.exp(-u*3); taruh(np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-u*6.5)*np.clip(u/.004,0,1),LURUS,.17); taruh(tuk(190,26,.2),LURUS+.02,.12)   # senyumnya melorot
L+=((np.sin(2*np.pi*55*t)*.026+np.sin(2*np.pi*82.6*t)*.012+bp(der(),70,220)*.030)*rapat)[:,None]   # dengung rendah di kanvas
taruh(tuk(62,5.5,1.2)+.5*tuk(124,9,1.2),SENTUH,.30); taruh(bising(.05,900,4200,70),SENTUH,.16); g_=ss(SENTUH+.12,SENTUH+.7)*(1-ss(23.55,23.85)); L+=(bp(der(),500,2600)*g_*.022*(1+.8*np.sin(2*np.pi*7.3*t)*np.sin(2*np.pi*1.7*t)))[:,None]; kc=np.zeros(n); q=r.integers(int((SENTUH+.2)*sr),int(23.7*sr),34); kc[q]=r.uniform(-1,1,34); L+=(bp(kc,1200,6000)*.55)[:,None]   # kertas berkerut
taruh(desir(.5,1200,7000,.9),C8-.46,.05)
taruh(desir(.34,900,4200,.4),DORONG-.05,.085,-.3); taruh(tuk(240,28,.22)+.4*bising(.22,500,2600,22),JATUH+.12,.20); taruh(bising(.10,800,3400,40),JATUH+.24,.06)   # topi didorong, jatuh lagi
for a in(MLM1,MLM2): taruh(desir(.44,180,2100,.5),a-.22,.19); taruh(desir(.34,60,240,.5),a-.17,.17)
taruh(desir(1.7,300,1500,.85),T1,.050); taruh(desir(.40,900,4200,.4),PAS+.05,.075,-.3); taruh(desir(.3,900,3800,.4),PAS+.40,.04,-.3)
for i in range(5): taruh(bising(.16,350,2600,24,.012),C9+.14+i*.3226,.115*(1-.12*i),(-.25,.25)[i%2]); taruh(tuk(88,30,.16),C9+.14+i*.3226,.085*(1-.12*i))   # langkah di rumput
en=np.convolve(np.abs(N),np.ones(8820)/8820,'same'); dk=1-.52*np.clip(en/.03,0,1); L*=(dk*np.clip(t/.35,0,1)*np.clip((D-t)/.8,0,1))[:,None]; sf.write('latar.wav',L,sr); print('puncak latar',np.abs(L).max()); [print(o) for o in O]
