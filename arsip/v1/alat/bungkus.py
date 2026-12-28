"""Bungkus berkas Sketsa Indonesia jadi ZIP di bawah batas ukuran, untuk dipindah ke Claude lain.
Pakai: python3 bungkus.py <folder project> <folder hasil> [nama paket ...]     Tanpa nama paket: semua paket.
Nama paket: desain, adegan-1, adegan-2, dst. Paket yang isinya masih kosong dilewati.
Isi ZIP memakai jalur lengkap dari folder project, jadi semua ZIP cukup dibuka di satu folder yang sama.
Berkas yang lebih besar dari batas dipotong jadi <nama>.bag01, .bag02, dst., dan disatukan lagi oleh pasang.sh.
Yang nggak ikut: MP4 (dibawa terpisah), video versi lama, dan Lembar 5 gabungan (isinya sama dengan Lembar 5a sampai 5d)."""
import os,sys,zipfile
BATAS=int(float(os.environ.get('BATAS_MB','28'))*1e6); P,H=os.path.abspath(sys.argv[1]),os.path.abspath(sys.argv[2]); E=P+'/produksi/episode-'+os.environ.get('EPISODE','1'); os.makedirs(H,exist_ok=True)
LEWAT=lambda r:r.endswith(('.mp4','.pyc','.DS_Store')) or '/versi-' in r or '__pycache__' in r or 'Lembar-5-Pose-dan-Tempat' in r
def isi(n):
    o=[]
    for d,_,fs in os.walk(f'{E}/{n}'):
        for f in fs:
            p=os.path.join(d,f); r=os.path.relpath(p,P)
            if not LEWAT('/'+r): o.append((os.path.getsize(p),p,r))
    return sorted(o,key=lambda q:-q[0])
semua=sorted(d for d in os.listdir(E) if os.path.isdir(f'{E}/{d}'))
for n in sys.argv[3:] or semua:
    B=[]; Q=[]
    for s,p,r in isi(n):
        if s<=BATAS-300: Q.append((s,p,r,0)); continue
        m=BATAS-300; Q+=[(min(m,s-i*m),p,f'{r}.bag{i+1:02}',i*m) for i in range(-(-s//m))]
    for s,p,r,o in sorted(Q,key=lambda q:-q[0]):
        b=next((b for b in B if b[0]+s+300<=BATAS),None)
        if b is None: b=[0,[]]; B.append(b)
        b[0]+=s+300; b[1].append((s,p,r,o))
    for f in os.listdir(H):
        if f.startswith(f'Paket-{n}-') and f.endswith('.zip') and f[len(f'Paket-{n}-')].isdigit() and 'dari' in f[len(f'Paket-{n}-'):]and f[len(f'Paket-{n}-'):].count('-')==0: os.remove(f'{H}/{f}')
    for i,(_,L) in enumerate(B,1):
        z=f'{H}/Paket-{n}-{i}dari{len(B)}.zip'
        with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as q:
            for s,p,r,o in L:
                with open(p,'rb') as f: f.seek(o); q.writestr(r,f.read(s))
        with zipfile.ZipFile(z) as q: assert q.testzip() is None and len(q.namelist())==len(L)
        print(f'{os.path.basename(z):34}{os.path.getsize(z)/1e6:6.1f} MB {len(L):4} berkas',flush=True)
    if not B: print('kosong:',n)
