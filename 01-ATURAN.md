# Aturan Sketsa Indonesia

Versi 2, 28 Desember 2026. Mengganti CLAUDE.md, PINDAHAN.md, PROMPT.md, KODE.md, dan KONTEKS-ADEGAN-14-20.md.

## 1. Format episode

- **Durasi 8 menit.** Sasaran 8:10 sampai 8:30. Jangan di bawah 8:00, karena [iklan tengah video YouTube baru bisa dipasang di video 8 menit ke atas](https://support.google.com/youtube/answer/6175006).
- **14 sampai 16 klip** per episode, 5 sampai 60 detik per klip.
- **Tiap episode satu kasus sampai tuntas.** Penonton yang baru datang harus paham tanpa menonton episode lain.

### Peta 8 menit

Polanya diambil dari [panduan produksi MrBeast](https://gwern.net/doc/economics/advertising/2024-mrbeast-howtosucceedinmrbeastproduction.pdf): menit pertama paling menentukan, menit 1 sampai 3 langsung menunjukkan, lalu ada kejutan di sekitar menit 3 dan menit 6.

| Menit | Isi | Aturannya |
| --- | --- | --- |
| 0:00–0:15 | **Kaitan** | Gambar paling aneh dari kasus ini. Buktikan judul dan thumbnail-nya langsung |
| 0:15–0:28 | **Konteks 13 detik** | Templat yang sama di tiap episode, lihat bagian 2 |
| 0:28–0:50 | **Taruhan** | Siapa yang rugi, dan batas waktunya kapan |
| 0:50–0:55 | Judul | 5 detik, templat |
| 0:55–3:00 | **Kasus** | Kenal korbannya, demo pensil yang lucu, petunjuk kunci ditanam |
| sekitar 3:00 | **KEJUTAN 1** | Kasusnya ternyata lebih besar dari dugaan |
| 3:00–4:30 | Lawan | Ilmunya dijelaskan satu kalimat dan langsung dicontohkan. Semeru kalah |
| 4:30–5:45 | **Harga** | Ada yang hilang dan nggak kembali. Petunjuk kunci ketemu lagi |
| sekitar 5:45 | **KEJUTAN 2** | Jurus. Gambar paling besar di episode ini |
| 5:45–7:10 | Pertarungan | Tiap benturan lebih besar. Warga ikut menang |
| 7:10–8:00 | **Bayaran** | Nama atau tanda tangan ketemu, penghitung bertambah |
| 8:00–8:15 | Pancingan | Tiga gambar episode berikutnya, ruang buat kotak video |

Episode 1 nggak memakai templat konteks, karena seluruh paruh awalnya sudah asal-usul.

### Uji padat

Satu klip dipertahankan cuma kalau menjawab "ya" untuk minimal satu pertanyaan:

1. Kalau klip ini dibuang, apakah penonton jadi nggak paham?
2. Apakah taruhannya naik?
3. Apakah ada yang ditanam buat dipakai nanti?

Selain itu:

- Gambar berganti atau berubah paling lama tiap 4 detik. Di pertarungan tiap 1 sampai 2 detik.
- Nggak ada kalimat yang cuma mengulang gambar.
- Tiap klip ditutup dengan alasan buat lanjut: pertanyaan, ancaman, atau perubahan.

### Humor

- Satu kali per episode, paling lama 15 detik, dan harus jadi **demo pensil**: sesuatu yang disembunyikan ketahuan di kanvas.
- Leluconnya wajib menanam petunjuk kunci atau menjelaskan aturan cerita.
- **Dibuang:** sepatu bot, pintu warung copot, pelanggan menyerahkan dompet, sandal ditagih, perut berbunyi, dan semua lelucon berulang yang butuh episode sebelumnya.

## 2. Ramah penonton baru

- **Konteks 13 detik**, kata-katanya tetap, yang diganti cuma angkanya:
  > Semeru, satu-satunya yang selamat dari desa yang dihapus dari peta. Pensilnya nggak bisa bohong. Yang disembunyikan, muncul merah. Dia mencari lima pelakunya. Satu sudah ketemu.
- **Tiga gambar konteks**, satu per kalimat, di `aset/konteks/`: peta desa yang dihapus, pensil yang memunculkan merah, lima kartu pelaku di tali jemuran. Tiap episode cuma mengganti daftar `KETEMU` di `kode/konteks.py`.
- **Penghitung "X dari 5"** muncul di konteks dan di bayaran. Emas berarti ketemu, abu-abu berarti belum.
- **Kartu nama** tiap kali tokoh muncul pertama kali di episode itu: nama dan tugasnya, paling banyak empat kata. Contoh: BU TUM, sopir warung.
- **Aturan yang dipakai selalu disebut lagi** dalam satu kalimat. Contoh: "Penghapusnya bisa menghilangkan apa saja. Harganya, satu kenangan."
- **Paling banyak tiga istilah khas per episode.** Yang boleh diucapkan narator: Kekaisaran, Surat Izin, Buku Nama, nama jurus. Nama kerajaan rekaan nggak diucapkan sampai benar-benar dibutuhkan.
- **Dilarang** menyebut kejadian episode lain tanpa menunjukkan gambarnya.

## 3. Gaya gambar

Contohnya di `aset/CONTOH-GAYA.jpg`. Gaya 2D-nya disebut **krayon dan spidol**: warna krayon yang butirannya kelihatan, garis luar spidol hitam tebal, di atas kertas.

| | 2D, bawaan | 3D, pengecualian |
| --- | --- | --- |
| Dipakai untuk | Semua adegan cerita, dialog, kilas balik, peta, kartu, penutup | **Cuma dua:** pemandangan dan pertarungan |
| Latar | Krayon dan spidol di atas kertas, 3 lapis. Alatnya di `kode/goresan.py` | Alam sinematik |
| Batas | Paling banyak 4 warna latar per tempat | Pemandangan paling banyak 2 per episode. Pertarungan 1 tempat |
| Gerak | Gerak siap pakai, lihat bagian 5 | Gaya tarung yang disetujui 27 Desember 2026 |

- **Tokoh selalu 2D bergaris tebal** di kedua mode, jadi pergantiannya tetap terasa satu dunia.
- **Pindah dari 2D ke 3D harus punya arti:** dunia jadi besar, atau bahaya jadi nyata. Pakai satu gerakan (kabut terbuka, layar robek, jurus), bukan potong biasa.
- Tiap episode punya satu pemandangan utama yang bikin orang berhenti scroll.

**Arti warna**

| Warna | Arti |
| --- | --- |
| Merah menyala `#D8281F` | Yang disembunyikan. Selalu bercahaya, cuma ada di kanvas, surat, dan jejak |
| Emas `#FFD35D` | Yang sudah ketemu, dan semua yang digambar ulang oleh jurus |
| Abu-abu lurus | Kekaisaran |
| Hangat berwarna | Warga |

Kerah merah Semeru cuma kain, jadi nggak pernah bercahaya. Font: Londrina Solid.

## 4. Semeru, desain baru

Acuan tunggal: `aset/tokoh/SEMERU-DESAIN-BARU.jpg`. Versi transparannya `semeru-baru.png`. Jaket kuning, baju silat, dan selendang merah **nggak dipakai lagi** di mana pun.

| Bagian | Ciri | Warna |
| --- | --- | --- |
| Topi jerami | Tambalan merah putih, helai mencuat | `#FFD35D` |
| Pita | Hijau, dua awan, lambang senyum, simpul di kanan gambar | `#096340` |
| Rambut | Oranye runcing sampai rahang | `#FC8F18` |
| Wajah | Alis tebal, tiga garis di pipi kiri gambar, rona di pipi kanan gambar | kulit `#F3C585` |
| Jubah | Krem, tanpa lengan. Tiga garis cokelat: kiri utuh, kanan putus-putus | `#D9B06E`, garis `#6B3A1C` |
| Kerah | Merah polos | `#CB262C` |
| Pinggir jubah | Batik kawung cokelat krem | `#8E5C30` |
| Celana | Hitam, sebatas lutut | `#2B2B2D` |
| Sandal | Pink | `#FCA4C1` |
| Pensil | Menyilang di punggung. **Penghapus pink dan gagang lilitan putih di kiri atas, pelindung emas, ujung arang di kanan bawah** | kayu `#CD8B50` |

- **Jangan dicerminkan.** Tambalan, garis pipi, garis jubah, dan arah pensil semuanya punya sisi.
- Pensil dicabut dari gagangnya ke atas, seperti pedang. Ini kebalikan dari desain lama.
- Ciri khas sebelum bertarung: **menyibak jubah**, gagang pensilnya kelihatan.
- Lengan biasanya tersembunyi di balik jubah. Waktu keluar, lengannya telanjang sewarna kulit.
- Kepala sama persis dengan desain lama, jadi potongan kepala, ekspresi, dan pita lama tetap dipakai.
- Tokoh lain tetap mengikuti `aset/tokoh/SEMUA-TOKOH-v2.png`.

## 4b. Coret, desain baru

Acuan: `aset/LEMBAR-CORET.jpg`. Semua posenya di `aset/pose/cr_*.png`, dicetak oleh `kode/coret.py`. Coret lama yang abu-abu bergaris tipis **nggak dipakai lagi**.

- **Bentuk:** kepala berkaki, tanpa badan, seperti anak umur empat tahun menggambar orang. Jangan diberi telinga, baju, atau warna kulit manusia.
- **Warna:** kuning, toska, biru berlapis, karena krayonnya habis di tengah jalan. Lengan jingga, kaki merah muda.
- **Selalu ada:** jambul hitam, dua garis di pipi kanan gambar, satu gigi, dan pinggiran kertas putih seperti habis digunting. Pinggirannya bikin dia tetap kebaca di latar gelap dan 3D.
- **Perasaan:** ekornya berubah warna. Jingga senang, merah muda kaget, biru sedih, ungu takut. Jambulnya layu kalau sedih atau takut. Merah menyala nggak pernah dipakai.
- **Berubah bentuk:** panah, payung, tanda tanya. Warna, jambul, dan garis pipinya selalu ikut.
- **Di halaman buku** dia belum berwarna (`cr_sketsa`). Warnanya menyala waktu melompat keluar.
- Tingginya sekitar 45% Semeru.

## 5. Hemat token

Urutannya dari yang paling menghemat.

1. **Baca sedikit.** Untuk mengerjakan satu klip, cukup baca berkas ini dan naskah episodenya. LORE dan MUSIM-1 cuma buat menulis naskah.
2. **Adegan 2D ditulis sebagai data, bukan kode baru.** Satu mesin 2D, tiap klip satu berkas JSON: latar, tokoh, pose, gerak, waktu.
3. **Bank pose Semeru, 16 buah, digambar sekali.** Cerita: berdiri, jalan, kaget, menunduk, melukis, menunjuk, menulis, tampak belakang. Tarung: sibak jubah, tebas atas, tebas bawah, tangkis, menahan beban, menghapus, jatuh, jurus. Pose baru cuma kalau 16 itu benar-benar nggak cukup.
4. **Gerak siap pakai, 10 buah:** napas, kedip, masuk, keluar, jalan, kaget, menoleh, menunjuk, gemetar, melompat.
5. **Tempat 3D dirender sekali, lalu dipakai ulang.** Kamera digerakkan di atas hasilnya. Jangan memanggil Blender per klip.
6. **Periksa sekali.** Satu lembar 6 foto ukuran kecil per klip. Satu putaran perbaikan buat 2D, dua buat pertarungan. Nggak ada tabel nilai.
7. **Laporan pendek.** Kirim MP4 dan satu kalimat soal tambahan di luar naskah. Nggak ada ZIP per klip, kodenya langsung ke repository.
8. **Satu thread per bagian** (pembuka, kasus, tarung, penutup), bukan satu thread per klip.

**Yang nggak dikorbankan:** 1920x1080, 30 fps, crf 18, suara -15 LUFS, tokoh bergerak per potongan badan, kaki menempel ke tanah.

## 6. Suara

- Narator suara A, Supertonic 3 nomor 9, untuk semua tokoh. Setelannya di `kode/narator.py`.
- Rekam dan ukur narasi **sebelum** menggambar. Total narasi per episode 6 sampai 6,5 menit.
- Jeda antarkalimat 0,3 sampai 0,5 detik. Hening panjang cuma sebelum jurus dan sesudah kehilangan.
- Tiap kalimat dicek pengenal ucapan di hasil campuran. Rekam ulang yang nggak terbaca.
- Musik dibuat dari kode, sekitar 4 dB di bawah narasi.

## 7. Isi

- Fiksi dan fakta dipisah. Fakta yang disebut harus nyata, dicek lagi sebelum rekaman, dan diberi sumber di deskripsi.
- Jangan pakai nama, wajah, atau logo pejabat, partai, dan perusahaan asli.
- Tokoh, kostum, jurus, dan musik milik sendiri. Jangan meniru anime yang sudah ada.
- Pertarungan intens tanpa darah. Bencana ditunjukkan lewat warganya, bukan korbannya.
- Bendera merah putih selalu utuh dan bersih. Untuk sponsor dan merchandise pakai topi tanpa tambalan.
- Pakai cara gratis. Kalau ada biaya, tanya Aden dulu.

## 8. Repository

Acuan semua berkas: GitHub [adennuralam-source/sketsa-indonesia](https://github.com/adennuralam-source/sketsa-indonesia). Google Drive nggak dipakai.

```
CLAUDE.md   01-ATURAN.md   02-LORE.md   03-MUSIM-1.md   STATUS.md
naskah/     EPISODE-01.md ...
aset/       tokoh/  pose/  benda/  konteks/  tempat-3d/  font/  CONTOH-GAYA.jpg  LEMBAR-CORET.jpg
kode/       narator.py, musik.py, goresan.py, coret.py, konteks.py, contoh_gaya.py, potong_semeru.py
episode/01/ naskah rekaman, waktu tiap kalimat, narasi kasar
arsip/v1/   semua berkas versi 1, cuma buat diambil bagiannya
```

- Kalau berkas di project Claude beda dengan di GitHub, GitHub yang benar.
- Selesai bekerja: commit hasilnya dan perbarui `STATUS.md` di commit yang sama. Pesan commit bahasa Indonesia, satu baris.
- **MP4 dan ZIP besar jangan di-commit.** Taruh di Releases, satu rilis per episode, karena GitHub menolak berkas di atas 100 MB dan riwayatnya nggak bisa mengecil lagi.
- Berkas lama jangan dihapus, pindahkan ke `arsip/`.
