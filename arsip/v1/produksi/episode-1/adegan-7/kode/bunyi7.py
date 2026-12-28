"""Suara adegan 7: narasi sesuai waktu gambar, tema pembuka, lalu musik dan angin berhenti waktu garis merah muncul. Dengung rendah, goresan garis, detak, angin di kabut. Hasil: narasi.wav, latar.wav, waktu.json"""
import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt
sr=44100; D=32.; n=int(D*sr); t=np.arange(n)/sr; r=np.random.default_rng(7); L=np.zeros((n,2))
T1,T2,T3=1.05,1.80,2.50; C1,C2,C3,C4,C5,C6,C7,C8,C9=3.25,6.5,8.15,13.0,14.75,19.35,25.2,28.25,30.0; HENTI,NISAN,BALIK=16.15,17.1,21.82; DIAM=6.95   # sama dengan adegan7.py
AM='ambil/'; NS=[('Tiap tahun lukisannya selalu sama.',AM+'00_00.wav',0,None,.90),('Danau.',AM+'04_01.wav',0,.55,3.72),('Rumah.',AM+'04_01.wav',.50,1.20,4.50),('Gunung.',AM+'04_01.wav',1.14,None,5.33),('Tahun ini beda.',AM+'05_02.wav',0,None,6.98),('Ada garis merah tumbuh dari dasar danau.',AM+'06_00.wav',0,None,8.78),
 ('Naik ke tepi.','ambil2/00_21.wav',0,1.15,11.92),('Naik ke lereng.','ambil2/00_21.wav',1.35,None,13.32),('Lalu berhenti di satu titik, persis di makam keluarganya.',AM+'09_00.wav',0,None,14.92),('Semeru melihat ke kanvas.','ambil2/01_31.wav',0,2.02,19.62),('Lalu ke lereng.','ambil2/01_31.wav',2.14,None,21.80),('Di sana cuma ada kabut.',AM+'12_02.wav',0,None,23.42),('Jalan ke sana ditutup sejak bencana.',AM+'13_03.wav',0,None,25.55),('Kata petugas, tanahnya masih rawan.',AM+'14_02.wav',0,None,28.42)]
N=np.zeros(n); O=[]; X=[]
for k,b,a0,a1,m in NS:
    v,s0=sf.read(b); assert s0==sr; x=v[int(a0*sr):None if a1 is None else int(a1*sr)].copy(); q=np.where(abs(x)>.012)[0]; x=x[max(0,q[0]-int(.09*sr)):q[-1]+int(.07*sr)]; X.append(x)
kr=lambda x:np.sqrt((x[abs(x)>.02]**2).mean())
for (k,_,_,_,m),x in zip(NS,X):
    x=x*(.09/kr(x)); q=int(.012*sr); x[:q]*=np.linspace(0,1,q); x[-q:]*=np.linspace(1,0,q); j=int((m-.02)*sr); N[j:j+len(x)]+=x; O.append([k,m,round(m-.02+len(x)/sr,2)])
for a,b in zip(O,O[1:]): assert a[2]<b[1]+.02,(a,b)
sf.write('narasi.wav',N,sr); json.dump(O,open('waktu.json','w'),ensure_ascii=False,indent=1)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x); ss=lambda a,b,x=t:np.clip((x-a)/(b-a),0,1); der=lambda:r.normal(size=n)
def taruh(x,at,g=1,pan=0): i=int(at*sr); m=min(len(x),n-i); L[i:i+m,0]+=x[:m]*g*(1-pan*.5); L[i:i+m,1]+=x[:m]*g*(1+pan*.5)
hz=lambda m:440*2**((m-69)/12); biasa=1-ss(DIAM-.35,DIAM+.05)   # suara alam berhenti waktu garisnya mau muncul
kabut=ss(BALIK-.2,BALIK+1.4)
for c in(0,1):   # angin, air, dan angin panjang di kabut
    w=der(); L[:,c]+=(bp(w,180,700)*(.035+.02*np.sin(t*.7+c))+bp(w,900,2600)*.010*(1+np.sin(t*.45+1+c))+bp(der(),350,1100)*.012*(1+np.sin(t*2.1+c*2)))*(biasa+.16*ss(C6,C6+1.)*(1-kabut))
    w=der(); f=bp(w,150,520)*(.050+.024*np.sin(t*.9+c*1.1))+bp(w,620,980)*.022*(1+np.sin(t*.53+c*.7))**2*.5+bp(w,1500,4200)*.004; L[:,c]+=f*kabut
for f,p,s in((4300,-.7,0),(4750,.7,.37)):   # jangkrik, ikut diam
    e=(np.sin(2*np.pi*(t+s)*1.35)>.25)*(.5+.5*np.sin(2*np.pi*t*31)); e=np.convolve(e,np.ones(300)/300,'same'); x=np.sin(2*np.pi*f*t)*e*.0045*(biasa*(1-.8*ss(T1,T1+.1)*(1-ss(T3,T3+.1)))); L[:,0]+=x*(1-p*.5); L[:,1]+=x*(1+p*.5)
