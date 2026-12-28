"""Suara adegan 3: narasi sesuai waktu gambar, marimba, bantalan nada, angin, burung, air danau, bunyi benda, dan motif panggilan Ibu.
Pakai (dari folder berisi ambil/): python3 bunyi3.py   Hasil: narasi.wav, latar.wav, waktu.json, panggilan-ibu.wav (dipakai lagi di adegan 16)"""
import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt
sr=44100; D=32.; n=int(D*sr); t=np.arange(n)/sr; r=np.random.default_rng(5); L=np.zeros((n,2))
C1,C2,C3,C4,C5,C6,C7=3.75,7.3,11.65,14.55,17.55,20.8,25.85; JT,AK,TP=4.02,4.98,6.32; J0,JP,JN,JS=7.62,.545,6,10.90; PG=((12.05,.95),(13.25,1.15)); DG,LR=15.72,16.62; KT=20.02; GR1,GR2=20.95,22.62; BALIK=((22.90,.46),(24.12,.42),(25.00,.38)); BL,AM,PL,LU=27.78,28.22,28.62,29.25   # sama dengan adegan3.py
BARIS=["Ibunya menganyam topi dari jerami panen.","Kebesaran.","Katanya, nanti juga muat.","Bapaknya menjahit sepotong kain merah putih di topi itu.","Tiap sore, ibunya memanggil makan.","Suaranya sampai ke seberang danau.","Adiknya empat tahun, belum bisa menulis.","Jadi buku gambar Semeru yang kena, penuh garis kusut di tiap halaman.","Semeru pura-pura marah.","Tapi nggak ada satu halaman pun yang dia buang."]
PILIH=[1,4,1,1,4,3,3,2,2,2]; MULAI=[.80,4.4,5.6,7.6,12.0,14.8,17.85,20.95,26.15,28.2]
N=np.zeros(n); O=[]
for i,(j,m) in enumerate(zip(PILIH,MULAI)):
    x,s0=sf.read(f'ambil/{i}_{j}.wav'); assert s0==sr; x=x/np.sqrt((x[abs(x)>.02]**2).mean())*.09; q=int(.012*sr); x[:q]*=np.linspace(0,1,q); x[-q:]*=np.linspace(1,0,q); p=int((m-.02)*sr); N[p:p+len(x)]+=x; O.append([BARIS[i],m,round(m-.02+len(x)/sr,2)])
for a,b in zip(O,O[1:]): assert a[2]<b[1],(a,b)
sf.write('narasi.wav',N,sr); json.dump(O,open('waktu.json','w'),ensure_ascii=False,indent=1)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x); ss=lambda a,b,x=t:np.clip((x-a)/(b-a),0,1); lp=lambda x,a:sosfilt(butter(2,a,'low',fs=sr,output='sos'),x)
def taruh(x,at,g=1,pan=0,K=None): K=L if K is None else K; i=int(at*sr); m=min(len(x),len(K)-i); K[i:i+m,0]+=x[:m]*g*(1-pan*.5); K[i:i+m,1]+=x[:m]*g*(1+pan*.5)
U=lambda d:np.arange(int(d*sr))/sr
# angin sore, daun, dan air danau
dan=ss(C4-.15,C4+.15)*(1-ss(C5-.15,C5+.15)); teras=1-.35*(ss(C6-.1,C6+.1)*(1-ss(C7-.1,C7+.1)))
for c in(0,1):
    w=r.normal(size=n); L[:,c]+=(bp(w,180,700)*(.022+.012*np.sin(t*.7+c))+bp(w,1500,5200)*.0045*(1+.6*np.sin(t*.9+c)))*teras; L[:,c]+=bp(r.normal(size=n),350,1100)*.020*dan*(1+.8*np.sin(t*2.1+c*2))
def kicau(f,pj=3):
    o=np.zeros(int(.6*sr))
    for i in range(pj): u=U(.07); x=np.sin(2*np.pi*(f*u+(2600*(1 if i%2 else -1))*u**2*2))*np.sin(np.pi*u/.07)**2; j=int(i*.115*sr); o[j:j+len(x)]+=x
    return o
