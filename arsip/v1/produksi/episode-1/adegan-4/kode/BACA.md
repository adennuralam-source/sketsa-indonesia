# Cara buat ulang adegan 4

Butuh: `pip install bpy OpenEXR opencv-python-headless scipy soundfile sherpa-onnx cairocffi playwright`, Google Chrome, dan ffmpeg.

1. Pasang `kode/` dari Sketsa-Indonesia.zip, lalu timpa dengan isi `desain/kode/`. Taruh `desain/png/` dan `desain/kode/tokoh/goresan.json` di `kode/tokoh/pose/`.
2. Taruh isi `pose/` (termasuk `pose4.json`) di `kode/tokoh/pose/`. Potongan `kr2_*` dan `sk2_*` dari adegan 2 juga dipakai. Mau cetak ulang: salin `pose4.py` ke `kode/tokoh/`, lalu `python3 cetakpose.py pose4 A4`.
3. `python3 ringkas4.py buka` membuka gambar longsor (buka dulu `longsor.tar` di folder ini). Lalu `KODE=<folder kode> python3 siapkan4.py bakar lereng_a lereng_b dahan dahan_dekat pohon` membelah gambar tempat jadi lapisan.
4. Foto cek: `KODE=... python3 adegan4.py foto 5.5 25.3 36.5` (detik di video). Render penuh: `KODE=... sh render4.sh` (sekaligus menyambung suara). Suaranya ada di `../suara/`, salin ke folder ini dulu. Klip `v*.mp4` yang sudah jadi dilewati, jadi hapus dulu klip yang mau diulang.
5. Suara: `python3 bunyi4.py`, lalu `sh sambung4.sh`. Narasi: `rekam4.py` dan `ulang4.py` (`ASR=<folder whisper-small>`), lalu `rekam4b.py 0 4 5` untuk tiga kalimat pertama hasil revisi (`ASR=` folder yang berisi `sherpa-onnx-whisper-small` dan `base/sherpa-onnx-whisper-base`). Rekamannya ada di `../suara/baru/`. Cek ucapan di hasil campuran: `cek_suara.py small` dan `cek_suara.py base`.

Render tempat 3D dari nol: `render_tempat4.sh` (gambar diam, tanah longsor, dan lumpur di bawah dahan), lalu `siapkan4.py longsor bawah`. Semuanya sekitar 25 menit.

Di `adegan4.py`, waktu tiap potongan masih waktu versi pertama. Waktu di video = waktu itu + `GESER` (6,3 detik). Potongan pertama saja yang dipanjangkan.

| Potongan | Detik di video |
| --- | --- |
| Telaga Bening malam hari, api turun sampai ke rumah-rumah | 0–11 |
| Semeru Kecil di hutan terbakar | 11–15,8 |
| Lereng gundul diguyur hujan, tanah retak | 15,8–23,5 |
| Tanah longsor, warga lari | 23,5–27,2 |
| Mbah Karso mengangkat Semeru | 27,2–33,3 |
| Wajah Mbah Karso | 33,3–35,5 |
| Semeru di dahan | 35,5–38,3 |
