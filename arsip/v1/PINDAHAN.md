# Pindahan Sketsa Indonesia ke Claude kantor

Baca berkas ini paling dulu. Claude di akun baru nggak bisa melihat chat, thread, memori, atau instruksi project yang lama, jadi semua yang penting ditulis di sini atau di berkas yang disebut di sini.

Keadaan per 27 Desember 2026. Perbarui bagian 2, 7, dan 9 setiap selesai bekerja.

**Kalau isi berkas berbeda, urutannya:** pesan terbaru Aden, lalu `PINDAHAN.md`, `CLAUDE.md`, `EPISODE-N.md`, `STATUS.md`, `LORE.md`, `CERITA.md`. Berkas .md di dalam `Sketsa-Indonesia.zip` versi lama, jangan dipakai.

## 1. Ringkasnya

- Sketsa Indonesia adalah seri animasi YouTube tentang Semeru, pelukis keliling yang membongkar bencana yang ditutupi Kekaisaran. Satu narator untuk semua tokoh.
- Alamnya 3D sinematik dari Blender, tokohnya 2D bergaris hitam tebal. Semuanya dibuat dengan kode Python, gratis, jalan di CPU.
- Musim awal berisi 10 episode, 10 sampai 15 menit per episode. Episode 1 punya 20 adegan, total sekitar 11 menit 42 detik, dibuat per klip lalu disambung.
- Pekerjaan berikutnya adalah **adegan 11 episode 1**. Jangan mengulang adegan yang sudah jadi.

## 2. Posisi sekarang

| Adegan | Durasi | Status | Berkas di `produksi/episode-1/` |
| --- | --- | --- | --- |
| 1. Pulang | 30 dtk | Jadi | `adegan-1/` |
| 2. Anak yang menggambar semuanya | 32 dtk | Jadi, ada revisi ukuran tokoh (bagian 9) | `adegan-2/` |
| 3. Topi yang kebesaran | 32 dtk | Jadi | `adegan-3/` |
| 4. Tiga malam | 38,3 dtk | Jadi, versi 2 dengan narasi hasil revisi Aden | `adegan-4/` |
| 5. Satu pohon, satu anak | 32 dtk | Jadi | `adegan-5/` |
| 6. Pensil yang nggak bisa bohong | 32 dtk | Jadi, menunggu komentar Aden | `adegan-6/` |
| 7. Garis merah | 32 dtk | Jadi, menunggu komentar Aden | `adegan-7/` |
| 8 dan 9. Lumpur dan pintu warung | 44 dtk | Jadi satu klip, menunggu komentar Aden | `adegan-8-9/` |
| 10. Alis yang salah paham | 32,5 dtk | Jadi, menunggu komentar Aden | `adegan-10/` |
| 11 sampai 20B | sekitar 6,5 menit | Belum dibuat. Pose dan tempatnya sudah digambar dan disetujui | `desain/` |

**Urutan berikutnya:**

1. Adegan 11, lalu 12.
2. Tes pertarungan 15 sampai 20 detik dari adegan 14 (Prompt 5 di `PROMPT.md`). Posenya sudah disetujui, jadi langsung ke tahap 2. Tunggu persetujuan Aden sebelum adegan 13.
3. Adegan 13 sampai 20B berurutan.
4. Revisi yang dikumpulkan (bagian 9), lalu sambung episode (Prompt 7), lalu judul dan thumbnail (Prompt 8).

## 3. Yang sudah diputuskan Aden

Jangan ditanya ulang dan jangan diubah.

- Wajah, baju, warna, dan ukuran semua tokoh sudah final di `SEMUA-TOKOH.png` dan `SEMERU-DESAIN-FINAL.jpg`.
- Narator suara A (Supertonic 3, nomor 9), satu suara untuk semua tokoh.
- Naskah 20 adegan di `EPISODE-1.md` sudah disetujui, termasuk semua usulan di `CATATAN-NASKAH.md`.
- Desain Lembar 1 sampai 5 disetujui: pose adegan 1 sampai 20, properti, tulisan, efek, dan tempat. Sepatu bot memakai pilihan B, yang tinggi.
- **Tiap adegan harus nyambung dari adegan sebelumnya**, lewat kalimat atau gambar. Ini teguran Aden di adegan 4.
- **Ucapan narasi harus jelas.** "Malam pertama, api" ditolak karena terlalu pendek dan nggak terdengar jelas.
- Render boleh dipercepat asal kualitas gambarnya nggak turun.
- Revisi adegan lama boleh dikumpulkan dan dikerjakan sebelum penggabungan.
- Cerita berurutan dari pengenalan, nggak lompat ke pertarungan.
- Pakai cara gratis. Kalau ada biaya, tanya dulu. Sejauh ini Rp0.

