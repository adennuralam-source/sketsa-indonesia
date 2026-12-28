# Status produksi: Episode 1

Terakhir diperbarui: 27 Desember 2026, sekitar pukul 03.00 WIB. Aturan dan keputusan tetap di CLAUDE.md, file ini cuma mencatat posisi kerja.

**Posisi sekarang:** adegan 1 sampai 10 sudah jadi video. Adegan 6 sampai 10 menunggu komentar Aden. Lembar 5 (pose dan tempat adegan 6–20) disetujui Aden 26 Desember 2026. Adegan 11 sampai 20 belum digarap. Revisi dari Aden sejauh ini cuma narasi adegan 4, dan itu sudah masuk ke versi 2.

**Sebelum render penuh, baca bagian "Cara render cepat" di bawah.**

## Tahapan

| Tahap | Status |
| --- | --- |
| Prompt 1, periksa naskah | Selesai. Semua usulan di `produksi/episode-1/CATATAN-NASKAH.md` sudah masuk ke EPISODE-1.md. Versi awalnya di `produksi/episode-1/EPISODE-1-versi-awal.md` |
| Prompt 2, pose adegan 1–5 | 14 pose selesai, disetujui |
| Elemen episode 1 (diminta Aden) | 33 properti, 12 tulisan dan efek, 12 tempat selesai, disetujui |
| Prompt 4, pose dan tempat adegan 6–20 | Selesai: 55 pose, kanvas, lentera, 4 tempat baru. Disetujui Aden |
| Prompt 3, adegan 1–20 | Adegan 1 sampai 10 jadi (8 dan 9 satu klip). Adegan 11 sampai 20 belum digarap. Revisi boleh dikumpulkan sampai sebelum penggabungan |
| Prompt 5, tes pertarungan | Pose bertarung sudah ada di Lembar 5. Videonya (15–20 detik) dibuat sebelum adegan 13 |
| Prompt 7, sambung episode | Belum |
| Prompt 8, judul dan thumbnail | Belum |

## Berkas

| Berkas | Ada di project? |
| --- | --- |
| CLAUDE.md (tersimpan sebagai `CLAUDE (1).md`), EPISODE-1, LORE, CERITA, KODE, PROMPT | Ada, sudah dibaca |
| SEMUA-TOKOH.png, SEMERU-DESAIN-FINAL.jpg | Ada, sudah dilihat |
| Sketsa-Indonesia.zip | Ada. Isinya kode tokoh, kode adegan, musik tes, dan lapisan Telaga Bening |
| Contoh-Gaya-Baru-Telaga-Bening.mp4 | **Nggak ada**, juga di dalam ZIP. Patokan gaya sementara: `contoh/Cuplikan-Semeru-Telaga-Bening.jpg`. Videonya bisa dibuat ulang dari `kode/adegan/buat.sh` |
| Musik-Tes-Sketsa-Indonesia.mp3 | Ada, di ZIP folder `contoh/` |

EPISODE-1.md dan CLAUDE.md di dalam ZIP masih versi lama. Yang berlaku adalah versi di folder project.

## Desain episode 1

Semua ada di `produksi/episode-1/desain/`:

| Isi | Lokasi |
| --- | --- |
| Lembar untuk dilihat | `Lembar-1-Pose-Adegan-1-5.png`, `Lembar-2-Properti.png`, `Lembar-3-Tulisan-dan-Efek.png`, `Lembar-4-Tempat.png`, `Lembar-5-Pose-dan-Tempat-Adegan-6-20.png` (versi per bagian: `Lembar-5a` sampai `Lembar-5d`) |
| Gambar transparan siap pakai | `png/` |
| Gambar tempat ukuran 1280x720 | `tempat/` |
| Kode | `kode/tokoh/`, `kode/tempat/`, dan `kode/adegan/`. Taruh di atas folder `kode/` dari ZIP |

Keputusan Aden 26 Desember 2026: desain Lembar 1 sampai 4 disetujui, sepatu bot pilihan B (tinggi). Lembar 5 disetujui di hari yang sama.

### Pose dan tempat adegan 6–20

| Awalan nama di `png/` | Tokoh | Kode |
| --- | --- | --- |
| `sm_` | Semeru 19 | `semeru19.py`, daftar `S6` |
| `sk_raut`, `sk_ujung` | Semeru Kecil | `pose6.py`, daftar `P6` |
| `bt_`, `sp_`, `sy_`, `mm_` | Bu Tum, Pak Sopir, Bu Sayur, Mas Motor | `pose6.py` |
| `pk_`, `md_`, `cr_` | Pekerja Tambang, Mandor Linggis, Coret | `pose6.py` |
| `kanvas_kosong`, `kanvas_isi`, `kanvas_merah` | Kanvas adegan 7 | `kode/adegan/kanvas.py` |

