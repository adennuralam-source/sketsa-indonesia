"""Suara adegan 10: narasi sesuai waktu gambar, musik warung jenaka (marimba dan kendang), langkah kaki, wajan, dan bunyi benda. Pakai (dari folder suara): python3 bunyi10.py   Hasil: narasi.wav, latar.wav, waktu.json"""
import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt
sr=44100; D=32.5; n=int(D*sr); t=np.arange(n)/sr; r=np.random.default_rng(10); L=np.zeros((n,2))
C1,C2,C3,C4,C5,C6,C7,C8,C9,C10=3.90,5.75,8.50,10.30,12.80,14.92,18.45,22.0,25.35,27.72; BEKU,GIGIT=3.0,2.2; ZA=(3.90,4.45,5.0); KARTU=(5.92,6.80,7.72); DK=((11.05,12.05),(13.25,14.30),(15.52,16.65)); BEKAS=17.28; ANGKAT,NASI=18.95,20.78; TOK=24.12; BON,HARGA,CURI=28.15,29.75,30.45   # sama dengan adegan10.py
AMBIL=[('0','Di dalam ada tiga pelanggan.',1.0),('1','Mereka melihat alisnya.',4.02),('2','Alis itu memang begitu dari lahir, tapi mereka nggak tahu.',5.95),('3','Yang pertama menyerahkan dompet.',10.5),('v4_0','Yang kedua menyerahkan jam.',12.97),('5','Yang ketiga menyerahkan gorengan, sudah digigit.',15.1),('6','Semeru bilang, saya cuma mau pesan nasi.',18.62),('7','Lalu ada centong mendarat di topinya.',22.17),('v8_1','Yang pegang namanya Bu Tum.',25.5),('9','Pintu itu, katanya, tiga puluh lima ribu.',27.88)]
N=np.zeros(n); O=[]
for f,k,m in AMBIL:
    x,s0=sf.read(f'baru/{f}.wav'); assert s0==sr; x=x/np.sqrt((x[abs(x)>.02]**2).mean())*.09; q=int(.012*sr); x[:q]*=np.linspace(0,1,q); x[-q:]*=np.linspace(1,0,q); p=int((m-.02)*sr); N[p:p+len(x)]+=x; O.append([k,m,round(m-.02+len(x)/sr,2)])
for a,b in zip(O,O[1:]): assert a[2]<b[1],(a,b)
sf.write('narasi.wav',N,sr); json.dump(O,open('waktu.json','w'),ensure_ascii=False,indent=1)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x); ss=lambda a,b,x=t:np.clip((x-a)/(b-a),0,1); U=lambda d:np.arange(int(d*sr))/sr; hz=lambda m:440*2**((m-69)/12)
def taruh(x,at,g=1,pan=0):
    i=int(at*sr); m=min(len(x),n-i)
    if m>0: L[i:i+m,0]+=x[:m]*g*(1-pan*.5); L[i:i+m,1]+=x[:m]*g*(1+pan*.5)
def bising(d,a,b,c,ms=.002): u=U(d); return bp(r.normal(size=len(u)),a,b)*np.exp(-u*c)*np.clip(u/ms,0,1)
def jml(*x):
    m=max(map(len,x)); return sum(np.pad(q,(0,m-len(q))) for q in x)
def desir(d,a,b,puncak=.5): u=np.linspace(0,1,int(d*sr)); return bp(r.normal(size=len(u)),a,b)*np.where(u<puncak,u/puncak,(1-u)/(1-puncak))**1.4
tuk=lambda f,c=26,d=.3:np.sin(2*np.pi*f*U(d))*np.exp(-U(d)*c)*np.clip(U(d)/.002,0,1)
# ---- suasana: angin sore dari pintu yang bolong, wajan mendesis pelan, jangkrik jauh
kartu=ss(C2-.04,C2+.04)*(1-ss(C3-.04,C3+.04)); dlm=1-.85*kartu-.5*ss(C1-.04,C1+.04)*(1-ss(C2-.04,C2+.04))
for c in(0,1):
    w=r.normal(size=n); L[:,c]+=(bp(w,170,650)*(.014+.007*np.sin(t*.7+c))+bp(w,2600,8000)*(.0045+.0016*np.sin(t*1.9+c*2)))*dlm
