"""Cek ucapan narasi di hasil campuran dengan dua pengenal ucapan, plus keras tiap kalimat dan jeda. Pakai: python3 cek_suara.py small|base"""
import soundfile as sf,numpy as np,json,sys,subprocess,re,os,sherpa_onnx as so
m=sys.argv[1]; D=f"{os.environ.get('ASR','/tmp/asr')}/sherpa-onnx-whisper-{m}/{m}-"; r=so.OfflineRecognizer.from_whisper(encoder=D+'encoder.int8.onnx',decoder=D+'decoder.int8.onnx',tokens=D+'tokens.txt',language='id',num_threads=2)
x,sr=sf.read('suara.wav'); mono=x.mean(1).astype(np.float32); W=json.load(open('waktu.json'))
def L(a,b): o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-ss',str(a),'-t',str(b-a),'-i','suara.wav','-af','ebur128=framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr; return re.findall(r'I:\s+(\S+)',o)[-1]
for k,a,b in W:
    q=r.create_stream(); y=mono[int(max(0,a-.3)*sr):int((b+.3)*sr)]; q.accept_waveform(sr,np.r_[np.zeros(9000,np.float32),y,np.zeros(9000,np.float32)]); r.decode_stream(q); print(m,a,b,L(a,b),'|',q.result.text)
if m=='small':
    for (_,_,a),(_,b,_) in zip([(0,0,0)]+W,W+[(0,31.9,0)]):
        if b-a>=.45: print('jeda',a,b,L(a,b))
