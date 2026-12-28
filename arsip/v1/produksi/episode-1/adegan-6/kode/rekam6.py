"""Rekam narasi adegan 6: tiap kalimat 8 ambilan, didengar ulang oleh pengenal ucapan, lalu dipilih yang ucapannya tepat dan nadanya paling hidup. Hasil: ambil/k<nomor>.wav
Pakai: KODE=<folder kode> TTS=<folder model suara> ASR=<folder whisper-small> python3 rekam6.py <nomor kalimat ...>   (kalimat 9 = usulan jembatan, belum dipakai)"""
import sys,os,json,re,difflib; SINI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.environ['KODE']+'/suara'); D=os.path.abspath(os.environ['ASR'])+'/'; os.chdir(os.environ['TTS'])
import narator as n,numpy as np,soundfile as sf,sherpa_onnx as so
r=so.OfflineRecognizer.from_whisper(encoder=D+'small-encoder.int8.onnx',decoder=D+'small-decoder.int8.onnx',tokens=D+'small-tokens.txt',language='id',num_threads=1)
def dengar(x): q=r.create_stream(); q.accept_waveform(n.SR,np.r_[np.zeros(9000,np.float32),x,np.zeros(9000,np.float32)]); r.decode_stream(q); return q.result.text
b=lambda s:' '.join(re.sub(r'[^a-z0-9 ]','',s.lower().replace('nggak','enggak').replace('é','e')).split()); mirip=lambda a,c:difflib.SequenceMatcher(None,b(a),b(c)).ratio()
N=json.load(open(SINI+'/adegan6.json'))['baris']; t=n.mesin(); os.makedirs(SINI+'/ambil',exist_ok=True)
for i in map(int,sys.argv[1:]):
    k,m,_=N[i]; T=[]
    for _ in range(8): x=n.ucap(t,k,n.MODE[m][0]); h=dengar(x); T.append((round(mirip(k,h),3),n.ayun(x),x,h))
    a=max(q[0] for q in T); q=max((q for q in T if q[0]>=a-.01),key=lambda q:q[1]); sf.write(SINI+f'/ambil/k{i}.wav',q[2],n.SR); print(i,q[0],round(q[1],3),round(len(q[2])/n.SR,2),'|',q[3],'|',[(z[0],round(len(z[2])/n.SR,1)) for z in T],flush=True)
