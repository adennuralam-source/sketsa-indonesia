# Mesin render cepat

Gambarnya sama dengan cara lama, yang berubah cuma cara menghitungnya. Resolusi 1920x1080, 30 fps, crf 18, dan preset veryfast nggak diubah.

Berkas: `cepat.py`, `cepat.c`, `pangkat.c`. Ketiganya harus satu folder dengan `film.py` dan `panggung.py`, yaitu `kode/adegan/`. Butuh gcc (sudah ada di ruang kerja ini). Tanpa gcc tetap jalan, tapi secepat cara lama.

## Cara pakai

Salin tiga berkas itu dari `/mnt/project-files/produksi/episode-1/desain/kode/adegan/` ke `<folder kode>/adegan/`, lalu dari folder adegannya:

```
python3 <folder kode>/adegan/cepat.py adegan6.py foto 2 8 30.2        # foto cek ke hasil/f_<detik>.jpg, 4 sekaligus
python3 <folder kode>/adegan/cepat.py adegan6.py video                # render penuh, hasilnya v0.mp4 sampai v3.mp4
python3 <folder kode>/adegan/cepat.py adegan6.py ulang 4.7-9.5 20-21  # hitung ulang detik itu saja, sisanya dipakai lagi
sh sambung6.sh                                                # tetap seperti biasa
```

- Jangan jalankan 4 proses sendiri lagi. Satu perintah `video` sudah memakai semua inti prosesor.
- Kalau render terhenti di tengah, jalankan perintah yang sama. Potongan 2 detik yang sudah jadi dilewati.
- Kalau kode, lapisan, atau pose berubah, `video` menghitung semuanya lagi. Untuk revisi yang cuma kena sebagian detik, pakai `ulang`. `ulang` juga mengecek satu gambar di tiap potongan lain dan memberi peringatan kalau di sana ikut berubah.

## Syarat kode adegan

- Ada `DUR` (detik) dan `bingkai(n)` yang mengembalikan gambar uint8 1080x1920x3 RGB, sama seperti adegan 2 sampai 5.
- `bingkai(n)` cuma bergantung pada `n`, karena frame dihitung nggak berurutan. Jangan menyimpan keadaan dari frame sebelumnya.
- `import film as f` dan `import panggung as g` seperti biasa. `film.latar`, `film.rumput`, `film.ov`, `film.akhir`, `film.u8`, `Tempat.lapis`, `tumpuk`, `lembar`, dan `Boneka.pasang` otomatis memakai versi cepat.
- Fungsi `hangat`, `kelabu`, `kabuti`, `tempel`, dan `bayang_lembar` yang disalin utuh dari adegan 2 sampai 5 juga diganti otomatis. Kalau isinya diubah, versi adegan yang dipakai.

Untuk kode baru, fungsi ini bisa diambil langsung dengan `from cepat import ...`: `campur`, `tambah`, `kali`, `rona`, `hangat`, `kelabu`, `kabuti`, `tempel`, `bayang_lembar`, `jepit`, `warnai`, `taruh`, `halus`, `ln`, `kedip`. Yang membuat adegan lambat biasanya hitungan numpy seukuran layar penuh, jadi buat asap, kabut, dan cahaya lebar di peta seperempat ukuran lalu pasang dengan `kabuti` atau `tambah`.

## Memori

Empat proses menghitung bersamaan, dan masing-masing menyimpan gambarnya sendiri. Di shot dekat yang memakai gambar besar, memorinya bisa habis (lebih dari 15 GB) dan rendernya mati. Ini terjadi di adegan 7. Pencegahannya ada dua, dan dua-duanya dipakai di `adegan-7/kode/adegan7.py`:

1. Ganti `functools.lru_cache` dengan `simpan(batas)` untuk fungsi yang menyimpan gambar. `simpan` membatasi besarnya dalam MB, bukan jumlah gambarnya. Adegan 7 memakai 300, 480, dan 100 MB per proses.
2. Panggil `malloc_trim(0)` tiap 3 frame di awal `bingkai(n)`, supaya memori bekas gambar besar dikembalikan ke mesin. `cepat.py` sengaja menahan memori bekas supaya cepat, jadi tanpa ini memorinya bisa terus naik:

```
_LC=ctypes.CDLL(None); _HIT=[0]
def bingkai(n):
    _HIT[0]+=1; _HIT[0]%3 or _LC.malloc_trim(0)
    ...
```

Puncak memori adegan 7 turun dari lebih dari 15 GB ke 3,6 GB. Sebagai pembanding, adegan 5 tanpa pencegahan ini memuncak di 7,7 GB. Di mesin dengan memori lebih kecil, kurangi juga jumlah prosesnya: `INTI=2 python3 <folder kode>/adegan/cepat.py adegan5.py video` memuncak di 5,5 GB, tapi butuh 144 detik, bukan 93.

## Hasil ukur, 26 Desember 2026 (mesin 4 inti)

| | Cara lama | Cara cepat |
| --- | --- | --- |
| Render penuh adegan 5 (960 frame) | 160 detik | 101 detik |
| Render penuh adegan 4 (960 frame) | 248 detik | 157 detik |
| Satu frame adegan 2, satu proses | 1,05 detik | 0,30 detik |
| Satu frame adegan 3, satu proses | 1,45 detik | 0,51 detik |
| Muat awal sebelum gambar pertama | 8 detik | 2 detik |
| Revisi 6 detik di adegan 5 | 160 detik | 29 detik |

Gambar dicek di 80 frame, 20 dari tiap adegan 2 sampai 5. Beda paling besar 1 dari 255, terjadi di sekitar 0,01% piksel atau kurang. Mutu video adegan 5 dibanding gambar aslinya juga sama: PSNR 41,18 dengan cara lama dan 41,17 dengan cara cepat.

Adegan 10 sudah dirender dengan mesin ini: 975 frame dalam 99 detik.

## Tahap lain

- **Cetak pose:** `cd kode/tokoh; python3 cetakcepat.py pose6 P6 [nama ...]`. Isinya `cetakpose.py` yang dijalankan 4 sekaligus. 26 pose turun dari 9 ke 5 detik, gambarnya sama persis.
- **Tempat 3D (Blender):** tahap hitung yang paling lama, 1,5 sampai 8 menit per tempat. Prosesornya sudah terpakai penuh dan nggak ada setelan yang bisa dipercepat tanpa mengubah gambar. `use_light_tree=False` memang 20 sampai 30% lebih cepat, tapi hasilnya lebih berbintik (galat 0,79 dibanding 0,68), jadi jangan dipakai. Yang bisa menghemat: render satu per satu dengan `INTI=4` (3 proses dengan `INTI=1` membiarkan satu inti menganggur), cek komposisi dulu di ukuran kecil, dan pakai lagi tempat yang sudah dirender di adegan lain.
