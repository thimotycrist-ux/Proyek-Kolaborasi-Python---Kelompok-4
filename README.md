# Daftar Tugas - Proyek Kolaborasi Python Kelompok 4

## Judul program

Daftar Tugas

## Pendahuluan

Daftar Tugas adalah program berbasis terminal untuk mencatat pekerjaan pribadi. Pengguna dapat menyimpan tugas, melihat statusnya, menandai tugas yang selesai, dan menghapus tugas yang tidak lagi diperlukan. Data tersimpan dalam berkas lokal `tugas.json` di folder program, sehingga tetap tersedia setelah program ditutup.

## Fitur utama

- Menambahkan tugas dengan judul.
- Menampilkan seluruh tugas beserta statusnya.
- Menandai tugas sebagai selesai.
- Menghapus tugas berdasarkan nomor yang ditampilkan.
- Menyimpan perubahan otomatis ke `tugas.json`.
- Memvalidasi pilihan menu dan nomor tugas.

## Panduan instalasi dan persiapan

1. Pasang Python 3.8 atau lebih baru.
2. Pasang Git.
3. Clone repositori dan masuk ke foldernya:

   ```bash
   git clone https://github.com/thimotycrist-ux/Proyek-Kolaborasi-Python---Kelompok-4.git
   cd Proyek-Kolaborasi-Python---Kelompok-4
   ```

4. Program menggunakan pustaka standar Python, jadi tidak perlu memasang paket tambahan.

## Panduan menjalankan program

Dari terminal yang terbuka di folder repositori, jalankan:

```bash
python main.py
```

Di Windows, jika perintah `python` tidak tersedia, gunakan:

```bash
py main.py
```

Ikuti angka pada menu. Untuk menandai selesai atau menghapus tugas, masukkan nomor yang terlihat pada daftar. Pilih `0` untuk keluar. Berkas `tugas.json` dibuat otomatis ketika perubahan pertama disimpan.

## Dokumentasi teknis

### Diagram alur

```mermaid
flowchart TD
    A([Mulai]) --> B[Muat tugas.json]
    B --> C[Tampilkan menu]
    C --> D{Pilihan pengguna}
    D -->|1 Tambah| E[Masukkan judul]
    D -->|2 Tampilkan| F[Tampilkan daftar dan status]
    D -->|3 Selesaikan| G[Pilih nomor tugas]
    D -->|4 Hapus| H[Pilih nomor tugas]
    D -->|0 Keluar| I([Selesai])
    E --> J{Judul valid?}
    J -->|Ya| K[Simpan perubahan ke tugas.json]
    J -->|Tidak| C
    G --> K
    H --> K
    K --> C
    F --> C
```

Program pertama kali membaca data dari `tugas.json`. Jika berkas belum tersedia, program memulai dengan daftar kosong. Pilihan tambah, tandai selesai, dan hapus memvalidasi masukan sebelum menyimpan perubahan. Setelah setiap tindakan, program kembali ke menu. Pilihan tampilkan hanya membaca dan menampilkan data. Pilihan keluar mengakhiri program.

## Kontributor

Setiap anggota perlu menyumbangkan perubahan pada README.md melalui branch dan commit GitHub dengan akun masing-masing. Tautan akun GitHub anggota sudah dicantumkan. NIM dicantumkan pada PDF pengumpulan, bukan README repositori publik.

| Nama lengkap | Tautan akun GitHub |
|---|---|
| THIMOTY CRIST DAWILE | [github.com/thimotycrist-ux](https://github.com/thimotycrist-ux) |
| JIFEN AXCEL CHARLOS TEWU | [github.com/Jifenaxcelcharlostewu](https://github.com/Jifenaxcelcharlostewu) |
| JONATΗAN ADAΜ ΜAURITS WONΤΕ | [github.com/morimaurits-rgb](https://github.com/morimaurits-rgb) |
| MARCELLO ARIEL MONTORI | [github.com/elomontori-lgtm](https://github.com/elomontori-lgtm) |
| JESTIO JIMNAL OVNER PONGANTUNG | [github.com/jestiopongantung026-jpg](https://github.com/jestiopongantung026-jpg) |
| CHLAUROLYZYA PUTRI AURIL TUUK | [github.com/chlaurolyzyatuuk026-sketch](https://github.com/chlaurolyzyatuuk026-sketch) |
| RIZKY HARUN | [github.com/rizkyharun](https://github.com/rizkyharun) |

## Alur kontribusi GitHub

Maintainer membuat repositori utama, mengundang enam anggota sebagai collaborator, serta meninjau dan menggabungkan pull request. Setiap anggota mengerjakan dokumentasi pada bagian yang ditugaskan dan membuat commit dari akun GitHub miliknya.

1. Mulai dari branch utama yang terbaru:

   ```bash
   git switch main
   git pull --ff-only
   ```

2. Buat dan pindah ke branch fitur sendiri. Contoh:

   ```bash
   git switch -c docs/panduan-instalasi
   ```

   Gunakan nama branch masing-masing anggota atau fitur agar commit dapat ditelusuri.

3. Edit bagian README.md yang menjadi tanggung jawab, lalu tinjau perubahan:

   ```bash
   git diff
   git add README.md
   git commit -m "Perbarui dokumentasi panduan instalasi"
   git push -u origin docs/panduan-instalasi
   ```

4. Buat pull request dari branch fitur ke `main`. Diskusikan dan selesaikan konflik README.md bersama anggota. Maintainer menggabungkan pull request setelah memeriksa dokumentasi dan menjalankan program.
5. Sebelum pengumpulan, pastikan setiap anggota memiliki commit dokumentasi yang dapat dilihat di riwayat repositori.

### Usulan pembagian penulisan README

| Anggota | Bagian dokumentasi |
|---|---|
| THIMOTY CRIST DAWILE (Project Maintainer) | Judul program dan tinjauan akhir |
| JIFEN AXCEL CHARLOS TEWU | Pendahuluan dan tujuan program |
| JONATΗAN ADAΜ ΜAURITS WONΤΕ | Daftar fitur utama |
| MARCELLO ARIEL MONTORI | Panduan instalasi dan persiapan |
| JESTIO JIMNAL OVNER PONGANTUNG | Panduan menjalankan program |
| CHLAUROLYZYA PUTRI AURIL TUUK | Dokumentasi teknis dan diagram alur |
| RIZKY HARUN | Tabel kontributor dan pemeriksaan format |

Pembagian ini merupakan usulan awal. Pastikan nama Project Maintainer sesuai dengan orang yang benar-benar membuat dan mengelola repositori.

## Tautan

- Repositori utama: https://github.com/thimotycrist-ux/Proyek-Kolaborasi-Python---Kelompok-4
- Dokumentasi program: berkas README.md pada repositori ini
