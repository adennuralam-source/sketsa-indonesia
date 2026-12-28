# Adegan 10: Alis yang salah paham (32,5 detik)

Cara membuat ulang, dari folder kosong:

1. Buka `kode/` dari `Sketsa-Indonesia.zip`, timpa dengan `produksi/episode-1/desain/kode/`, lalu taruh isi `desain/png/` di `kode/tokoh/pose/`. Set `KODE` ke folder itu.
2. Salin isi `pose/` ke `kode/tokoh/pose/`. Kalau mau mencetak ulang, salin `pose10.py` dan `cetak10.py` ke `kode/tokoh/`, lalu `python3 cetak10.py` (atau `python3 cetak10.py bt10` untuk satu awalan). Butuh `pip install cairocffi playwright`.
3. Salin isi `tempat/` ke `kode/tempat/a10/`. Kalau mau merender ulang ruangnya: `UKURAN=2880x1260 python3 tempat10.py lebar 1 72`, lalu `depan` dan `meja` dengan `UKURAN=2400x1300`, dijalankan dari folder `a10` itu. Sekitar 5 sampai 8 menit per sudut.
4. `python3 siapkan10.py` memasang langit senja, mengecat rak dan penggorengan, lalu membelah ruang jadi lapisan.
5. Foto: `python3 $KODE/adegan/cepat.py adegan10.py foto 2 8 30.2`. Video: `python3 $KODE/adegan/cepat.py adegan10.py video`. Revisi sebagian: `... ulang 24-26`.
6. Di folder yang berisi `suara/baru/` jalankan `python3 bunyi10.py`, lalu `sh sambung10.sh` di folder yang berisi v0.mp4 sampai v3.mp4, narasi.wav, dan latar.wav.

## Yang perlu diingat

- Waktu potongan gambar ada di baris atas `adegan10.py` dan harus sama dengan `bunyi10.py`.
- Narasi: sherpa-onnx Supertonic 3, sid 9, tempo .78 sampai .84. Kalimat 4 dan 8 memakai ambilan `v4_0` dan `v8_1` (`rekam10b.py`), sisanya dari `rekam10.py`.
- Semeru di sini nyeker dan membawa pintu di punggung. Skala tokoh sama dengan STATUS.md: Semeru .869, Bu Tum 1.02, Sopir 1, Sayur .95, Motor .98 (dikali 1.70/1126).
- Semeru dan Bu Tum nggak boleh dicerminkan.

## Bisa dipakai lagi di adegan 11

- Ruang dalam truk dari tiga sudut: `lebar`, `meja` (pelanggan), `depan` (Semeru dan Bu Tum). Tokoh belum ditempel.
- Di `dalam_truk()` milik desain, papan rak toples dan sudut kusen pintu keluar hitam pekat karena dua muka 3D menempel. `siapkan10.py` mengecatnya lewat fungsi `rak()`.
- Potongan `s10_` (Semeru berpintu), `bt10_` (Bu Tum), `sp10_`, `sy10_`, `mm10_` (pelanggan), dan `b10_` (dompet, jam, gorengan, bon, centong). Titik tangan ada di `seri10.json`, kotak potongan di `kotak10.json`.

Di luar lembar desain cuma ada tiga kartu foto LAHIR, KECIL, SEKARANG (`k10_`), untuk kalimat "Alis itu memang begitu dari lahir".
