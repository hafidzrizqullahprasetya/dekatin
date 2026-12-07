# Dekat.in — Pitch Deck

Buka `index.html` langsung di browser. Berkas ini memuat 12 slide beserta seluruh gambar dan dapat dipindahkan sendiri tanpa folder aset atau koneksi internet.

- **← / → / Spasi**: pindah slide.
- **F**: mode presentasi / layar penuh.
- **O**: daftar slide.
- **N**: catatan pembicara.
- **P**: cetak atau simpan seluruh slide sebagai PDF. Pilih cetak latar belakang agar warna tampil sesuai desain.
- **Home / End**: slide pertama / terakhir.
- **Esc**: tutup panel atau keluar dari layar penuh.

Presentasi menggunakan rasio 16:9. Teks utama 25–33 px dan judul 79–108 px pada kanvas 1600 × 900. Cuplikan antarmuka mempertahankan teks asli dari PDF sumber. Angka proyeksi diberi keterangan dan catatan sumber tersedia melalui catatan pembicara dan panel sumber. Footer hanya menampilkan nomor slide.

Untuk menyunting, ubah `deck.template.html`, lalu jalankan `python3 build.py`. Folder `assets` berisi potongan asli PDF; `references` memuat ekstraksi dokumen dan bukti pemeriksaan tampilan. Berkas HTML hasil build dapat dibuka tanpa kedua folder tersebut.

Validasi: seluruh 12 slide dirender dan diperiksa; gambar berhasil dimuat; tidak ada konten utama melewati footer; navigasi keyboard, pemilihan slide, catatan, skala viewport 1280 dan 390 piksel, serta visibilitas seluruh slide pada mode cetak telah diperiksa di Chromium headless.