**Bagian `CLAUDE.md` yang sudah ketinggalan:**

| Di `CLAUDE.md` | Keadaan sebenarnya |
| --- | --- |
| Acuan gaya `Contoh-Gaya-Baru-Telaga-Bening.mp4` | Videonya nggak pernah ada di project. Acuannya sekarang adalah video adegan 1 sampai 10 yang sudah jadi |
| Bagian 10, "Yang belum ada" | Pose episode 1, efek, tulisan bunyi, kartu jurus, dan semua tempat episode 1 sudah ada di `desain/` |
| Bagian 10, cara membuat video dengan `film.py` | Mulai adegan 2 memakai `panggung.py`, dan render memakai `cepat.py`. Lihat bagian 5 |
| Bagian 12, langkah berikutnya | Diganti bagian 2 di berkas ini |
| Drive lewat Composio | Berlaku hanya kalau konektornya ada di akun baru. Kalau nggak ada, simpan di project |

## 4. Standar kualitas

Klip baru harus kelihatan dan terdengar seperti dibuat bersama adegan 1 sampai 10. Sebelum mulai, tonton atau ambil foto dari dua klip: adegan tepat sebelumnya, dan adegan lain di tempat yang mirip.

**Setelan yang nggak boleh berubah**

| Bagian | Nilai |
| --- | --- |
| Gambar | 1920x1080, 30 fps, H.264, yuv420p, crf 18, preset veryfast, bt709 |
| Suara | AAC 192 kbps, 44,1 kHz, stereo, -15 LUFS |
| Musik | Sekitar 4 dB di bawah narasi, terasa di jeda |

**Gambar**

- Tokoh bergerak per potongan badan: kepala, badan, lengan, kaki. Jangan menggeser satu gambar utuh.
- Tiap gerakan punya ancang-ancang, gerak lanjutan di rambut atau baju, dan perubahan kecepatan. Mata berkedip.
- Tempat 3D dibelah jadi lapisan supaya bergeser waktu kamera bergerak. Zoom awal 1,03 sampai 1,06, bukan 1,0.
- Selalu ada yang hidup: angin, air, awan, debu, atau uap.
- Cahaya di tokoh searah dengan sumber cahaya di tempatnya. Potongan lengan dan benda kecil dipasang tanpa garis cahaya (rim 0), supaya sambungan bahunya nggak kelihatan.
- Baju krem Semeru Kecil jadi seperti kulit kalau kena warna cahaya yang terlalu hangat. Di adegan 4 dipakai tint (.98, .87, .80).
- Semeru dan Bu Tum nggak boleh dicerminkan.
- Kartu layar penuh dicetak 1920x1080 dan dipasang tanpa penskalaan.
- Merah terang hanya untuk hal yang disembunyikan. Di episode 1, merah pertama muncul di adegan 7.

**Ukuran tokoh**, dalam meter per satuan gambar:

| Tokoh | Nilai |
| --- | --- |
| Bapak | 1.70/1126 |
| Mbah Karso | 1.66/1126 |
| Ibu | 1.60/1126 |
| Semeru Kecil | 1.218/1090 |
| Adiknya | 1.176/1180 |
| Semeru 19 | .869 x 1.70/1126 |
| Bu Tum, Pak Sopir, Bu Sayur, Mas Motor | 1.02, 1, .95, .98, masing-masing x 1.70/1126 |

Skala Coret .588. Angka .754 untuk Semeru di `lembar.py` dalam ZIP salah.

**Narasi**

