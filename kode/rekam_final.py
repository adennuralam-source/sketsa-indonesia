"""Rekam final satu klip: tiap kalimat direkam beberapa kali, yang ucapannya cocok dan nadanya paling hidup dipilih.
python3 rekam_final.py <naskah.json> <hasil.wav>   naskah: {"awal":1.3,"baris":[["Kalimat.","sedih",0.5], ...]}"""
import json,sys,re,difflib,glob,numpy as np,soundfile as sf,sherpa_onnx as so
from narator import mesin,ucap,ayun,hidupkan,MODE,SR
import scipy.signal as sg
def telinga():
    D=glob.glob('sherpa-onnx-whisper-small')[0]+'/small-'; return so.OfflineRecognizer.from_whisper(encoder=D+'encoder.int8.onnx',decoder=D+'decoder.int8.onnx',tokens=D+'tokens.txt',language='id',num_threads=2)
norm=lambda s:re.sub(r'[^a-z0-9 ]','',s.lower().replace('é','e').replace('embah','mbah')).split()
def dengar(R,x):
    y=sg.resample_poly(x,160,441).astype(np.float32); y=np.r_[np.zeros(4800,np.float32),y/max(1e-3,abs(y).max())*.7,np.zeros(8000,np.float32)]; s=R.create_stream(); s.accept_waveform(16000,y); R.decode_stream(s); return s.result.text.strip()
def cocok(a,b): return difflib.SequenceMatcher(None,' '.join(norm(a)),' '.join(norm(b))).ratio()
if __name__=='__main__':
    N=json.load(open(sys.argv[1])); T=mesin(); R=telinga(); out=[np.zeros(int(N['awal']*SR),np.float32)]; n=len(out[0]); W=[]
    for k,m,j in N['baris']:
        tp,nk,lb,vol=MODE[m]; C=[]
        for i in range(6):
            x=ucap(T,k,tp*(1,1,.97,1,.95,.93)[i]); s=cocok(k,dengar(R,x)); C.append((s,ayun(x),x))
            if i>=2 and max(c[0] for c in C)>.97: break
        b=max(c[0] for c in C); s,_,x=max((c for c in C if c[0]>=b-.02),key=lambda c:c[1]); x=x.copy()
        if nk: x=hidupkan(x,nk,lb)
        q=int(.015*SR); x[:q]*=np.linspace(0,1,q); x[-q:]*=np.linspace(1,0,q); x=x/np.sqrt((x[abs(x)>.02]**2).mean())*.09*vol; z=np.zeros(int(j*SR),np.float32)
        W.append({'kalimat':k,'mulai':round(n/SR,2),'selesai':round((n+len(x))/SR,2),'cocok':round(s,2),'terdengar':dengar(R,x)}); out+=[x,z]; n+=len(x)+len(z); print(W[-1],flush=True)
    sf.write(sys.argv[2],np.concatenate(out),SR); json.dump(W,open(sys.argv[2][:-4]+'-waktu.json','w'),ensure_ascii=False,indent=0)