- Tempat baru di `tempat/`: `lereng_belah` (14), `dinding_akar` (17), `hutan_tumbuh` (18, 19), `danau_malam` (20B). Untuk video pakai yang berakhiran `_kosong`, tokohnya belum ditempel. Foto mentah 3D dan data jaraknya di `kode/tempat/render/`.
- Cetak satu pose: `cd kode/tokoh; python3 cetakpose.py semeru19 S6 sm_tebas` atau `python3 cetakpose.py pose6 P6 md_tusuk`. Susun lembar: `python3 lembarlanjut.py a b c d`, lalu `python3 gabung5.py`.
- `sm_kedip` sama dengan `sm_tulis`, cuma matanya merem. Dipakai untuk adegan 20B dan nggak ada di lembar.
- Skala Semeru 19 adalah .869, diukur dari SEMUA-TOKOH.png. Angka di `lembar.py` dalam ZIP (.754) bikin Semeru lebih pendek dari Bu Tum, jangan dipakai. Skala Coret .588.
- Kaki Semeru: bot di adegan 6 sampai 8, tanpa alas kaki sejak bot tertelan lumpur di adegan 8 sampai adegan 11, sandal pink sejak akhir adegan 11.

## Cara render cepat (dipakai mulai adegan 6)

Mesinnya `cepat.py`, `cepat.c`, dan `pangkat.c` di `produksi/episode-1/desain/kode/adegan/`. Salin ketiganya ke `<folder kode>/adegan/`. Kode adegan nggak perlu diubah, selama punya `DUR` dan `bingkai(n)` seperti adegan 2 sampai 5.

| Perlu apa | Perintah, dari folder adegan |
| --- | --- |
| Foto cek | `python3 <folder kode>/adegan/cepat.py adegan6.py foto 2 8 30.2` |
| Render penuh, hasilnya `v0.mp4` sampai `v3.mp4` | `python3 <folder kode>/adegan/cepat.py adegan6.py video` |
| Revisi di detik tertentu saja | `python3 <folder kode>/adegan/cepat.py adegan6.py ulang 4.7-9.5` |

- Cukup satu perintah, jangan dibagi 4 proses lagi. Kalau terhenti, jalankan perintah yang sama dan potongan yang sudah jadi dilewati. Sesudahnya `sambungN.sh` seperti biasa.
- Waktu render penuh: adegan 5 dari 160 jadi 101 detik, adegan 4 dari 248 jadi 157 detik. Revisi 6 detik di adegan 5 butuh 29 detik.
- Resolusi, fps, crf, dan preset tetap. Di 80 frame adegan 2 sampai 5, beda gambarnya paling besar 1 dari 255 di sekitar 0,01% piksel.
- **Awas memori:** di shot dekat yang memakai gambar besar, 4 proses sekaligus bisa kehabisan memori (lebih dari 15 GB, terjadi di adegan 7). Pencegahannya: batasi simpanan gambar dengan `simpan()` dan panggil `malloc_trim(0)` tiap 3 frame di `bingkai(n)`. Contohnya di `adegan-7/kode/adegan7.py`, puncaknya turun jadi 3,6 GB. Penjelasannya di `CEPAT.md`.
- Syarat kode, daftar fungsi siap pakai, dan catatan untuk cetak pose serta render tempat 3D ada di `CEPAT.md`, di folder yang sama.

## Adegan yang sudah jadi

| Adegan | Video | Status |
| --- | --- | --- |
| 1. Pulang | `produksi/episode-1/adegan-1/Adegan-01-Pulang.mp4`, 30 detik, 1920x1080, 30 fps | Selesai, Aden minta lanjut ke adegan 2 |
| 2. Anak yang menggambar semuanya | `produksi/episode-1/adegan-2/Adegan-02-Anak-yang-Menggambar-Semuanya.mp4`, 32 detik, 1920x1080, 30 fps | Selesai, belum ada komentar. Ada satu revisi ukuran, lihat "Revisi sebelum penggabungan" |
| 3. Topi yang kebesaran | `produksi/episode-1/adegan-3/Adegan-03-Topi-yang-Kebesaran.mp4`, 32 detik, 1920x1080, 30 fps | Selesai, nggak ada revisi dari Aden |
| 4. Tiga malam | `produksi/episode-1/adegan-4/Adegan-04-Tiga-Malam.mp4`, 38 detik, 1920x1080, 30 fps | Versi 2, narasinya sudah direvisi sesuai permintaan Aden. Versi pertama ada di `adegan-4/versi-1/` |
| 5. Satu pohon, satu anak | `produksi/episode-1/adegan-5/Adegan-05-Satu-Pohon-Satu-Anak.mp4`, 32 detik, 1920x1080, 30 fps | Selesai, nggak ada revisi dari Aden |
| 6. Pensil yang nggak bisa bohong | `produksi/episode-1/adegan-6/Adegan-06-Pensil-yang-Nggak-Bisa-Bohong.mp4`, 32 detik, 1920x1080, 30 fps | Menunggu komentar Aden. Cara buat ulang di `adegan-6/kode/BACA.md` |
| 7. Garis merah | `produksi/episode-1/adegan-7/Adegan-07-Garis-Merah.mp4`, 32 detik, 1920x1080, 30 fps | Menunggu komentar Aden. Cara buat ulang di `adegan-7/kode/BACA.md` |
| 8–9. Lapar dan pintu yang ikut masuk | `produksi/episode-1/adegan-8-9/Adegan-08-09-Lapar-dan-Pintu-yang-Ikut-Masuk.mp4`, 44 detik, 1920x1080, 30 fps | Menunggu komentar Aden. Cara buat ulang di `adegan-8-9/kode/BACA.md`. Gambar gerak Semeru (sekitar 1 GB) nggak disimpan, jadi dicetak ulang dulu dengan `cetak.sh`, 10 sampai 15 menit |
| 10. Alis yang salah paham | `produksi/episode-1/adegan-10/Adegan-10-Alis-yang-Salah-Paham.mp4`, 32,5 detik, 1920x1080, 30 fps | Menunggu komentar Aden. Cara buat ulang di `adegan-10/kode/BACA.md` |

