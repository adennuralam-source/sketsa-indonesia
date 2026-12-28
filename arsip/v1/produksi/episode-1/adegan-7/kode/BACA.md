# Adegan 7: Garis merah (32 detik)

Cara membuat ulang, dari folder kosong:

1. Buka `kode/` dari `Sketsa-Indonesia.zip`, timpa dengan `produksi/episode-1/desain/kode/` (termasuk `cepat.py`, `cepat.c`, `pangkat.c`), lalu taruh isi `desain/png/` di `kode/tokoh/pose/`. Taruh juga `semeru_bot.npz` dari adegan 1 di `kode/adegan/`. Set `KODE` ke folder itu.
2. Buka `pose.tar` di `kode/tokoh/pose/` (155 potongan `s7_*.png` dan `adegan7.json`). Kalau mau mencetak ulang: salin `pose7.py` dan `cetak7.py` ke `kode/tokoh/`, lalu `for i in 0 1 2 3; do python3 cetak7.py $i 4 & done; wait`.
3. Salin `tempat/` ke `kode/tempat/a7/` (tempat `jalan` dari `tempat.py`, 2400x1350).
4. `python3 siapkan7.py` membuat lukisan, garis merah, dan jalan berkabut. `siapkan5.py` dan `efek4.py` harus ada di folder yang sama.
5. `python3 $KODE/adegan/cepat.py adegan7.py foto 0.85 18.3 31` untuk foto, `... video` untuk render penuh, `... ulang 13-15` untuk detik tertentu.
6. Taruh isi `suara/` di folder yang sama. `python3 adegan7.py gerak` menulis `gerak.json`, lalu `python3 bunyi7.py`, lalu `sh sambung7.sh`.

Potongan gambar (detik): 0 danau, 1,05 siang, 1,8 hujan, 2,5 malam, 3,25 melukis, 6,5 muka, 8,15 garis dari dasar danau, 13 Semeru kaget, 14,75 garis ke makam, 19,35 melihat kanvas lalu ke lereng, 25,2 jalan berkabut, 28,25 papan, 30 penutup. Angkanya di baris atas `adegan7.py` dan harus sama dengan `bunyi7.py`.

Narasi: Supertonic 3, sid 9. "Naik ke tepi", "Naik ke lereng", dan "Semeru melihat ke kanvas. Lalu ke lereng." direkam berpasangan (`rekam7b.py`), karena sendirian ucapannya kurang jelas.

Memori: di shot dekat, `cepat.py` bisa kehabisan memori karena gambar besar yang sudah dibuang nggak dikembalikan ke mesin. Di `adegan7.py` simpanannya dibatasi (`simpan`) dan `malloc_trim` dipanggil tiap 3 frame. Puncaknya turun dari lebih dari 15 GB ke 3,6 GB.