- Tulis ejaan khusus di naskah rekaman saja: "Seméru", "Embah Karso", "árang", "pénsil", "merépotkan".
- Kalimat yang diawali nama direkam dengan koma: "Seméru, nggak menangis."
- Kalimat dua atau tiga kata sering nggak jelas. Rekam bersama kalimat sebelahnya lalu potong, atau rekam 10 kali di tempo .80 sampai .84 dan pilih yang terbaik.
- Cek ucapan dengan Whisper small dan base, pada suara bersih **dan** pada hasil campuran. Tetap minta Aden mendengarkan, karena alat bukan telinga.
- Jangan pakai loudnorm satu langkah untuk campuran akhir, musiknya jadi naik turun. Pakai pola `sambung10.sh`: penguatan tetap lalu limiter.

**Sebelum klip dikirim**

- [ ] Daftar cek di `EPISODE-1.md` bagian 8 lolos.
- [ ] Foto awal, tengah, dan akhir dibandingkan dengan `SEMUA-TOKOH.png` dan klip sebelumnya.
- [ ] Gambar terakhir klip sebelumnya nyambung ke gambar pertama klip ini: tempat, waktu hari, pakaian, dan barang di tangan.
- [ ] Semua kalimat narasi terbaca benar oleh Whisper di hasil campuran.
- [ ] Nggak ada rahasia di bagian 6 yang bocor.
- [ ] Kode, suara, pose, tempat, dan `BACA.md` tersimpan di folder adegannya.

## 5. Cara menjalankan produksi

**Yang dibutuhkan:** Claude dengan ruang kerja yang bisa menjalankan kode, misalnya Claude Code di web, bukan chat biasa tanpa ruang kerja. Yang dipakai sejauh ini: Linux, Python 3.13, 4 inti CPU, memori sekitar 16 GB, gcc, ffmpeg, dan Google Chrome di `/usr/bin/google-chrome`. Jaringannya perlu bisa membuka pypi.org, files.pythonhosted.org, dan github.com beserta tempat unduhannya.

```
pip install bpy OpenEXR opencv-python-headless numpy scipy soundfile pillow cairocffi playwright sherpa-onnx pyworld

# suara narator (129 MB) dan pengenal ucapan (639 MB dan 208 MB)
U=https://github.com/k2-fsa/sherpa-onnx/releases/download
curl -LO $U/tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2
curl -LO $U/asr-models/sherpa-onnx-whisper-small.tar.bz2
curl -LO $U/asr-models/sherpa-onnx-whisper-base.tar.bz2
```

**Memasang berkas:**

1. Buka semua `Paket-*.zip` di satu folder yang sama. Jalurnya sudah lengkap, jadi hasilnya langsung folder project yang utuh. Taruh `Sketsa-Indonesia.zip` di folder itu tanpa dibuka.
2. `sh alat/pasang.sh <folder project> <folder kode baru> 6 10` menyusun folder kode siap pakai. Angka di belakang adalah adegan yang potongannya mau dipakai lagi. Berkas `.bag01`, `.bag02` disatukan otomatis di sini.
3. `export KODE=<alamat lengkap folder kode>`, lalu ikuti `BACA.md` di folder adegan.

**Uji pertama di akun baru:** buat ulang satu foto adegan 10 di detik 13, lalu bandingkan dengan videonya. Kalau sama, ruang kerjanya siap.

```
cp <folder project>/produksi/episode-1/adegan-10/kode/*.py . && python3 siapkan10.py
python3 $KODE/adegan/cepat.py adegan10.py foto 13        # hasilnya hasil/f_13.jpg
```

**Urutan satu adegan:** rekam narasi dan ukur waktunya, siapkan pose dan tempat, susun gerak mengikuti waktu tiap kalimat, foto cek, render penuh, bunyi dan musik, sambung, cek, simpan. Pakai kode adegan 10 sebagai contoh karena paling baru.

**Render:** `cepat.py adeganN.py video` untuk klip penuh, `ulang 4.7-9.5` untuk detik tertentu. Penjelasannya di `desain/kode/adegan/CEPAT.md`.

- `bingkai(n)` hanya boleh bergantung pada `n`, karena gambar dihitung nggak berurutan.
- Shot dekat dengan gambar besar bisa menghabiskan memori lebih dari 15 GB. Batasi simpanan gambar dan panggil `malloc_trim(0)` tiap 3 gambar, contohnya `simpan()` di `adegan-7/kode/adegan7.py`. Puncaknya turun ke 3,6 GB dengan hasil yang sama.

