"""Rakit Episode 2 dari nol: python3 episode/02/kode/buat.py
Adegan 1 = klip 1 Episode 1, jadi jalankan dulu: python3 kode/sambung.py 1 Ep01-Klip-01-Desa-yang-Dihapus"""
import subprocess as sp,pathlib,glob,sys,soundfile as sf,numpy as np
K=pathlib.Path(__file__).resolve().parents[3]; D=K/'episode/02/kode'; H=K/'hasil/ep02'; H.mkdir(parents=True,exist_ok=True)
for k in('02','03','04','05','06','07','08','09','10','11','12','13','14','15','16','17','18','19'): sp.run([sys.executable,str(D/f'adegan{k}.py'),'video','0','1'],check=True,cwd=H)
sp.run([sys.executable,str(D/'bunyi_ep.py'),'suara_b1.wav',*'2 3 4 5 6 7 8'.split()],check=True,cwd=H); sp.run([sys.executable,str(D/'bunyi_ep.py'),'suara_b2.wav',*'9 10 11 12 13 14 15 18 115 16 19 116 17'.split()],check=True,cwd=H)
a,s=sf.read(K/'hasil/suara1.wav'); sf.write(H/'suara.wav',np.r_[a[:16*s],sf.read(H/'suara_b1.wav')[0],sf.read(H/'suara_b2.wav')[0]],s)
F=sorted(glob.glob(str(K/'hasil/ptg1/*.mp4')))
for k in'02 03 04 05 06 07 08 09 10 11 12 13 14 15a 18 15b 16a 19 16b 17'.split(): F+=sorted(glob.glob(str(H/f'ptg/a{k}/*.mp4')))
(H/'daftar.txt').write_text(''.join(f"file '{f}'\n" for f in F))
sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(H/'daftar.txt'),'-i',str(H/'suara.wav'),'-map','0:v','-map','1:a','-c:v','copy','-af','volume=1.2dB,alimiter=limit=0.82:attack=4:release=60:level=0','-c:a','aac','-b:a','192k','-ar','44100','-shortest','-movflags','+faststart',str(H/'Ep02-Tujuh-Tangan.mp4')],check=True); print(H/'Ep02-Tujuh-Tangan.mp4')