cr=np.zeros(n); k=r.integers(0,n,900); cr[k]=r.uniform(-1,1,900); L+=(bp(cr,2200,8000)*.20*dlm)[:,None]
for f,p,s in((4300,-.6,0),(4750,.6,.37)): e=(np.sin(2*np.pi*(t+s)*1.35)>.25)*(.5+.5*np.sin(2*np.pi*t*31)); e=np.convolve(e,np.ones(300)/300,'same'); x=np.sin(2*np.pi*f*t)*e*.0018*dlm; L[:,0]+=x*(1-p*.5); L[:,1]+=x*(1+p*.5)
# ---- alat musik
def mar(m,d=1.2): u=U(d); f=hz(m); return (np.sin(2*np.pi*f*u)*np.exp(-u*(4.6+f/500))+.35*np.sin(2*np.pi*f*3.93*u)*np.exp(-u*15)+.12*np.sin(2*np.pi*f*9.2*u)*np.exp(-u*36))*np.clip(u/.003,0,1)
def dung(f=92,d=.42): u=U(d); return np.sin(2*np.pi*np.cumsum(f*(1+.55*np.exp(-u*30)))/sr)*np.exp(-u*9)*np.clip(u/.002,0,1)+bising(d,200,900,60)*.12
def tung(f=205): u=U(.25); return np.sin(2*np.pi*np.cumsum(f*(1+.10*np.exp(-u*40)))/sr)*np.exp(-u*17)*np.clip(u/.002,0,1)+.35*np.sin(2*np.pi*f*1.6*u)*np.exp(-u*26)
def tak(): return bising(.12,900,4200,48)*.55+tuk(430,45,.12)*.5
def ket(): return bising(.06,1800,6000,90)*.42
KD=dict(D=(dung,.150,-.12),T=(tung,.085,.18),K=(tak,.090,.25),k=(ket,.070,.3),P=(lambda:tung(270),.06,.25))
def kendang(a,pola,sel=.25,ku=1.,sampai=99):
    for i,c in enumerate(pola):
        q=a+i*sel+(.018 if i%2 else 0)
        if c!='.' and q<sampai: fn,g,p=KD[c]; taruh(fn(),q,g*ku*r.uniform(.9,1.08),p)
def lagu(nada,ku=.052,gema=1):
    for a,m,g in nada:
        for q,(dt,gg) in enumerate(((0,1),(.25,.16*gema),(.5,.05*gema))): taruh(mar(m),a+dt,g*ku*gg,(-.35,.45,-.3)[q])
S=.25   # setengah ketuk, sama dengan langkah kaki Semeru tiap .5 detik
# A. warung yang ramai: lagu jenaka, lalu berhenti mendadak
lagu([(i*S+(.02 if i%2 else 0),m,.8 if i%4==0 else .55) for i,m in enumerate((60,67,64,67,62,69,65,69,64,72,67,71)) if i*S<BEKU-.1]); lagu([(i*2*S,m,.85) for i,m in enumerate((48,43,50,45,48,43))])
kendang(0,'D.kTD.TkDTk.',S,1.,BEKU-.05)
lagu([(BEKU+.02,46,1.0),(BEKU+.02,47,.8)],gema=0); taruh(np.sin(2*np.pi*np.cumsum(np.linspace(620,130,int(.26*sr)))/sr)*np.linspace(1,.2,int(.26*sr)),BEKU,.040,.1)   # lagunya melorot dan mati
u=U(.55); taruh(np.sin(2*np.pi*(410*u+25*np.sin(2*np.pi*6*u)))*np.sin(np.pi*u/.55)**2*.35,3.32,.05,.5)   # derit pintu di punggung
# B. tiga hentakan ke alisnya
for i,a in enumerate(ZA): taruh(dung((70,64,56)[i],.9),a,.34+.05*i); lagu([(a,(41,40,38)[i],1.4),(a,(47,46,44)[i],.9)],gema=0); taruh(desir(.20,400,2600,.85),a-.17,.05)
u=U(1.0); taruh(np.sin(2*np.pi*hz(38)*u)*np.exp(-u*2.)*.6+np.sin(2*np.pi*hz(41)*u)*np.exp(-u*2.)*.3,ZA[2]+.02,.07)
[lagu([(a,86,.35)],gema=0) for a in(5.42,5.58)]   # kedip
# C. tiga kartu
for i,(a,ch) in enumerate(zip(KARTU,((55,62,67),(57,64,69),(60,67,72,76)))): taruh(desir(.18,700,3600,.8),a-.16,.055,(.4,0,-.4)[i]); taruh(jml(bising(.10,300,2600,45),.5*tuk(150,30,.15)),a,.13,(.4,0,-.4)[i]); lagu([(a+.02+j*.035,m,.75) for j,m in enumerate(ch)]+[(a+.13,ch[-1]+12,.5),(a+.24,ch[-1]+11,.45)]); taruh(tung(240+40*i),a+.13,.06,(.4,0,-.4)[i])
lagu([(6.35,55,.4),(7.25,57,.4),(8.18,72,.45),(8.30,79,.45)])
# D. beku: gigi gemeretak, menelan ludah
g_=ss(C3+.02,C3+.15)*(1-ss(C4-.1,C4))
for a in np.arange(C3+.05,C4-.25,.062): taruh(jml(tuk(1500+r.uniform(-250,250),95,.05),ket()),a+r.uniform(-.008,.008),.016,r.uniform(-.6,.4))
lagu([(8.52,44,.8),(9.0,45,.4),(9.5,44,.4),(9.98,45,.45)],gema=0)
def glek(): u=U(.16); return np.sin(2*np.pi*np.cumsum(np.interp(u,(0,.06,.16),(210,150,330)))/sr)*np.sin(np.pi*u/.16)
taruh(glek(),9.22,.085,-.4); taruh(glek()*.8,9.98+.06,.07,.2); [taruh(desir(.12,900,4200,.5),a,.035,p) for a,p in((9.42,.3),(9.52,0),(9.84,.3))]   # menoleh cepat
# E. mengendap-endap: tiga penyerahan
for a0,a1,tr in((C4+.05,C5,0),(C5+.05,C6,2),(C6+.03,C7-.2,4)):
    q=a0; i=0
    while q<a1-.12: lagu([(q,(45,52,48,51,45,52,47,46)[i%8]+tr,.62 if i%2==0 else .42)],gema=.5); q+=S; i+=1
    kendang(a0,'D..k.T.kD..k.T.k'[:int((a1-a0)/S)],S,.55)