### Revisi sebelum penggabungan

| Adegan | Yang dibetulkan | Status |
| --- | --- | --- |
| 2 | Perbandingan ukuran tokoh belum pas dengan SEMUA-TOKOH.png. Dibanding Ibu dan Mbah Karso, Semeru Kecil 4% kebesaran, adiknya 5% kekecilan, Bapak 2% kebesaran. Di `adegan2.py`: Semeru Kecil `1.27/1090` jadi `1.218/1090`, adiknya `1.12/1180` jadi `1.176/1180`, Bapak `1.70/1100` jadi `1.70/1126`. Sesudah itu cek lagi titik arang di punggung dan kumis Bapak, lalu render ulang dengan `cepat.py` | Belum dikerjakan |

Ukuran yang dipakai di semua adegan (meter per satuan gambar): Bapak `1.70/1126`, Mbah Karso `1.66/1126`, Ibu `1.60/1126`, Semeru Kecil `1.218/1090`, adiknya `1.176/1180`. Adegan 3 sudah memakai angka ini.

Kode dan suara tiap adegan ada di folder adegannya. Cara buat ulang adegan 1: pasang `kode/` dari ZIP, tambahkan isi `desain/kode/tokoh/`, taruh `semeru_bot.npz` di `kode/adegan/` dan gambar `desain/png/kartu_judul.png` di `kode/tokoh/pose/`. Lalu jalankan `KODE=<folder kode> python3 adegan1.py <frame awal> <frame akhir> vN.mp4` untuk 4 potongan (0-225, 225-450, 450-675, 675-900), `python3 bunyi1.py`, dan `sh sambung1.sh`.

Cara buat ulang adegan 2 (dipakai juga untuk adegan berikutnya):

1. Pasang `kode/` dari ZIP, lalu timpa dengan isi `desain/kode/`. Taruh gambar `desain/png/` dan `desain/kode/tokoh/goresan.json` di `kode/tokoh/pose/`, dan isi `adegan-2/kode/tempat/` di `kode/tempat/a2/`.
2. `KODE=<folder kode> python3 siapkan2.py` membelah gambar tempat 3D jadi lapisan.
3. `python3 adegan2.py foto <detik ...>` untuk foto cek, `python3 adegan2.py <frame awal> <frame akhir> vN.mp4` untuk 4 potongan (0-240, 240-480, 480-720, 720-960).
4. `python3 bunyi2.py`, lalu `sh sambung2.sh`.

Cara buat ulang adegan 3 ada di `adegan-3/kode/BACA.md`. Potongan Ibu memanggil makan di pintu (detik 11,65–14,55) dan `suara/panggilan-ibu.wav` dipakai lagi di adegan 16.

Catatan suara adegan 2: dua kalimat direkam ulang satu per satu (`ambil.py`) dengan ejaan "Seméru" dan "Embah Karso" supaya namanya terdengar jelas, hasilnya `ulang_umur_00.wav` dan `ambil_karso_11.wav`. Pakai ejaan itu juga di adegan berikutnya.

### Catatan untuk adegan 11

- Di `dalam_truk()` (`kode/tempat/tempat.py`), papan rak toples dan sudut kusen pintu keluar hitam pekat, kemungkinan karena dua muka 3D menempel. Adegan 10 menutupnya dengan cat lewat fungsi `rak()` di `adegan-10/kode/siapkan10.py`.
- Ruang dalam truk dari tiga sudut kamera (`lebar`, `depan`, `meja`) sudah dirender di `adegan-10/kode/tempat/` dan bisa dipakai lagi.

## Yang sudah dites

- Mesin suara narator A (Supertonic 3, nomor 9) jalan di ruang kerja ini, gratis.
- Blender (`pip install bpy`, Cycles tanpa GPU) jalan. Satu foto tempat ukuran 1280x720 butuh sekitar 2 sampai 5 menit. Render adegan 1 utuh (900 gambar, 4 proses) butuh sekitar 4 menit.
- Kode tokoh dari ZIP menghasilkan gambar yang sama persis dengan desain final (dites pada Semeru Kecil dan Ibu Kemala).

## Durasi

Total 11 menit 42 detik, 20 klip, sesudah adegan 4 dipanjangkan 6 detik. Narasi adegan yang berubah sudah diukur ulang dengan suara A, semuanya muat.

## Biaya

Rp0 sejauh ini.
