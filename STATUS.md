# Status

Terakhir diperbarui: 28 Desember 2026.

**Posisi:** klip 1 dan 2 Episode 1 jadi (total 49 detik). Berikutnya klip 3.

## Urutan berikutnya

| No | Pekerjaan | Status |
| --- | --- | --- |
| 1 | Klip 1 "Desa yang dihapus", 16 detik | Jadi |
| 2 | Klip 2 "Garis merah", 33 detik | Jadi |
| 3 | Klip 3 sampai 5 | Belum. Butuh MP4 adegan 2 sampai 5 lama dari Aden (lihat di bawah) |
| 4 | Narasi final per klip | Klip 1 dan 2 jadi (`episode/01/suara/klip-01.wav`, `klip-02.wav`). Klip lain masih versi kasar |
| 5 | Klip 6 sampai 16 | Belum |
| 6 | Sambung, thumbnail, deskripsi | Belum |
| 7 | Konteks 13 detik, dipakai mulai Episode 2 | Tiga gambarnya jadi. Belum digerakkan |

## Cara mengulang satu klip

`python3 kode/sambung.py 2 Ep01-Klip-02-Garis-Merah` merender gambar, membuat bunyi, dan menyambungnya ke folder `hasil/`. MP4 yang sudah jadi tempatnya di Releases, rilis `episode-01`. Claude nggak punya izin membuat rilis, jadi Aden yang mengunggah.

| Berkas | Isinya |
| --- | --- |
| `kode/semeru.py` | Semeru tampak depan (biasa, kedip, kaget) dan tampak belakang (diam, jalan) |
| `kode/danau.py` | Pemandangan 3D danau, versi hidup dan versi berkarat |
| `kode/bunyi.py` | Alat musik, bunyi, dan campuran suara |
| `kode/rekam_final.py` | Rekam narasi berkali-kali, pilih yang ucapannya paling jelas |
| `episode/01/klip/` | Gambar dan bunyi tiap klip |

Pelajaran: bunyi keras jangan jatuh di kata penting. Cek ucapan dilakukan di campuran akhir, bukan cuma di rekaman bersihnya.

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

**Rilis `episode-01` (belum ada):** `Ep01-Klip-01-Desa-yang-Dihapus.mp4` dan `Ep01-Klip-02-Garis-Merah.mp4`, dikirim Claude di chat 28 Desember 2026.

**Berkas versi lama:** cuma ada di laptop Aden atau di chat lama. Unggah ke GitHub lewat **Releases**, buat rilis bernama `episode-01-lama`, karena beberapa berkasnya terlalu besar buat folder biasa.

1. MP4 adegan 1 sampai 5, dan 12.
2. ZIP adegan 13 kalau ada (kode dan posenya nggak ada di project ini).
3. ZIP adegan 14 sampai 20B, termasuk ZIP tempat 3D adegan 18 dan 19.
4. `Opening-Judul-Ep1-draf.mp4` beserta kodenya.

Isi `Paket-14-20-A` sampai `D` sudah ada di `arsip/v1/`, jadi nggak perlu diunggah lagi.

## Menunggu keputusan Aden

1. Garis putus di jubah menyambung satu ruas tiap tanda tangan ketemu: pakai atau nggak?
2. Kapan rahasia Bu Tum dibuka?