for a,f,p in((.45,3400,-.7),(3.0,3800,.6),(7.35,3500,.7),(9.7,3900,-.6),(11.75,3600,.5),(14.7,3700,-.5),(17.7,3500,.7),(26.9,3800,.6),(30.6,3500,-.6)): taruh(kicau(f,r.integers(2,5)),a,.016,p)
for k in range(16): taruh(bp(r.normal(size=int(.07*sr)),700,3200)*np.sin(np.pi*U(.07)/.07)**2,15.02+k*.085+.02*r.random(),.045*(1-k/20),-.6+k*.06)   # kepak burung dari danau
[taruh(kicau(3100+300*k,2),15.05+.28*k,.014,-.4+.3*k) for k in range(4)]
# bantalan nada
hz=lambda m:440*2**((m-69)/12)
ak=[(0,[57,60,64,71],0),(1.95,[53,60,64,69],JT),(AK,[60,64,67,72],0),(6.0,[55,62,65,71],0),(C2,[53,60,65,69],0),(9.3,[55,62,67,71],0),(JS,[60,64,67,74],0),(12.95,[57,60,64,71],0),(C4,[53,60,64,67,72],0),(16.3,[55,60,64,69],0),(C5,[60,64,67,72],0),(19.0,[57,60,64,69],KT),(C6,[53,60,65,69],0),(22.9,[55,62,65,71],0),(24.6,[57,60,64,69],0),(C7,[52,59,64],BL),(28.4,[53,60,64,69],0),(LU+.1,[55,62,65,69],0),(30.25,[60,64,67,71,76],0)]
for i,(a,ch,henti) in enumerate(ak):   # henti: bantalan diam di detik itu
    b=henti or (ak[i+1][0] if i+1<len(ak) else D); ek=.12 if henti else 1.1; m=int((b-a+ek)*sr); u=np.arange(m)/sr; e=np.clip(u/.8,0,1)*np.clip((b-a+ek-u)/ek,0,1)
    for k,nt in enumerate(ch):
        for d in(-.07,.07): taruh(sum(np.sin(2*np.pi*hz(nt+d)*h*u+k)/h**2.1 for h in(1,2,3,4))*e*.0145,a,1,d*8)
def mar(m,d=1.5): u=U(d); f=hz(m); return (np.sin(2*np.pi*f*u)*np.exp(-u*4)+.35*np.sin(2*np.pi*f*3.93*u)*np.exp(-u*14)+.12*np.sin(2*np.pi*f*9.2*u)*np.exp(-u*34))*np.clip(u/.003,0,1)
nada=[(.25,76,.7),(.75,72,.6),(1.2,79,.6),(1.75,76,.6),(2.2,72,.5),(2.7,81,.7),(3.2,79,.5),(3.6,84,.5)]
nada+=[(AK+i*.13,m,.7) for i,m in enumerate((72,76,79,84))]+[(5.75,79,.4),(6.0,77,.45)]+[(TP+.08,48,1.),(TP+.30,55,.7),(6.85,79,.55),(7.05,84,.55)]
for i in range(JN): nada+=[(J0+i*JP,(77,81,79,83,81,84)[i],.62),(J0+(i+.5)*JP,(69,72,71,74,72,76)[i],.36)]   # satu nada tiap tusukan
nada+=[(JS+i*.09,m,.85) for i,m in enumerate((72,76,79,84,88))]+[(11.75,79,.35)]
nada+=[(13.0,64,.4),(14.35,67,.4)]+[(C4+.1,72,.5),(15.1,76,.4),(DG,84,.7),(DG+.14,88,.6),(16.1,81,.4)]+[(LR+i*.121,m,.5) for i,m in enumerate((72,74,76,79,81,84,86,88))]
q=C5+.1; pola=(72,79,76,79,74,81,76,79); i=0
while q<KT-.1: nada.append((q,pola[i%8]-(3 if q>19 else 0),.46 if i%4==0 else .30)); q+=.24; i+=1
nada+=[(KT,83,.7),(KT+.06,82,.6),(KT+.42,59,.6)]
pola=(65,72,69,75,67,74,70,72); i=0; q=C6+.15   # sedikit miring, ikut coretan yang kusut
while q<GR2: nada.append((q,pola[i%8],.42 if i%2==0 else .30)); q+=.21; i+=1
for (a,l),(m1,m2) in zip(BALIK,((79,74),(77,72),(76,69))): nada+=[(a+l*.55,m1,.6),(a+l*.55+.16,m2,.5)]
nada+=[(23.75,67,.35),(24.85,65,.35),(25.55,64,.35)]
nada+=[(26.0,40,1.2),(26.22,39,1.1),(26.5,40,1.),(26.95,47,.5),(27.2,46,.5),(27.45,40,.9),(BL+.02,52,.9),(BL+.13,45,.9)]   # pura-pura marah
nada+=[(AM+.02,64,.4),(PL+.02,69,.55),(29.0,72,.4)]+[(LU+.05+i*.21,m,.55) for i,m in enumerate((74,77,81,84))]+[(30.25,72,.8),(30.25,79,.6),(30.42,84,.7),(30.62,88,.6),(31.05,91,.35)]
for a,m,g in nada:
    for q,(dt,gg) in enumerate(((0,1),(.36,.22),(.72,.08))):
        if a+dt<D: taruh(mar(m),a+dt,g*.052*gg,(-.5,.5,-.3)[q])