**Yang bisa dipakai lagi:**

| Dari | Isi | Cocok untuk |
| --- | --- | --- |
| `adegan-10/` | Ruang dalam truk dari tiga sudut, potongan Bu Tum, Semeru, dan tiga pelanggan. Pakai lewat `siapkan10.py`, karena render mentahnya punya bagian rak yang hitam | Adegan 11 |
| `adegan-6/` | Semeru 19 per potongan, tampak belakang, pensil besar dekat, buku gambar, tangan menggambar | 11 sampai 20 |
| `adegan-8-9/` | Truk Bu Tum dari luar dengan roda berputar dan pintu terpisah, dinding dalam truk, jalan lebar, tepi danau, lumpur, burung pindah, debu, serpihan kayu, tulisan bunyi. Bunyi klakson, perut, dan musik jenaka di `bunyi89.py`. Jalankan `pasang.sh` dengan angka 1 dulu, lalu ikuti `BACA.md` di folder itu. `cetak.sh` wajib selesai sebelum foto atau `coba.sh`, karena daftar gambarnya dibuat di situ | 11, 12, dan truk di episode 2 dan seterusnya |
| `adegan-7/` | Danau senja, siang, hujan, malam. Garis merah merambat, jalan berkabut, papan larangan, tiga nisan di lukisan | 12, 20 |
| `adegan-4/` | Api, asap, bara, hujan, kilat, percik, goyang kamera, lumpur, siluet warga berlari, longsor 3D (`efek4.py`) | 13 sampai 19 |
| `adegan-3/` | Ibu memanggil makan di pintu, detik 11,65 sampai 14,55. Motif panggilannya `suara/panggilan-ibu.wav` | 16, gambarnya **tanpa suara** |
| `adegan-1/` | Tepi danau sekarang, Semeru dengan bot, kanvas | 20 |
| `desain/` | Semua pose, properti, efek, tulisan bunyi, kartu jurus, dan tempat episode 1 | Semua |

**Effort yang disarankan:** Extra untuk naskah, pose baru, tes pertarungan, dan adegan 13 sampai 19. High untuk adegan biasa. Medium untuk ganti teks, warna, atau suara. Adegan 3 sampai 10 dikerjakan dengan Extra, jadi menurunkannya ke Medium untuk membuat adegan baru berisiko menurunkan kualitas.

**Kalau dikerjakan paralel:** satu thread per klip dan satu orang atau thread saja yang mengubah `STATUS.md`. Batas pemakaian pernah habis dua kali waktu 4 sampai 5 thread jalan bareng, jadi 3 sekaligus lebih aman.

## 6. Rahasia yang nggak boleh bocor

| Rahasia | Boleh terlihat | Baru dibuka |
| --- | --- | --- |
| Coret adalah adik Semeru, sekaligus naratornya | Jambul dan dua garis pipi yang sama, tanpa dibahas | Narator keceplosan bilang "kakak" sekali di akhir episode 10. Nama aslinya di episode terakhir |
| Nama Lintang | Cukup "adiknya" | Episode terakhir |
| Tiga garis di pipi Semeru | Gambarnya saja | Babak 2, 4, dan 5 |
| Bu Tum bekas juru stempel yang mengecap penghapusan desa | Tangan gemetar atau berhenti sebentar | Belum ditentukan, jadi tanya Aden |
| Penyebab kebakaran | Nggak ada | Adegan 12 episode 1 |
| Gambar Semeru umur 7 dipakai sebagai bukti lereng aman | Muncul di episode 10 tanpa penjelasan | Babak 5 |

Narator selalu menyebut Semeru "dia" dan Coret "coretan itu" atau namanya.

## 7. Buku kesinambungan

### Ujung tiap adegan yang harus nyambung

