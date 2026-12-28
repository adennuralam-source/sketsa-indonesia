"""Cetak pose dengan beberapa proses sekaligus. Gambarnya sama dengan cetakpose.py.
Pakai, dari kode/tokoh: python3 cetakcepat.py <modul> <daftar> [nama ...]   (tanpa nama = semua)"""
import sys,os,subprocess,importlib
sys.path.insert(0,os.getcwd()); m,d=sys.argv[1:3]; N=sys.argv[3:] or list(getattr(importlib.import_module(m),d)); n=min(len(os.sched_getaffinity(0)),len(N))
P=[subprocess.Popen([sys.executable,'cetakpose.py',m,d,*N[i::n]]) for i in range(n)]; k=[p.wait() for p in P]
if any(k): raise SystemExit('cetakcepat: ada pose yang gagal dicetak, lihat pesan di atas.')
print(f'{len(N)} gambar tercetak di pose/')