# ---- bunyi benda
tuk=lambda f,c=26:(lambda u:np.sin(2*np.pi*f*u)*np.exp(-u*c)*np.clip(u/.002,0,1))(U(.25))
def desir(d,a,b,puncak=.5): u=np.linspace(0,1,int(d*sr)); return bp(r.normal(size=len(u)),a,b)*np.where(u<puncak,u/puncak,(1-u)/(1-puncak))**1.4
def kretek(d,m=60,a=2200,b=8500): x=np.zeros(int(d*sr)); k=r.integers(0,len(x),m); x[k]=r.uniform(-1,1,m); return bp(x,a,b)*np.sin(np.pi*np.linspace(0,1,len(x)))**.6   # jerami bergesek
for k in range(4): a=k*1.18; [taruh(desir(.34,1500,6000),a+q,.026,-.35) for q in(.10,.68) if a+q<C1-.2]; taruh(kretek(.40),a+.10,.55,-.35)
[taruh(kretek(.16,40),a,.9,-.3) for a in(.75,1.75,2.7)]
x=np.sin(2*np.pi*np.cumsum(np.linspace(760,240,int(.17*sr)))/sr)*np.linspace(.2,1,int(.17*sr))**2; taruh(x,JT,.045,.2); taruh(desir(.20,600,3000,.9),JT,.10,.2)   # topi jatuh
taruh(tuk(88,16),JT+.17,.24,.15); taruh(kretek(.34,110),JT+.15,1.2,.2); taruh(tuk(176,30),JT+.17,.08,.15)
taruh(desir(.26,900,4200,.4),AK,.085,.2); u=U(.24); taruh(np.sin(2*np.pi*(330*u+900*u**2))*np.sin(np.pi*u/.24)**.8,AK,.030,.2)   # topi diangkat
taruh(tuk(104,18),TP+.09,.20,.15); taruh(kretek(.28,90),TP+.08,1.0,.2)   # ditepuk Ibu
for i in range(JN):   # tusukan jarum, lalu benang ditarik
    a=J0+i*JP; taruh(tuk(1350,70)+.5*tuk(2700,90),a+.12,.030,-.15); u=np.linspace(0,1,int(.24*sr)); taruh(bp(r.normal(size=len(u)),1800+260*i,4600+300*i)*np.sin(np.pi*u)**1.5,a+.22,.034,-.1)
for f,g,d in((88,.5,0),(91,.4,.07),(96,.4,.15)): u=U(1.4); taruh(np.sin(2*np.pi*hz(f)*u)*np.exp(-u*5)*np.clip(u/.002,0,1),JS+.02+d,.030*g*2,.2)
[taruh(tuk(120,24),JS+.40*k+.38,.07,.45) for k in(0,1)]   # Semeru lompat-lompat
for k in range(1,22):   # lari di rumput
    c=LR+k*np.pi/13
    if c<C4+3.0-.05: taruh(desir(.10,700,3600,.2),c,.075*(1-.02*k),.3-.05*k); taruh(tuk(115,34),c,.045,.3-.05*k)