| Dari | Keadaan di akhir | Yang harus diteruskan |
| --- | --- | --- |
| 7 ke 8 | Semeru di jalan berkabut, di depan papan DILARANG MASUK | Sudah jadi: dia melewati papan itu dengan sisa kabut |
| 9 ke 10 | Pintu menempel di punggung Semeru, gagangnya di sisi kanan layar. Tiga pelanggan kelihatan sebagai bayangan | Sudah jadi: posisi pintu dan pelanggannya sama |
| 10 ke 11 | Senja, dalam truk. Pintu masih di punggung Semeru, dompet dan jam masih di tangannya, Mas Motor sudah mengambil lagi gorengannya. Bon pintu 35.000 "BELUM LUNAS" dipegang Bu Tum | Barang pelanggan dikembalikan atau ditaruh, pintu dilepas, baru dia makan |
| 11 ke 12 | Semeru memakai sandal pink dan berjalan ke lereng yang dilarang Bu Tum | Hari sudah malam, kabut, papan larangan dari adegan 7 |
| 12 ke 13 | Tiga nisan di bibir lubang, satu miring | Nisan yang sama jadi sasaran Mandor |
| 16 ke 17 | Suara ibunya hilang dari ingatannya | Narasi 17: "Semua yang masih tersisa, dia ingat!" |
| 19 ke 20A | Dahan menutup mulut tambang, linggis patah | Hutan memudar, lubang tetap tertimbun, Mandor lari |
| 20B ke episode 2 | Coret sudah keluar dari buku. Bu Tum menagih sandal dari truk | Episode 2 dibuka dengan Semeru menumpang truk Bu Tum bersama Coret |

**Kaki Semeru di episode 1:** bot tinggi di adegan 1, 6, 7, dan awal 8. Botnya ditelan lumpur di klip 8 dan 9 (detik 6,2 dan 9,6), jadi dia nyeker sampai adegan 11. Lalu sandal pink sejak akhir adegan 11 dan seterusnya di semua episode.

### Keadaan yang terbawa dari episode ke episode

Diambil dari `EPISODE-1.md`, `CERITA.md`, dan `LORE.md`. Episode 2 sampai 10 masih garis besar, jadi cocokkan lagi waktu naskahnya disetujui.

| Ep | Surat Izin | Buku Nama | Harga yang dibayar | Kru dan utang | Pancingan |
| --- | --- | --- | --- | --- | --- |
| 1 | Tanda tangan 1: Mandor | Mbah Karso | Suara ibu memanggil makan hilang selamanya | Coret muncul. Utang pintu 35 ribu, sandal dipinjam | Empat tanda tangan tersisa |
| 2 | Tanda tangan 2: Juragan | | Luka | Naik truk Bu Tum. Utang jadi 43 ribu, dianggap lunas sebentar, lalu utang lagi | Bu Tum gemetar melihat kertas itu |
| 3 | | Pak Giman | Rasa masakan ibu hilang | | Petugas berwajah stempel |
| 4 | Bentuk stempel sama dengan gosokan di surat | | | | Siapa yang menggosok tanda tangan |
| 5 | | Tiga belas penambang | Pensil memendek satu jengkal, permanen | Selendang penuh motif baru | |
| 6 | Batu Getih dikirim ke Andala | | | Talang bergabung | Kakak Talang nggak pulang, Semeru diam |
| 7 | | Satu kampung di dasar danau | Ujung jari luka | Truk bisa jadi rakit | |
| 8 | Bukti tanda tangan warga Telaga Bening dipalsukan | | Pundak robek | | Warga nggak pernah setuju |
| 9 | Alamat menara Tuan Besar | | Batang pensil sempat terbakar | | Pemegang izin naik pangkat |
| 10 | Tanda tangan 3: Tuan Besar | | Pensil diserut lagi | Berlayar ke timur | Benang emas di ujung pensil. Sisa dua: Raja Lawu dan Kaisar |

**Aturan yang gampang terlupa:**

- Kenangan yang sudah dihapus nggak pernah kembali. Semeru nggak boleh mengingat suara ibunya memanggil makan di episode mana pun sesudah episode 1.
- Pensil yang memendek tetap pendek. Gambar pensil sejak episode 6 harus lebih pendek satu jengkal.
- Dia baru punya tiga garis pipi sampai akhir musim ini. Garis keempat mematikan pensilnya.
- Jurus Gambar Ulang cuma memunculkan yang pernah benar-benar ada, dan kuncinya harus ditanam di awal episode.
- Tiap episode menghasilkan nama korban atau bukti pelaku, punya satu adegan komedi sebelum ancaman, dan sandal pink ditagih lagi.

