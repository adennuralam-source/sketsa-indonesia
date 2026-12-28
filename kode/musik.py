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