taruh(tuk(620,30),DG,.035,.4); u=U(.20); taruh(np.sin(2*np.pi*(420*u+1300*u**2))*np.sin(np.pi*u/.20)**.8,DG+.02,.035,.4)
def gores(a,b,jarak=.13,ku=.040,pan=0.): g=sum(np.exp(-((t-c)/.050)**2)*(.7+.6*r.random()) for c in np.arange(a+.03,b,jarak)); x=bp(r.normal(size=n),1700,5600)*g*ku; L[:,0]+=x*(1-pan*.5); L[:,1]+=x*(1+pan*.5)
gores(C5,19.02,.21,.030,-.2); gores(19.5,KT+.2,.21,.030,-.2); gores(GR1,GR2,.115,.046,.2); gores(.0,.7,.24,.014,.4); gores(1.5,2.55,.24,.014,.4); gores(C4,DG,.24,.012,.4)
[taruh(tuk(132,26)+.3*tuk(300,50),18.75+k*np.pi/11+.05,.075,.6-.16*k) for k in range(3)]; u=U(.34); taruh(np.sin(2*np.pi*(300*u+760*u**2))*np.sin(np.pi*u/.34)**.7,KT,.050,.3)   # datang, lalu kaget
for a,l in BALIK: taruh(desir(l+.10,900,6500,.55),a-.02,.115,-.1); taruh(desir(.09,300,1800,.2),a+l-.02,.12,-.3)   # halaman dibalik
taruh(desir(.20,300,1500,.25),BL,.10,.2); taruh(desir(.18,700,4200,.5),AM+.02,.06,.15); taruh(tuk(140,22),PL,.10,.15); taruh(desir(.22,500,2600,.3),PL-.03,.06,.15)   # "hmph", ambil buku, peluk
# ---- motif panggilan Ibu: dua nada naik seperti suling bambu, tanpa kata
def suling(m0,m1,d,lekuk=0.): u=U(d); w=np.clip(u/.06,0,1); f=hz(m0+(m1-m0)*(1-(1-w)**2))*2**((lekuk*np.clip((u-d*.72)/(d*.28),0,1)**1.5+.16*np.sin(2*np.pi*5.4*u)*np.clip((u-.16)/.2,0,1))/12); p=2*np.pi*np.cumsum(f)/sr; e=np.clip(u/.045,0,1)*np.clip((d-u)/.13,0,1); return ((np.sin(p)+.22*np.sin(2*p+.4)+.09*np.sin(3*p))*e+bp(r.normal(size=len(u)),900,4200)*e*.10)*(1-.25*u/d)
def panggil(l): x=np.zeros(int((l+.35)*sr)); a=suling(66,67,l*.36); b=suling(70,72,l*.56,-1.2); i,j=int(l*.08*sr),int(l*.48*sr); x[i:i+len(a)]+=a*.85; x[j:j+len(b)]+=b; return x
def gema(x,jeda=.31,k=.42,m=5,dk=2600): o=np.zeros(len(x)+int(jeda*m*sr)); y=x.copy(); [o.__setitem__(slice(int(i*jeda*sr),int(i*jeda*sr)+len(y)),o[int(i*jeda*sr):int(i*jeda*sr)+len(y)]+(y if i==0 else lp(y,dk*.8**i))*k**i) for i in range(m)]; return o
P=[gema(panggil(l)) for _,l in PG]; [taruh(x,a,.064,.1) for x,(a,_) in zip(P,PG)]
jauh=lp(gema(panggil(1.15),.24,.62,8,1900),1700); taruh(jauh,C4+.12,.075,-.55); taruh(jauh,C4+.16,.040,.55)   # terdengar pelan di seberang danau
M=np.zeros((int(4.2*sr),2)); [taruh(x,a-PG[0][0]+.05,.30,.1,M) for x,(a,_) in zip(P,PG)]; M*=np.clip((4.2-np.arange(len(M))/sr)/.5,0,1)[:,None]; sf.write('panggilan-ibu.wav',M,sr)
en=np.convolve(np.abs(N),np.ones(8820)/8820,'same'); dk=1-.42*np.clip(en/.03,0,1); L*=(dk*np.clip(t/.5,0,1)*np.clip((D-t)/.7,0,1))[:,None]; sf.write('latar.wav',L,sr); print('puncak latar',np.abs(L).max(),'motif',np.abs(M).max()); [print(o) for o in O]
