"""Alat bunyi: angin, air, marimba, suling, gong, gosokan penghapus. Semuanya dari kode."""
import numpy as np,soundfile as sf,subprocess,json
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100
class Pita:
    def __init__(s,dur,benih=2): s.D=dur; s.n=int(dur*SR); s.t=np.arange(s.n)/SR; s.L=np.zeros((s.n,2)); s.r=np.random.default_rng(benih)
    def taruh(s,x,at,g=1.,pan=0.):
        i=int(at*SR)
        if i<0: x=x[-i:]; i=0
        m=min(len(x),s.n-i)
        if m>0: s.L[i:i+m,0]+=x[:m]*g*(1-pan*.5); s.L[i:i+m,1]+=x[:m]*g*(1+pan*.5)
    def lap(s,a,b): return np.clip((s.t-a)/(b-a),0,1)
bp=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x); lp=lambda x,a:sosfilt(butter(2,a,'low',fs=SR,output='sos'),x)
hz=lambda m:440*2**((m-69)/12)
def u(d): return np.arange(int(d*SR))/SR
def marimba(m,d=1.7): t=u(d); f=hz(m); return (np.sin(2*np.pi*f*t)*np.exp(-t*3.6)+.35*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*13)+.12*np.sin(2*np.pi*f*9.2*t)*np.exp(-t*32))*np.clip(t/.003,0,1)
def suling(m,d,benih=1):
    t=u(d); r=np.random.default_rng(benih); vib=1+.0055*np.sin(2*np.pi*5.1*t)*np.clip((t-.25)/.5,0,1); ph=2*np.pi*np.cumsum(hz(m)*vib*(1-.018*np.exp(-t*16)))/SR; e=np.clip(t/.09,0,1)*np.clip((d-t)/.28,0,1)
    return (np.sin(ph)+.26*np.sin(2*ph)+.08*np.sin(3*ph)+bp(r.normal(size=len(t)),hz(m)*.9,min(9000,hz(m)*3.2))*.16)*e
def bantal(ch,d,naik=1.3,turun=1.6):
    t=u(d+turun); e=np.clip(t/naik,0,1)*np.clip((d+turun-t)/turun,0,1); return sum(np.sin(2*np.pi*hz(n+q)*h*t+n)/h**2.1 for n in ch for q in(-.07,.07) for h in(1,2,3,4))*e*.016
def gong(m=36,d=5.): t=u(d); f=hz(m); return sum(a*np.sin(2*np.pi*f*q*t+q)*np.exp(-t*k) for a,q,k in((1,1,.8),(.6,1.99,1.1),(.45,2.76,1.6),(.3,3.9,2.4),(.2,5.4,3.6)))*np.clip(t/.008,0,1)
def dentum(f=62,d=1.2): t=u(d); return np.sin(2*np.pi*(f*t-6*t**2))*np.exp(-t*4)
def gosok(d,r,naik=1): t=u(d); x=bp(r.normal(size=len(t)),500,2600)+.5*bp(r.normal(size=len(t)),2600,6500); e=np.sin(np.pi*np.clip(t/d,0,1))**.6; return x*e*(1+.35*np.sin(2*np.pi*(38+20*naik)*t))
def gaung(x,d=1.8,k=.18,benih=5):
    t=u(d); r=np.random.default_rng(benih); o=x.copy()
    for c in(0,1): ir=lp(r.normal(size=len(t))*np.exp(-t*3.4),4200); ir/=np.sqrt((ir**2).sum()); o[:,c]+=fftconvolve(x[:,c],ir)[:len(x)]*k
    return o
def campur(L,suara,keluar,D,turun=.42,musik=1.15):
    """narasi di depan, latar turun waktu narator bicara, keras akhir -15 LUFS dengan penguatan tetap"""
    v,_=sf.read(suara); n=len(L); v=np.r_[v,np.zeros(max(0,n-len(v)))][:n]; sf.write('_v.wav',v,SR)
    subprocess.run(['ffmpeg','-v','error','-y','-i','_v.wav','-af','highpass=f=70,equalizer=f=220:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1:g=1.8,aecho=0.9:0.3:32:0.08,acompressor=threshold=-20dB:ratio=2.5:attack=10:release=180,volume=2.2','-ar',str(SR),'_v2.wav'],check=True)
    v2,_=sf.read('_v2.wav'); v2=np.r_[v2 if v2.ndim==1 else v2[:,0],np.zeros(n)][:n]; en=np.convolve(np.abs(v),np.ones(8820)/8820,'same'); dk=1-turun*np.clip(en/.03,0,1); M=v2[:,None]+L*dk[:,None]*musik; sf.write('_m.wav',np.clip(M*.5,-1,1),SR,subtype='FLOAT')
    j=subprocess.run(['ffmpeg','-hide_banner','-i','_m.wav','-af','loudnorm=I=-15:TP=-1.5:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; I=float(json.loads(j[j.rindex('{'):j.rindex('}')+1])['input_i']); g=-15-I
    subprocess.run(['ffmpeg','-v','error','-y','-i','_m.wav','-af',f'volume={g:.2f}dB,alimiter=limit=0.84:attack=4:release=60:level=0','-ar',str(SR),keluar],check=True); print('penguatan',round(g,2))
