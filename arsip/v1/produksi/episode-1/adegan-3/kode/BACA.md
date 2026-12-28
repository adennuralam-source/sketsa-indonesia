# Adegan 3: Topi yang kebesaran (32 detik)

Cara buat ulang, dari folder kerja kosong:

1. Pasang `kode/` dari Sketsa-Indonesia.zip, lalu timpa dengan isi `../../desain/kode/`. Taruh gambar pose dari `../../desain/png/` di `kode/tokoh/pose/`.
2. Salin `pose3.py` dan `goresan3.py` ke `kode/tokoh/`, isi `pose/` ke `kode/tokoh/pose/`, isi `tempat/` ke `kode/tempat/a3/`, dan `balai` + `halaman_lebar` dari `../../adegan-2/kode/tempat/` ke `kode/tempat/a2/`.
   Mau cetak ulang pose: `python3 cetakpose.py pose3 A3` lalu `python3 goresan3.py`. Mau render ulang tempat: `UKURAN=2600x1360 INTI=4 python3 tempat3.py teras 1 56` (juga `pintu`; `lantai` pakai `UKURAN=2200x1300`, 48 sampel).
3. `KODE=<folder kode> python3 siapkan3.py`
4. `KODE=<folder kode> python3 adegan3.py <frame awal> <frame akhir> vN.mp4` untuk 4 potongan: 0-240, 240-480, 480-720, 720-960. Foto: `python3 adegan3.py foto <detik ...>`
5. Di folder `suara/`: `python3 ../kode/bunyi3.py`, lalu `sh ../kode/sambung3.sh` di folder yang berisi narasi.wav, latar.wav, dan v0–v3.mp4.

Yang dipakai lagi di adegan lain:

- Ibu memanggil makan di pintu (detik 11,65–14,55, fungsi `pintu`) dipakai lagi di adegan 16 tanpa suara. Motif panggilannya ada di `../suara/panggilan-ibu.wav`, supaya hilangnya terasa.
- Topi: `tp3_polos` (belum ditambal) hanya sampai Bapak selesai menjahit. Sesudahnya selalu `tp3_jadi`.
- Halaman buku yang penuh garis kusut: `bk3_h0–h7` dan `bk3_c0–c7`.
