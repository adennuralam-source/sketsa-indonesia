"""python3 cek_ucap.py <campuran.wav> 2 3 4 ...: dengar ulang tiap kalimat di campuran akhir, tampilkan yang meleset"""
import sys,pathlib; _K=pathlib.Path(__file__).resolve().parents[3]; sys.path[:0]=[str(_K/'kode'),str(_K/'episode/02/kode')]
import sys,os,json,numpy as np,soundfile as sf,scipy.signal as sg
import rekam_final as r
from importlib import import_module; DUR=import_module('bunyi_ep').DUR
R=r.telinga(); x,s=sf.read(sys.argv[1]); x=x.mean(1) if x.ndim>1 else x; O=0; n=0
POT=import_module('bunyi_ep')._POT
for k in map(int,sys.argv[2:]):
    nn,a0,b0=POT.get(k,(k,0,1e9))
    for q in json.load(open(_K/f'episode/02/suara/a{nn:02d}-waktu.json')):
        if not a0<=q['mulai']<b0: continue
        q=dict(q,mulai=q['mulai']-a0,selesai=q['selesai']-a0)
        y=x[int((O+q['mulai']-.12)*s):int((O+q['selesai']+.15)*s)].astype(np.float32); h=r.dengar(R,y); c=r.cocok(q['kalimat'],h); n+=1
        if c<min(.93,q['cocok']-.03): print(k,round(c,2),'|',q['kalimat'],'|',h)
    O+=DUR[k]
print(n,'kalimat dicek')
