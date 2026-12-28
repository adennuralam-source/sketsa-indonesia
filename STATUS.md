# Status

Terakhir diperbarui: 28 Desember 2026.

**Posisi:** Episode 2 "Tujuh Tangan" selesai, 8 menit 9 detik. Menunggu komentar Aden.

## Episode 2

| Bagian | Status |
| --- | --- |
| Naskah, 17 adegan (`naskah/EPISODE-02.md`) | Jadi |
| Narasi final (`episode/02/suara/`) | Jadi. Tiap kalimat dicek ulang di campuran akhir |
| Gambar, musik, bunyi, sambungan | Jadi |
| Thumbnail (`episode/02/thumbnail.png`) | Satu versi |
| Deskripsi YouTube | Belum |

- **Adegan 1** memakai klip 1 Episode 1, keputusan Aden. Klip 2 "Garis merah" nggak dipakai di Episode 2.
- **MP4** dikirim di chat dalam dua bagian, karena berkas utuhnya 499 MB dan melewati batas kirim. Dua bagian itu tinggal ditempel berurutan. Tempat simpannya Releases, rilis `episode-02`, diunggah Aden.
- Merakit ulang dari nol: `python3 episode/02/kode/buat.py`. Tiap bagiannya sudah dites, tapi belum pernah dijalankan sekali jalan sampai habis.

## Alat yang dipakai lagi di episode berikutnya

| Berkas | Isinya |
| --- | --- |
| `episode/02/kode/mesin.py` | Mesin adegan: kamera, tokoh per potongan badan, label, debu, garis kecepatan, retakan, render |
| `episode/02/kode/latar.py` | Sawah, warung, timbangan, lumbung, gudang, cap, kartu pelaku, tangan merah |
| `episode/02/kode/gudang3d.py` | Tempat 3D digabung dengan tokoh 2D: cahaya, asap, timbangan raksasa |
| `aset/pose/warga/` | Pak Mitro, Juragan, Bu Tum, tiga tetangga, anak Bromo, penunggang. Terpisah kaki, badan, dan raut |
| `aset/tempat-3d/ep02/`, `kode/blender/` | Sawah terasering, gudang dalam dan luar, lumbung, beserta cara membuatnya di Blender |
| `kode/semeru.py` | Semeru depan (biasa, kedip, kaget, sedih, meringis) dan belakang |
| `kode/bunyi.py`, `episode/02/kode/bunyi_ep.py` | Alat musik dan bunyi per adegan |
| `kode/danau.py` | Pemandangan 3D danau, versi hidup dan versi berkarat |
| `kode/rekam_final.py` | Rekam narasi berkali-kali, pilih yang ucapannya paling jelas |
| Konteks 13 detik (`aset/konteks/`) | Tiga gambarnya jadi, belum digerakkan. Nggak dipakai di Episode 2, jadi paling cepat dipakai di Episode 3 |

Pelajaran: bunyi keras jangan jatuh di kata penting, dan cek ucapan di campuran akhir. Asap di adegan 3D pakai yang lembut, bukan gumpalan bergaris.

## Episode 1

| No | Pekerjaan | Status |
| --- | --- | --- |
| 1 | Klip 1 "Desa yang dihapus", 16 detik | Jadi, dipakai juga di Episode 2 |
| 2 | Klip 2 "Garis merah", 33 detik | Jadi |
| 3 | Klip 3 sampai 16 | Belum. Menunggu keputusan Aden: lanjut versi baru, atau pakai versi lama 11 menit. Klip 3 sampai 5 butuh MP4 adegan 2 sampai 5 lama dari Aden |

Mengulang satu klip: `python3 kode/sambung.py 2 Ep01-Klip-02-Garis-Merah`.

## Nasib Episode 1 versi lama

Adegan 1 sampai 20B versi 11 menit 42 detik pernah dibuat, dengan kostum lama.

| Berkas lama | Nasibnya |
| --- | --- |
| Adegan 2 sampai 5 | Dipakai, dipotong, dan suaranya diganti. Tokohnya masih Semeru Kecil, jadi nggak kena ganti kostum |
| Adegan 1, 7, 12, 13 sampai 20B | Tempat, gerak, dan bunyinya dipakai. Semeru digambar ulang |
| Adegan 6, 8 sampai 11 | Nggak dipakai |
| Coret abu-abu di adegan 20B | Nggak dipakai. Diganti desain baru |
| Draf opening logo C, 14,4 detik | Dipotong jadi 5 detik |
| Tiga thumbnail Episode 1 | Semerunya masih kostum lama, jadi perlu diganti |

## Yang harus diunggah Aden

**Rilis `episode-02` (belum ada):** dua bagian MP4 Episode 2 dan thumbnail-nya.

**Rilis `episode-01` (belum ada):** `Ep01-Klip-01-Desa-yang-Dihapus.mp4` dan `Ep01-Klip-02-Garis-Merah.mp4`, dikirim Claude di chat 28 Desember 2026.

**Berkas versi lama:** cuma ada di laptop Aden atau di chat lama. Unggah ke GitHub lewat **Releases**, buat rilis bernama `episode-01-lama`, karena beberapa berkasnya terlalu besar buat folder biasa.

1. MP4 adegan 1 sampai 5, dan 12.
2. ZIP adegan 13 kalau ada (kode dan posenya nggak ada di project ini).
3. ZIP adegan 14 sampai 20B, termasuk ZIP tempat 3D adegan 18 dan 19.
4. `Opening-Judul-Ep1-draf.mp4` beserta kodenya.

Isi `Paket-14-20-A` sampai `D` sudah ada di `arsip/v1/`, jadi nggak perlu diunggah lagi.

## Menunggu keputusan Aden

1. Garis putus di jubah menyambung satu ruas tiap tanda tangan ketemu: pakai atau nggak?
2. Kapan rahasia Bu Tum dibuka? Di Episode 2 dia cuma gemetar waktu membaca catatan tambang.
3. Episode 1 mau versi baru atau versi lama?