**Kalau `CERITA.md` cerita 1 berbeda, pakai `EPISODE-1.md`.** Contohnya, Mandor lari, bukan jatuh ke mulut tambang.

## 8. Cara memulai episode baru

Mulai episode 2 setelah episode 1 disambung dan disetujui.

1. Baca bagian 6 dan 7 di sini, cerita episodenya di `CERITA.md`, dan tokohnya di `LORE.md`.
2. Tulis `EPISODE-N.md` dengan susunan yang sama persis seperti `EPISODE-1.md`: inti, yang nggak boleh bocor, tokoh dan pose, tempat, 20 sampai 30 adegan dengan gambar dan narasi, musik, urutan kerja, daftar cek.
3. Tambahkan dua hal di bagian awal: **keadaan masuk** (dari tabel bagian 7) dan **keadaan keluar**.
4. Tulis kalimat atau gambar jembatan untuk tiap pergantian adegan. Rekam kasar narasinya dan ukur durasinya sebelum minta persetujuan.
5. Setelah naskah disetujui, gambar pose, properti, dan tempat baru dalam satu lembar, lalu minta persetujuan lagi. Tokoh yang belum digambar, misalnya Pak Mitro, Juragan Timbang, dan Pak Giman, butuh desain baru.
6. Buat satu adegan sampai jadi sebagai patokan, minta komentar, baru lanjut paralel.
7. Simpan di `produksi/episode-N/` dengan susunan folder yang sama.

Di akhir episode, perbarui tabel bagian 7 sesuai yang benar-benar jadi di video.

## 9. Yang masih terbuka

**Menunggu jawaban Aden:**

| Hal | Pilihan |
| --- | --- |
| Adegan 4: di malam kedua dan ketiga masih ada rumah berlampu, padahal narasinya bilang seluruh desa terbakar | Padamkan lampunya, atau biarkan |
| Adegan 6: jembatan dari adegan 5 cuma lewat gambar | Biarkan, atau tambah kalimat "Arangnya cepat habis." yang sudah direkam di `adegan-6/suara/ambil/k9.wav` |
| Adegan 7: ada tambahan kilasan tiga tahun dan tiga nisan di lukisan | Pakai, atau hapus |
| Adegan 8 dan 9: ada tambahan burung pindah membawa rumahnya, truk kebablasan lalu mundur, dan bayangan pelanggan di akhir | Pakai, atau hapus |
| Adegan 8: jembatan dari adegan 7 cuma lewat gambar | Biarkan, atau tambah kalimat "Semeru membaca papannya sampai habis. Lalu dia lewat sampingnya." yang belum direkam |
| Adegan 10: ada tambahan tiga kartu foto Semeru, lahir, kecil, sekarang | Pakai, atau hapus |
| Nama Telaga Bening, delapan pulau, ibu kota, Ibu Kemala, dan Bapak Wira masih tercatat sebagai usulan di `CLAUDE.md` | Telaga Bening sudah diucapkan narator di adegan 2 dan tertulis di peta adegan 5, jadi menggantinya berarti mengulang dua klip itu |

**Revisi sebelum penggabungan:**

- Adegan 2, ukuran tokoh di `adegan2.py`: Semeru Kecil `1.27/1090` jadi `1.218/1090`, adiknya `1.12/1180` jadi `1.176/1180`, Bapak `1.70/1100` jadi `1.70/1126`. Cek lagi titik arang di punggung dan kumis Bapak, lalu render ulang.
- Adegan 1: kata "jernih sekali" agak menempel. Rekam ulang kalau Aden merasa terganggu.

**Perlu diputuskan waktu menulis naskahnya:**

- Episode 5 dan `LORE.md` bilang selendang bertambah motif tiap ada nama baru, sedangkan desain Semeru sudah dikunci. Minta persetujuan Aden dulu.
- `LORE.md` bilang pita hijau cuma lepas di klimaks, dan di `CERITA.md` pita itu sudah lepas di episode 10. Pastikan apakah episode 10 memang klimaks yang dimaksud.

