"""Suara Coret, narator (suara A, sudah disetujui Aden). Gratis, jalan di CPU.
Siapkan: pip install sherpa-onnx soundfile numpy pyworld ; ffmpeg harus ada
curl -LO https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2 && tar xjf sherpa-onnx-supertonic-3*.tar.bz2
Pakai:  python3 narator.py contoh-naskah.json
Naskah: {"nama":"adegan1","awal":1.3,"baris":[["Kalimat.","tenang",0.55],["Kalimat!","tarung",0.25],["Jurus X!","jurus",0.5]]}
Angka terakhir = jeda sesudah kalimat (detik). Hasil: <nama>.wav, <nama>.mp3, <nama>-waktu.json"""
import sherpa_onnx as so, numpy as np, soundfile as sf, pyworld as pw, glob, sys, json, subprocess
SID=9; SR=44100
#        tempo, naik (seminada), lebar ayunan nada, keras
MODE={'tenang':(.89,0,1,1.),'sedih':(.84,0,1,.92),'tarung':(1.08,1.6,1.4,1.1),'jurus':(1.0,2.2,1.45,1.28)}
def mesin():
    D=glob.glob('sherpa-onnx-supertonic-3*/')[0]
    m=so.OfflineTtsSupertonicModelConfig(duration_predictor=D+'duration_predictor.int8.onnx',text_encoder=D+'text_encoder.int8.onnx',vector_estimator=D+'vector_estimator.int8.onnx',vocoder=D+'vocoder.int8.onnx',tts_json=D+'tts.json',unicode_indexer=D+'unicode_indexer.bin',voice_style=D+'voice.bin')
    return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=m,num_threads=2)))
def ucap(t,k,tempo):
    g=so.GenerationConfig(); g.sid=SID; g.speed=tempo; g.num_steps=24; g.extra={'lang':'id'}; a=t.generate(k,g); x=np.array(a.samples,np.float32)
    e=np.sqrt(np.convolve(x*x,np.ones(441)/441,'same')); i=np.where(e>.012)[0]; return x[max(0,i[0]-int(.03*SR)):i[-1]+int(.06*SR)]
def nada(x):
    y=x.astype(np.float64); f,t=pw.harvest(y,SR,f0_floor=60,f0_ceil=420); return y,pw.stonemask(y,f,t,SR),t
def ayun(x): f=nada(x)[1]; f=f[f>0]; return float(np.std(np.log2(f))) if len(f) else 0
def hidupkan(x,naik,lebar):
    y,f,t=nada(x); sp=pw.cheaptrick(y,f,t,SR); ap=pw.d4c(y,f,t,SR); v=f>0; m=np.exp(np.log(f[v]).mean()); g=f.copy(); g[v]=m*np.clip(f[v]/m,.6,1.8)**lebar*2**(naik/12); return pw.synthesize(g,sp,ap,SR).astype(np.float32)
def rekam(N,ambil=4):
    t=mesin(); out=[np.zeros(int(N.get('awal',.3)*SR),np.float32)]; n0=len(out[0]); W=[]; seru=any(m in('tarung','jurus') for _,m,_ in N['baris'])
    for k,m,j in N['baris']:
        tp,nk,lb,vol=MODE[m]; x=max((ucap(t,k,tp) for _ in range(ambil)),key=ayun).copy()   # ambil rekaman yang nadanya paling hidup
        if nk: x=hidupkan(x,nk,lb)
        n=int(.015*SR); x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n); x=x/np.sqrt((x[abs(x)>.02]**2).mean())*.09*vol
        z=np.zeros(max(0,int((j-.09)*SR)),np.float32); W.append([k,round(n0/SR,2),round((n0+len(x))/SR,2)]); out+=[x,z]; n0+=len(x)+len(z)
    f=N['nama']; sf.write(f+'.wav',np.concatenate(out),SR); json.dump(W,open(f+'-waktu.json','w'),ensure_ascii=False,indent=1)
    af='highpass=f=75,equalizer=f=220:t=q:w=1:g=1,equalizer=f=3000:t=q:w=1:g=2.5,aecho=0.9:0.25:28:0.07,acompressor=threshold=-22dB:ratio=3:attack=6:release=140,loudnorm=I=-15:TP=-1.5:LRA=9' if seru else 'highpass=f=70,equalizer=f=220:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1:g=1.5,aecho=0.9:0.3:32:0.09,acompressor=threshold=-20dB:ratio=2.5:attack=10:release=180,loudnorm=I=-16:TP=-1.5:LRA=11'
    subprocess.run(['ffmpeg','-v','error','-y','-i',f+'.wav','-af',af,'-ar','44100','-b:a','192k',f+'.mp3'],check=True)
    for w in W: print(w)
if __name__=='__main__': rekam(json.load(open(sys.argv[1])))
