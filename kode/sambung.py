"""Rakit satu klip Episode 1 dari nol sampai MP4 siap unggah.
python3 kode/sambung.py 2 Ep01-Klip-02-Garis-Merah     (render, bunyi, sambung; hasilnya di folder hasil/)
Render yang terhenti bisa dilanjutkan dengan perintah yang sama."""
import sys,subprocess as sp,pathlib,glob
K=pathlib.Path(__file__).resolve().parents[1]; n=int(sys.argv[1]); H=K/'hasil'; H.mkdir(exist_ok=True); P=K/f'episode/01/klip'
q=[sp.Popen([sys.executable,str(P/f'klip{n:02d}.py'),'video',str(k),'2']) for k in(0,1)]; assert all(p.wait()==0 for p in q)
sp.run([sys.executable,str(P/f'bunyi{n:02d}.py')],check=True)
D=H/f'daftar{n}.txt'; D.write_text(''.join(f"file '{f}'\n" for f in sorted(glob.glob(str(H/f'ptg{n}/*.mp4')))))
sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',str(D),'-i',str(H/f'suara{n}.wav'),'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-ar','44100','-shortest','-movflags','+faststart',str(H/(sys.argv[2]+'.mp4'))],check=True); print(H/(sys.argv[2]+'.mp4'))
