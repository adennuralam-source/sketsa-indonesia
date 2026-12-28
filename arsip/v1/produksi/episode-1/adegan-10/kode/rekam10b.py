"""Rekaman kedua adegan 10, lebih pelan (.80-.84) supaya tiap kata jelas. Cara menilai sama dengan rekam4b.py adegan 4: dua pengenal ucapan, suara bersih dan bercampur derau.
Pakai (dari folder berisi model suara): KODE=... ASR=<folder whisper> HASIL=<folder> python3 rekam10b.py <nomor kalimat ...>   Hasil: HASIL/<n>.wav"""
import os,sys,re,difflib; sys.path[:0]=[os.environ['KODE']+'/suara',os.path.dirname(os.path.abspath(__file__))]; import narator as n,numpy as np,soundfile as sf,sherpa_onnx as so; from rekam10 import BARIS
def mesin(m): D=f"{os.environ['ASR']}/sherpa-onnx-whisper-{m}/{m}-"; return so.OfflineRecognizer.from_whisper(encoder=D+'encoder.int8.onnx',decoder=D+'decoder.int8.onnx',tokens=D+'tokens.txt',language='id',num_threads=1)
R=[mesin('small'),mesin('base')]; r0=np.random.default_rng(3); D0=np.convolve(r0.normal(size=n.SR*8),np.ones(24)/24,'same').astype(np.float32); D0/=D0.std()
def dengar(r,x): q=r.create_stream(); q.accept_waveform(n.SR,np.r_[np.zeros(9000,np.float32),x,np.zeros(9000,np.float32)]); r.decode_stream(q); return q.result.text.strip()
b=lambda s:' '.join(re.sub(r'[^a-z0-9 ]','',s.lower().replace('é','e').replace('nggak','enggak').replace('butum','bu tum').replace('35 ribu','tiga puluh lima ribu').replace('35.000','tiga puluh lima ribu').replace('35000','tiga puluh lima ribu')).split()); mirip=lambda a,c:difflib.SequenceMatcher(None,b(a),b(c)).ratio()
t=n.mesin(); H=os.environ['HASIL']; os.makedirs(H,exist_ok=True)
for i in map(int,sys.argv[1:]):
    T=[]
    for tp in ((.84,.80)*20)[:int(os.environ.get('AMBIL',8))]:
        x=n.ucap(t,BARIS[i],tp); y=x/np.sqrt((x[abs(x)>.02]**2).mean())*.09; z=y+D0[:len(y)]*.028; h=[dengar(R[0],y),dengar(R[1],y),dengar(R[0],z),dengar(R[1],z)]; T.append((float(np.mean([mirip(BARIS[i],q) for q in h])),n.ayun(x),tp,x,h))
    T.sort(key=lambda q:-q[0]); a=T[0][0]; q=max((q for q in T if q[0]>=a-.02),key=lambda q:q[1]); sf.write(f'{H}/{i}.wav',q[3],n.SR); print(i,'|',[round(v[0],2) for v in T],'| pilih',round(q[0],3),round(q[1],3),q[2],round(len(q[3])/n.SR,2),q[4],flush=True)