## 10. Berkas yang dibawa

Simpan semuanya di laptop dulu, lalu unggah ke project baru. Tiap paket di bawah 28 MB karena batas berkas project adalah 30 MB.

| Urutan | Berkas | Kegunaan |
| --- | --- | --- |
| 1 | `Paket-dokumen.zip` | Semua .md, dua gambar desain tokoh, folder `alat/`. Buka di laptop, lalu unggah .md dan gambarnya satu per satu supaya bisa langsung dibaca |
| 2 | `Sketsa-Indonesia.zip` | Kode dasar, gambar tokoh, font, musik |
| 3 | `Paket-desain-*` | Pose, properti, efek, tempat |
| 4 | `Paket-adegan-10-*`, `Paket-adegan-8-9-*`, `Paket-adegan-6-*`, `Paket-adegan-1-*` | Untuk mulai adegan 11 |
| 5 | `Paket-adegan-7-*`, `Paket-adegan-4-*`, `Paket-adegan-3-*` | Untuk adegan 12 sampai 20 |
| 6 | `Paket-adegan-2-*`, `Paket-adegan-5-*` | Hanya untuk revisi |
| 7 | MP4 tiap adegan | Acuan gaya dan bahan penggabungan |

MP4 adegan 1 (34,6 MB), adegan 4 (69,8 MB), dan adegan 8 dan 9 (35,7 MB) lewat dari batas 30 MB. Lampirkan ketiganya langsung di chat, batasnya 500 MB per berkas, dan simpan juga di laptop.

Setelah ada klip baru, bungkus lagi dengan `python3 alat/bungkus.py <folder project> <folder hasil> adegan-11`.

## 11. Teks untuk ditempel

**Instruksi project di Claude kantor:**

```
Baca PINDAHAN.md dulu, lalu CLAUDE.md, EPISODE-1.md, STATUS.md, dan LORE.md. Lihat SEMUA-TOKOH.png. Kalau isi berkas berbeda, ikuti urutan di awal PINDAHAN.md.

Aturan utama:
- Alam 3D sinematik, tokoh 2D bergaris tebal. Acuannya video adegan 1 sampai 10 yang sudah jadi.
- Desain tokoh sudah final. Jangan ubah wajah, baju, warna, atau ukurannya.
- Narator suara A, satu suara untuk semua tokoh. Ucapannya harus jelas.
- Tiap adegan harus nyambung dari adegan sebelumnya, dan tiap episode dari episode sebelumnya. Pakai buku kesinambungan di PINDAHAN.md bagian 7.
- Ikuti standar kualitas di PINDAHAN.md bagian 4. Jangan turunkan setelan render.
- Jangan bocorkan rahasia di PINDAHAN.md bagian 6.
- Pakai cara gratis. Kalau ada biaya, tanya dulu.
- Bahasa Indonesia santai, gue/lo, jawaban singkat.
- Setiap selesai satu adegan, simpan kode dan suaranya, lalu perbarui STATUS.md dan PINDAHAN.md bagian 2, 7, dan 9.
```

**Pesan pertama:**

```
Kita lanjut dari project lama. Baca PINDAHAN.md sampai habis.

1. Cek berkas yang ada dan sebutkan yang kurang.
2. Pasang ruang kerjanya, lalu jalankan uji pertama di bagian 5. Tunjukkan hasilnya bersebelahan dengan video adegan 10.
3. Rekam satu kalimat dengan suara A supaya gue bisa cek suaranya masih sama.
4. Ceritakan posisi terakhir dan rencana adegan 11 dalam beberapa kalimat, lalu tunggu gue bilang mulai.
```

**Setiap mulai adegan:**

```
Kerjakan adegan X dari EPISODE-1.md sampai jadi MP4, ikuti PINDAHAN.md bagian 4 dan 5. Mulai dari gambar terakhir adegan sebelumnya. Kirim MP4 dan sebutkan tambahan yang nggak ada di naskah.
```

**Setiap menutup chat:**

```
Simpan semua kode, pose, tempat, suara, dan MP4 yang baru. Perbarui STATUS.md dan PINDAHAN.md bagian 2, 7, dan 9, lalu bungkus adegan yang baru dengan alat/bungkus.py.
```
