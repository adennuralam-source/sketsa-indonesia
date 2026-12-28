"""Potongan gambar Semeru 19 tahun untuk adegan 7. Kepala, badan, jaket, selendang, bot, dan pensil diambil dari semeru19.py (pose sm_lukis, sm_kaget, dan sm_belakang yang sudah disetujui),
cuma dipisah supaya bisa digerakkan sendiri-sendiri. Cetak: python3 cetak7.py [awalan nama ...]"""
from semeru19 import *
A7={}
def ly(n,kotak,fn,z=1.5): A7[n]=dict(kotak=kotak,z=z,fn=fn)
PENUH=(100,40,1000,1420)
ly('s7_kaki',(330,980,560,480),lambda:berdiri('bot'))
ly('s7_kaki_kaget',(330,980,560,480),lambda:kk(((520,1060),(490,1200),(470,1330)),0,'bot')+kk(((694,1060),(716,1200),(740,1330)),0,'bot',kaca=-1))
NB_=24   # satu putaran angin: ujung jaket dan selendang berayun
def _ayun(i,dasar=(0,0,0,0),s=(0,0),k=1.):
    f=2*math.pi*i/NB_; a,b,c,d=dasar; kb=(a+k*9*math.sin(f),b-k*7*(1+math.sin(f+.6)),c+k*13*math.sin(f-.5),d-k*8*(1+math.sin(f))); return kb,(s[0]+k*13*math.sin(f+.3),s[1]+k*18*math.sin(f-.7))
for i in range(NB_):
    def _b(i=i,ds=(0,0,0,0),k=1.): kb,sb=_ayun(i,ds,k=k); return dada()+selendang(*sb)+jaket(kb)
    ly(f's7_badan_{i}',(230,700,760,640),_b)
    ly(f's7_badankg_{i}',(180,700,860,640),lambda i=i:_b(i,(-26,-14,24,-14),1.25))
    def _blk(i=i): kb,_=_ayun(i,k=1.1); A_=[lgn(((512,800),(400,880),(392,1040))),lgn(((702,800),(828,880),(842,1040)))]; return A_[0][1]+A_[1][1]+jaket_blk(kb)+A_[0][0]+A_[1][0]+A_[0][1]+A_[1][1]
    ly(f's7_blk_{i}',(230,700,760,640),_blk)
ly('s7_blk_kepala',(40,40,1180,860),lambda:kp_blk())
ly('s7_blk_pensil',(100,-60,1000,1560),lambda:pz(600,820,-32.4))
ly('s7_punggung',(60,-60,1080,1500),lambda:PUNGGUNG)
# lengan memegang pensil besar. Pensil menentukan letak tangan, lengan mengikutinya
def ujung(S,E,h): dx,dy=h[0]-E[0],h[1]-E[1]; r=math.hypot(dx,dy); return S,E,(h[0]-38*dx/r,h[1]-38*dy/r)
NL_=24; ST,SDT=(1492.,742.),75.   # letak ujung pensil dan kemiringannya
def pensil_lukis(i,amp=1.):
    f=2*math.pi*i/NL_; tx,ty=ST[0]+amp*30*math.sin(f),ST[1]+amp*(34*math.sin(2*f+.4)); th=SDT+amp*(1.6*math.sin(2*f+.4)); r=math.radians(th); d=(math.sin(r),-math.cos(r)); C=(tx-761*d[0],ty-761*d[1]); return C,th,[(C[0]+d[0]*q,C[1]+d[1]*q) for q in(-118,176)]
def lukis_lengan(i): C,th,(a,b)=pensil_lukis(i); return lgn(ujung((512,800),(446,962),a))[0]+lgn(ujung((702,800),(806,962),b))[0]
def lukis_pensil(i): C,th,(a,b)=pensil_lukis(i); return pz(C[0],C[1],th)+lgn(ujung((512,800),(446,962),a))[1]+lgn(ujung((702,800),(806,962),b))[1]
for i in range(NL_):
    ly(f's7_ll_{i}',(300,720,760,460),lambda i=i:lukis_lengan(i)); ly(f's7_lp_{i}',(-120,620,1700,640),lambda i=i:lukis_pensil(i))
# lengan dari santai ke kaget. u boleh lewat dari 1 supaya ada pantulannya
KG=(((512,800),(360,900),(250,850)),((702,800),(850,900),(960,850))); SA=(AKI,AKA); NK=14; UM=1.18
mix=lambda a,b,u:tuple(tuple(p+(q-p)*u for p,q in zip(i,j)) for i,j in zip(a,b))
def lengan_kaget(u): A_=[lgn(mix(s,k,u)) for s,k in zip(SA,KG)]; return A_[0][0]+A_[1][0]+A_[0][1]+A_[1][1]
for i in range(NK+1): ly(f's7_lk_{i}',(80,640,1040,560),lambda u=UM*i/NK:lengan_kaget(u))
# kepala: muka sama dengan pose yang disetujui, cuma arah lirik dan kelopaknya yang ganti
KP=(60,40,1080,860)
for n,a in dict(lukis=('biasa','galak','datar',30,2),lukis_kd=('tutup','galak','datar',30,2),depan=('biasa','galak','datar',0,0),depan_kd=('tutup','galak','datar',0,0),kanan=('biasa','galak','datar',34,8),kanan_kd=('tutup','galak','datar',34,8),
    kaget=('lebar','naik','o',22,-10),kaget_kn=('lebar','naik','datar',36,4),kaget_kd=('tutup','naik','datar',30,2),bawah=('bawah','galak','datar',34,16),bawah_kd=('tutup','galak','datar',34,16),cemas=('biasa','naik','datar',34,6)).items(): ly('s7_k_'+n,KP,lambda a=a:kp(*a))
ly('s7_papan',(20,60,600,700),lambda:pp.papan(),2.6)
ly('s7_nisan',(0,0,1000,900),lambda:pp.nisan(),2.)
ly('s7_pensil',(-790,-90,1580,180),lambda:pp.img('pensil',-761,-61,1523,122),1.67)   # ujung di (-761,0)