hj=ss(T2,T2+.12)*(1-ss(T3,T3+.14)); L+=np.c_[bp(der(),1200,7000),bp(der(),1200,7000)]*(.030*hj)[:,None]   # hujan tahun lalu
def bising(d,a,b,c,ms=.002): u=np.arange(int(d*sr))/sr; return bp(r.normal(size=len(u)),a,b)*np.exp(-u*c)*np.clip(u/ms,0,1)
tuk=lambda f,c=26,d=.35:(lambda u:np.sin(2*np.pi*f*u)*np.exp(-u*c)*np.clip(u/.002,0,1))(np.arange(int(d*sr))/sr)
def desir(d,a,b): u=np.arange(int(d*sr))/sr; return bp(r.normal(size=len(u)),a,b)*np.sin(np.pi*u/d)**2
for a,p in((T1,-.4),(T2,0),(T3,.4)): taruh(desir(.30,500,3600),a-.04,.13,p)   # sapuan kuas ganti tahun
#   bantalan nada: detik, nada, lama masuk, keras, lama habis
ak=[(.0,[57,64,67,71],.9,1.,1.2),(C1,[53,60,64,69],.6,1.,1.),(5.2,[60,64,67,74],.4,1.05,.10),(DIAM,None,0,0,0),(BALIK+.1,[45,52,57,60],1.2,.85,1.4),(C7+.1,[43,50,55,58],.9,.9,1.4),(C8,[41,48,53,57],.7,.9,1.4),(C9+.1,[45,52,57,64],.7,1.,1.4)]
for i,(a,ch,ms,kk,ek) in enumerate(ak):
    if ch is None: continue
    b=ak[i+1][0] if i+1<len(ak) else D; m=int((b-a+ek)*sr); u=np.arange(m)/sr; e=np.clip(u/ms,0,1)*np.clip((b-a+ek-u)/ek,0,1)
    for k,nt in enumerate(ch):
        for d in(-.07,.07): taruh(sum(np.sin(2*np.pi*hz(nt+d)*h*u+k)/h**2.1 for h in(1,2,3,4))*e*.0165*kk*(.85 if nt<50 else 1),a,1,d*8)
def mar(m,d=1.6): u=np.arange(int(d*sr))/sr; f=hz(m); return (np.sin(2*np.pi*f*u)*np.exp(-u*3.6)+.35*np.sin(2*np.pi*f*3.93*u)*np.exp(-u*13)+.12*np.sin(2*np.pi*f*9.2*u)*np.exp(-u*32))*np.clip(u/.003,0,1)
nada=[(.35,76,.8),(.70,79,.6),(T1,83,.7),(1.42,79,.5),(T2,81,.7),(2.15,76,.5),(T3,83,.7),(2.85,79,.5),(3.45,72,.6),(3.76,76,.75),(4.2,72,.45),(4.58,79,.75),(5.0,76,.45),(5.40,84,.85),(5.75,79,.5),(6.05,88,.55),(6.4,83,.45)]
for a,m,g in nada:
    for q,(dt,gg) in enumerate(((0,1),(.36,.28),(.72,.11))):
        if a+dt<DIAM-.05: x=mar(m); k=min(len(x),int((DIAM+.12-a-dt)*sr)); x=x[:k]*np.clip((k-np.arange(k))/(.12*sr),0,1); taruh(x,a+dt,g*.060*gg,(-.6,.6,-.3)[q])
