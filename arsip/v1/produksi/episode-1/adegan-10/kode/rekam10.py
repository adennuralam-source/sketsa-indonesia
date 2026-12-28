"""Rekam narasi adegan 10: tiap kalimat beberapa ambilan, dengar ulang dengan pengenal ucapan, pilih yang jelas dan nadanya hidup.
Pakai (dari folder berisi model suara): KODE=... ASR=<folder whisper> HASIL=<folder> python3 rekam10.py <nomor kalimat ...>   Hasil: HASIL/<nomor>_<ambilan>.wav"""
import os,sys; sys.path.insert(0,os.environ['KODE']+'/suara'); import narator as n,numpy as np,soundfile as sf,sherpa_onnx as so
BARIS=["Di dalam, ada tiga pelanggan.","Mereka melihat alisnya.","Alis itu memang begitu dari lahir, tapi mereka nggak tahu.","Yang pertama, menyerahkan dompet.","Yang kedua, menyerahkan jam.","Yang ketiga menyerahkan gorengan, sudah digigit.",
"Seméru bilang, saya cuma mau pesan nasi.","Lalu ada centong mendarat di topinya.","Yang pegang, namanya Bu Tum.","Pintu itu, katanya, tiga puluh lima ribu."]
if __name__=='__main__':
    D=os.environ['ASR']+'/'; r=so.OfflineRecognizer.from_whisper(encoder=D+'small-encoder.int8.onnx',decoder=D+'small-decoder.int8.onnx',tokens=D+'small-tokens.txt',language='id',num_threads=1); t=n.mesin(); H=os.environ['HASIL']; os.makedirs(H,exist_ok=True)
    for i in map(int,sys.argv[1:]):
        for j in range(6):
            x=n.ucap(t,BARIS[i],n.MODE['tenang'][0]); q=r.create_stream(); q.accept_waveform(n.SR,np.r_[np.zeros(9000,np.float32),x,np.zeros(9000,np.float32)]); r.decode_stream(q); sf.write(f'{H}/{i}_{j}.wav',x,n.SR); print(i,j,round(len(x)/n.SR,2),round(n.ayun(x),3),q.result.text.strip(),flush=True)
