# FindAnything

Pencari dan pengindeks koleksi [archive.org](https://archive.org). Seluruh aplikasinya ada di satu file HTML, dan indeks yang disimpan bisa dicari tanpa internet.

**Buka aplikasinya:** https://mboizz.github.io/findanything/

<img src="docs/tangkapan-layar.png" alt="Halaman pencarian FindAnything di layar HP" width="320">

## Fitur

- Mencari buku, audio, video, software, dan gambar, dengan filter jenis, bahasa, dan tahun
- Menyimpan 100 sampai 5.000 hasil teratas ke indeks di perangkat
- Mencari di indeks secara offline, termasuk dengan potongan awal kata
- Menampilkan daftar file setiap item beserta tautan unduhnya
- Mengekspor dan mengimpor indeks sebagai cadangan

## Cara pakai

1. Buka aplikasinya di Chrome.
2. Ketik kata kunci, atur filter, lalu ketuk **Cari**.
3. Ketuk **Indeks** untuk menyimpan hasilnya, lalu cari lagi kapan saja di tab **Indeks saya**.

Untuk memasangnya di HP, buka menu Chrome, lalu pilih **Tambahkan ke layar utama**.

## Batasan

- Yang diindeks hanya judul, penulis, topik, tahun, dan deskripsi, bukan isi buku.
- Indeks hanya berisi hasil yang Anda simpan, bukan seluruh archive.org.
- Koleksi pinjaman tetap mengikuti aturan archive.org.
- Indeks tersimpan di browser. Menghapus data situs akan menghapus indeks, jadi buat cadangan lewat **Ekspor cadangan**.

## Privasi

Aplikasi ini tidak memakai akun, pelacak, atau server sendiri. Kata kunci pencarian online dikirim langsung ke archive.org. Pencarian di indeks berlangsung di perangkat, tetapi gambar sampulnya tetap dimuat dari archive.org saat ada internet.

## Mengembangkan

Ubah `src/app.html`, lalu jalankan:

```sh
python3 build.py
```

Perintah itu menanamkan font dan menulis ulang `index.html`. Tidak ada pustaka tambahan yang perlu dipasang.

Data berasal dari API publik archive.org: `advancedsearch.php` untuk pencarian dan `metadata` untuk daftar file.

## Lisensi

Kode memakai [lisensi MIT](LICENSE). Font IBM Plex memakai [SIL Open Font License](src/fonts/OFL.txt).

Proyek ini independen dan tidak berafiliasi dengan Internet Archive.
