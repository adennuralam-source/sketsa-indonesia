"""Rekam narasi adegan 7. Tiap kalimat direkam beberapa kali, didengar ulang dengan pengenal ucapan (Whisper small), lalu dipilih yang ucapannya paling cocok dan nadanya paling hidup.
Pakai: KODE=... TTS=... ASR=... python3 rekam7.py <nomor bagian> <jumlah bagian>"""
import sys,os,json,difflib,re; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.environ['KODE']+'/suara'); os.chdir(os.environ['TTS'])
import narator as n,numpy as np,soundfile as sf,sherpa_onnx as so
D=os.environ['ASR']+'/'; r=so.OfflineRecognizer.from_whisper(encoder=D+'small-encoder.int8.onnx',decoder=D+'small-decoder.int8.onnx',tokens=D+'small-tokens.txt',language='id',num_threads=1)
so_=n.so; _g=so_.OfflineTtsModelConfig; n.so.OfflineTtsModelConfig=lambda **k:_g(**{**k,'num_threads':1}); t=n.mesin()
B=json.load(open(H+'/naskah7b.json')); bersih=lambda s:re.sub(r'[^a-z ]','',s.lower().replace('é','e')).split(); G=lambda s:' '.join(bersih(s))
i0,m=int(sys.argv[1]),int(sys.argv[2])
kerja=[(i,j,e) for i,b in enumerate(B) for j,e in enumerate(b['ejaan'])]
for q,(i,j,e) in enumerate(kerja):
    if q%m!=i0: continue
    b=B[i]
    for k in range(b.get('ambil',6)):
        x=n.ucap(t,e,b['tempo']); s=r.create_stream(); s.accept_waveform(n.SR,np.r_[np.zeros(9000,np.float32),x*2,np.zeros(9000,np.float32)]); r.decode_stream(s); h=s.result.text.strip()
        c=difflib.SequenceMatcher(None,G(b['teks']),G(h)).ratio(); f=f'{H}/ambil2/{i:02d}_{j}{k}.wav'; sf.write(f,x,n.SR); print(json.dumps([i,f'{i:02d}_{j}{k}',round(c,3),round(n.ayun(x),3),round(len(x)/n.SR,2),h],ensure_ascii=False),flush=True)
