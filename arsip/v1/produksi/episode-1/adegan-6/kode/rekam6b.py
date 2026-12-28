"""Rekam ulang kalimat yang ucapannya masih meragukan di dalam campuran. Tiap kalimat banyak ambilan, dinilai dua pengenal ucapan (Whisper small dan base),
bersih dan bercampur latar adegan ini, lalu dipilih yang paling jelas. Pakai: KODE=... TTS=... ASR=<folder berisi kedua model> python3 rekam6b.py <nomor> <detik mulai> [ambilan]. Hasil: ambil/b<nomor>.wav"""
import sys,os,json,re,difflib; SINI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.environ['KODE']+'/suara'); os.chdir(os.environ['TTS'])
import narator as n,numpy as np,soundfile as sf,sherpa_onnx as so
def mesin(m): D=f"{os.environ['ASR']}/sherpa-onnx-whisper-{m}/{m}-"; return so.OfflineRecognizer.from_whisper(encoder=D+'encoder.int8.onnx',decoder=D+'decoder.int8.onnx',tokens=D+'tokens.txt',language='id',num_threads=1)
R=[mesin('small'),mesin('base')]; i,m=int(sys.argv[1]),float(sys.argv[2]); J=int(sys.argv[3]) if len(sys.argv)>3 else 10; k=json.load(open(SINI+'/adegan6.json'))['baris'][i][0]; tulis=os.environ.get('TULIS',k)
L,sr=sf.read(SINI+'/latar.wav'); L=L.mean(1)
def dengar(r,x): q=r.create_stream(); q.accept_waveform(n.SR,np.r_[np.zeros(9000,np.float32),x.astype(np.float32),np.zeros(9000,np.float32)]); r.decode_stream(q); return q.result.text
b=lambda s:' '.join(re.sub(r'[^a-z0-9 ]','',s.lower().replace('nggak','enggak').replace('apapun','apa pun').replace('19','sembilan belas').replace('é','e')).split()); mirip=lambda a,c:difflib.SequenceMatcher(None,b(a),b(c)).ratio()
t=n.mesin(); T=[]
TP=[float(v) for v in os.environ.get('TEMPO','.92,.86,.80').split(',')]; MAKS=float(os.environ.get('MAKS',99))   # MAKS = panjang terlama yang boleh, supaya ada jeda sebelum kalimat berikutnya
for tp in (TP*20)[:J]:
    x=n.ucap(t,tulis,tp); s_=np.where(abs(x)>.012)[0]; pj=(s_[-1]-s_[0])/n.SR+.12
    if pj>MAKS: continue
    y=x/np.sqrt((x[abs(x)>.02]**2).mean())*.10; g=L[int(m*sr):int(m*sr)+len(y)]; z=y*2.2+np.pad(g,(0,len(y)-len(g)))*.85; h=[dengar(R[0],y),dengar(R[1],y),dengar(R[0],z),dengar(R[1],z)]; T.append((float(np.mean([mirip(k,q) for q in h])),float(n.ayun(x)),tp,x,h))
T.sort(key=lambda q:-q[0]); a=T[0][0]; q=max((q for q in T if q[0]>=a-.01),key=lambda q:q[1]); sf.write(SINI+f"/ambil/b{i}{os.environ.get('TANDA','')}.wav",q[3],n.SR); print(i,tulis,'| nilai',[round(q[0],2) for q in T],'| pilih',round(q[0],3),'nada',round(q[1],2),'tempo',q[2],round(len(q[3])/n.SR,2),'detik, terpakai',len(T),'ambilan',q[4],flush=True)