for a,m,g in((BALIK+.45,57,.6),(23.9,60,.45),(C7+.15,55,.6),(26.55,58,.5),(27.5,62,.4),(C8+.02,53,.6),(C9+.05,57,.75),(30.55,64,.55),(31.0,71,.5)): taruh(mar(m,2.2),a,g*.060,-.2); a+.4<D and taruh(mar(m),a+.4,g*.015,.5)
def gores(a,b,jarak,ku,lo=1800,hi=5200): L[:]+=(bp(der(),lo,hi)*sum(np.exp(-((t-c)/.060)**2) for c in np.arange(a+.04,b,jarak))*ku)[:,None]
gores(T1+.1,C1,.21,.016); gores(3.42,4.22,.115,.050); gores(4.38,5.02,.092,.050); gores(5.18,6.02,.105,.050)   # pensil mengikuti danau, rumah, gunung
taruh(desir(.34,300,2600),6.12,.10,-.4); taruh(desir(.34,350,3000),6.56,.13,-.2); taruh(tuk(210,30,.2)+.5*tuk(520,45,.2),6.90,.13); taruh(bising(.10,400,2600,45),6.90,.10)   # pensil kembali ke punggung
# ---------- garis merah
p=np.interp(t,np.arange(int(D*30))/30,json.load(open('gerak.json'))); v=np.clip(np.gradient(p,1/sr),0,1); v=np.convolve(v,np.ones(3000)/3000,'same'); v=v/v.max()
up=ss(7.45,9.5)*(.55+.45*ss(9.,HENTI))*(1-ss(HENTI-.02,HENTI+.05)); f=np.interp(t,[7.4,HENTI],[1,1.12])
for c in(0,1): ph=2*np.pi*np.cumsum(55*f)/sr; L[:,c]+=(np.sin(ph)*.052+np.sin(ph*1.0595+c)*.040+np.sin(ph*2.003+c*.5)*.017+np.sin(ph*3.18)*.006)*up*(1+.22*np.sin(2*np.pi*t*(1.6+1.1*ss(9,16)*0)))   # dengung dua nada yang beradu
ph=2*np.pi*np.cumsum(196*2**(p*1.0)*(1+.006*np.sin(2*np.pi*5.3*t)))/sr; k=ss(8.6,9.8)*(1-ss(HENTI-.02,HENTI+.04)); L+=((np.sin(ph)+.4*np.sin(2*ph)+.25*np.sin(3*ph))*.0085*(.4+.6*p)*k)[:,None]   # nada yang naik bersama garisnya
w=bp(der(),700,3400)*(v**.6)*.050*(1+.5*np.sin(2*np.pi*t*11.3)*np.sin(2*np.pi*t*7.1)); cr=np.zeros(n); q=r.integers(int(8.7*sr),int(HENTI*sr),700); cr[q]=r.uniform(-1,1,700); w+=bp(cr,1500,7000)*.55*(v**.5); L+=np.c_[w,np.roll(w,260)]   # goresan garis
def gong(f0,f1,c,d): u=np.arange(int(d*sr))/sr; return np.sin(2*np.pi*(f0*u-f1*u**2))*np.exp(-u*c)*np.clip(u/.004,0,1)
taruh(gong(58,6,2.6,1.6),8.30,.20); taruh(bising(.5,250,1500,7,.05),8.28,.05)   # titik merah muncul
taruh(desir(.26,400,2600),13.20,.13,-.3); taruh(tuk(92,16,.3),13.52,.26,-.3); taruh(bising(.2,300,2200,26),13.52,.10,-.3); [taruh(mar(m,.9),13.22,.030,-.2) for m in(70,71)]   # Semeru mundur kaget
taruh(gong(52,4.5,1.7,2.4),HENTI,.36); taruh(bising(.5,120,900,9),HENTI,.22); [taruh(mar(m,2.2),HENTI,.026,q) for m,q in((57,-.4),(58,.4),(64,0))]   # garis berhenti
for i in range(4):   # detak, bareng denyut garisnya
    a=HENTI+(.25+i)/1.12
    if a<C6+1.6 and i: taruh(tuk(54,13,.4),a-.05,.24); taruh(tuk(47,15,.4),a+.17,.15)
s=ss(HENTI,HENTI+.8)*(1-ss(21.4,22.2)); L+=((np.sin(2*np.pi*55*t)*.024+np.sin(2*np.pi*58.3*t)*.014)*s)[:,None]
taruh(tuk(176,20,.3)+.5*tuk(330,30,.3),NISAN+.02,.11); taruh(bising(.35,600,2800,11,.02),NISAN,.045)   # nisan muncul
taruh(desir(.36,260,2200),BALIK-.18,.17); taruh(bising(.35,250,1300,10,.03),BALIK+.05,.07)   # membalik badan
def derit(d,f0,f1): u=np.arange(int(d*sr))/sr; f=f0+(f1-f0)*u/d+14*np.sin(u*41); x=np.sign(np.sin(2*np.pi*np.cumsum(f)/sr))*.35+np.sin(2*np.pi*np.cumsum(f)/sr); return bp(x,380,2600)*np.sin(np.pi*u/d)**2*(.6+.4*np.sin(2*np.pi*23*u))
taruh(derit(.62,560,470),27.0,.016,-.7); taruh(derit(.75,610,500),30.05,.013,-.7)   # papan berderit
for a,g in((28.98,.9),(29.45,1.),(29.88,.7)): taruh(bising(.17,160,1500,24,.01),a,.17*g,.35); taruh(tuk(74,24,.2),a,.13*g,.3)   # langkah bot di tanah basah
h=ss(28.6,31.0)*(1-ss(31.4,32.)); L+=((np.sin(2*np.pi*49*t)*.016+np.sin(2*np.pi*98.6*t)*.006+bp(der(),60,170)*.018)*(1+.35*np.sin(2*np.pi*7.3*t))*h)[:,None]   # dengung jauh dari balik kabut, belum dijelaskan
en=np.convolve(np.abs(N),np.ones(8820)/8820,'same'); dk=1-.42*np.clip(en/.03,0,1); L*=(dk*np.clip(t/.45,0,1)*np.clip((D-t)/.75,0,1))[:,None]; sf.write('latar.wav',L,sr); print('puncak latar',np.abs(L).max()); [print(o) for o in O]
