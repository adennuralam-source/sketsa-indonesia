# Adegan 6: Pensil yang nggak bisa bohong (32 detik)

Cara membuat ulang, dari folder kosong:

1. Buka `kode/` dari `Sketsa-Indonesia.zip`, timpa dengan `produksi/episode-1/desain/kode/`, lalu taruh isi `desain/png/` di `kode/tokoh/pose/`. Set `KODE` ke folder itu (alamat lengkap).
2. Buka `pose6.tar` di `kode/tokoh/pose/` (122 gambar `s6_*.png` dan `adegan6.json`). Kalau mau mencetak dari awal: salin `pose06.py` dan `cetak06.py` ke `kode/tokoh/`, lalu jalankan `python3 cetak06.py` di sana.
3. Salin `adegan-5/kode/tempat/` ke `kode/tempat/a5/` dan `tempat/` di sini ke `kode/tempat/a6/`. Kalau mau merender jalannya dari awal: `UKURAN=2240x1260 python3 tempat6.py jalan_lebar 1 24` (sekitar 1 menit).
4. Taruh semua `.py` dan `.sh` di satu folder kerja, isi `suara/` di folder `suara/` di dalamnya, dan `bunyi6.py`, `rekam6.py`, `rekam6b.py`, `cek_suara.py` juga di `suara/`.
5. `python3 siapkan6.py` membuat lapisan tempat di `lapisan/`.
6. Foto: `python3 $KODE/adegan/cepat.py adegan6.py foto 6 16.7 28.3`. Video: `python3 $KODE/adegan/cepat.py adegan6.py video` (sekitar 95 detik). Revisi sebagian: `... ulang 15.6-17.4`.
7. Di `suara/`: `python3 bunyi6.py`. Lalu dari folder kerja: `sh sambung6.sh`. Hasilnya di `hasil/`.

Waktu potongan gambar ada di baris atas `adegan6.py` dan harus sama dengan `bunyi6.py`.

Narasi: Supertonic 3, sid 9. Kalimat 2 sampai 5 direkam ulang (`rekam6b.py`) karena kurang jelas di atas musik. "Arang" ditulis "árang", "pensil" ditulis "pénsil", dan "merepotkan" ditulis "merépotkan" di naskah rekaman.

Belum dipakai: `suara/ambil/k9.wav`, "Arangnya cepat habis." (1,3 detik), cadangan jembatan yang muat di detik 0,35 sampai 1,7.