for t0,tj in DK: taruh(desir(.34,350,1700,.6),t0,.045,-.2)
j_=lambda a,ku=1:[taruh(np.sin(2*np.pi*f*U(.35))*np.exp(-U(.35)*c),a+d,.013*ku*g,.1) for d,f,c,g in((0,4200,16,1),(.03,5300,20,.8),(.07,4700,18,.9),(.12,6100,22,.6))]
a=DK[0][1]+.17; taruh(jml(bising(.10,250,1800,40),tuk(170,34,.16)),a,.17,.1); j_(a+.02,1.3); lagu([(a,64,.6),(a+.09,69,.5)])
a=DK[1][1]+.17; taruh(jml(tuk(900,60,.1),bising(.06,900,5000,70)),a,.11,.1); lagu([(a,66,.6),(a+.09,71,.5)]); [taruh(tuk(2300 if k%2 else 1900,120,.05),a+.14+k*.17,.030,.15) for k in range(3)]   # detak jam
a=DK[2][1]+.17; taruh(jml(bising(.09,250,1500,46),tuk(200,40,.12)),a,.15,.1); lagu([(a,68,.6),(a+.09,73,.5)])
def kriuk(d=.16): x=np.zeros(int(d*sr)); k=r.integers(0,len(x),34); x[k]=r.uniform(-1,1,34); return bp(x,1300,7000)*np.exp(-U(d)*9)
taruh(kriuk(),GIGIT,.85,-.4); taruh(kriuk(.1),GIGIT+.24,.4,-.4); taruh(kriuk(.1),GIGIT+.46,.35,-.4)
lagu([(BEKAS,72,.55),(BEKAS+.10,71,.5),(BEKAS+.20,70,.5),(BEKAS+.34,65,.65)]); taruh(kriuk(.13),BEKAS+.02,.6,.1); taruh(glek(),18.12,.06,-.4)
# F. pesan nasi
taruh(desir(.26,500,2400,.7),ANGKAT,.045,.2); lagu([(ANGKAT+.30,84,.6)]); q=C7+.05; i=0
while q<C8-.1: lagu([(q,(48,55,52,55)[i%4],1.0 if i%2==0 else .7)],gema=.6); q+=.5; i+=1
kendang(C7+.05,'D...T...D...T.',S,.75,C8-.1); lagu([(21.62,64,.6),(21.87,67,.5)])
u=U(.12); taruh(np.sin(2*np.pi*(380*u+3200*u**2))*np.sin(np.pi*u/.12),NASI,.085,.4); lagu([(NASI+.05+k*.07,m,.42) for k,m in enumerate((76,79,84,88))])
# G. centong
for k,a in enumerate(np.arange(22.55,TOK-.18,.105)): taruh(tung(150+k*7),a,.028+.0042*k,-.2)   # kendang makin cepat
taruh(desir(.6,300,1500,.7),22.55,.045,-.6); taruh(desir(.16,600,5200,.85),TOK-.13,.15,-.3)
taruh(jml(tuk(820,34,.25),.8*tuk(1340,42,.2),.7*tuk(410,24,.3)),TOK,.30,-.1); taruh(bising(.10,700,5200,55),TOK,.26,-.1); taruh(dung(80,.5),TOK,.26)
u=U(.75); taruh(np.sin(2*np.pi*np.cumsum(230+95*np.sin(2*np.pi*(15*u-5*u**2)))/sr)*np.exp(-u*5.5),TOK+.03,.075,.1)   # per memantul
for j in range(3): taruh(jml(tuk((700,900,300)[j],50,.12),bising(.05,400,2600,70)),TOK+.34+.10*j,.055,-.4)   # barang mendarat lagi
for k in range(7): u=U(.075); taruh(np.sin(2*np.pi*(2600+350*(k%3))*u+6*np.sin(2*np.pi*26*u))*np.sin(np.pi*u/.075)**2,TOK+.40+k*.17,.018*(1-k/10),.5*(-1)**k)   # burung kecil berputar
lagu([(24.98,50,.8),(25.12,49,.7),(25.26,48,.9)],gema=.6)   # nada turun: gawat
# H. Bu Tum
taruh(desir(.9,250,1400,.5),C9,.05,-.2); lagu([(a,m,g) for a,m,g in((25.52,43,1.),(25.77,43,.5),(26.02,46,.9),(26.27,48,.6),(26.52,43,1.),(26.77,50,.6),(27.02,48,.7),(27.27,43,.9))]); lagu([(26.52,67,.5),(26.77,70,.45),(27.02,72,.5),(27.40,67,.5)])
kendang(25.52,'D.TkD.Tk',S,.85)
# I. bon, lagu warungnya kembali
taruh(desir(.22,1500,7000,.4),BON,.07,-.1); taruh(desir(.16,1800,8000,.6),HARGA-.08,.09,0)
for d,f,c,g in((0,2093,5,1.),(.0,3136,6,.7),(.09,2637,5,1.),(.09,4186,7,.6)): taruh(np.sin(2*np.pi*f*U(.7))*np.exp(-U(.7)*c),HARGA+.06+d,.030*g,.1)   # kring mesin kasir
taruh(jml(tuk(120,18,.3),bising(.08,500,3000,50)),HARGA+.06,.16); q0=27.77
lagu([(q0+i*S+(.02 if i%2 else 0),m,.7 if i%4==0 else .48) for i,m in enumerate((60,67,64,67,62,69,65,69,64,72,67,71,65,69,67,72)) if q0+i*S<31.72]); lagu([(q0+i*2*S,m,.75) for i,m in enumerate((48,43,50,45,48,43,50,45))]); kendang(q0,'D.kTD.TkDTk.D.Tk',S,.85,31.7)
taruh(desir(.20,500,2600,.6),CURI,.05,-.2); taruh(kriuk(.09),CURI+.55,.55,0); taruh(desir(.20,500,2600,.4),CURI+.9,.045,-.2); taruh(kriuk(.14),31.62,.7,-.2)
lagu([(31.80,48,.9),(31.80,60,.8),(31.80,64,.7),(31.80,67,.7),(31.80,72,.8)]); taruh(dung(),31.80,.17); taruh(tak(),31.80,.07,.2)
# langkah kaki: berat, papan berderit
for a in np.arange(0,2.9,.5): e=1. if a<1.6 else .62; taruh(dung(58,.5),a+.01,.30*e,.35 if a<1.4 else .7); taruh(bising(.10,180,1100,38),a+.01,.13*e,.4); [taruh(tuk(2100+300*j,55,.09),a+.05+.02*j,.010*e,-.2+.3*j) for j in range(3)]   # gelas bergetar
en=np.convolve(np.abs(N),np.ones(8820)/8820,'same'); dk=1-.42*np.clip(en/.03,0,1); L*=(dk*np.clip(t/.4,0,1)*np.clip((D-t)/.5,0,1))[:,None]; sf.write('latar.wav',L,sr); print('puncak latar',np.abs(L).max()); [print(o) for o in O]
