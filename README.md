# Daftar Tugas

Daftar Tugas adalah program Python berbasis terminal untuk menambah, melihat, menandai selesai, dan menghapus tugas. Perubahan disimpan otomatis ke `tugas.json` di folder yang sama dengan `main.py`.

## Menjalankan program

1. Pastikan Python 3.8 atau lebih baru sudah terpasang. Program hanya memakai pustaka bawaan Python.
2. Buka terminal di folder yang berisi `main.py`.
3. Jalankan `python main.py`. Jika peluncur Python untuk Windows tersedia, `py main.py` juga bisa digunakan.
4. Ketik angka sesuai menu. Untuk menandai selesai atau menghapus tugas, gunakan nomor yang tampil dalam daftar.

## Kolaborasi GitHub

### Project Maintainer

1. Buat repositori **Public** yang kosong di GitHub. Gunakan URL repositori tersebut untuk mengganti contoh URL pada perintah di bawah.
2. Buka terminal di folder proyek yang berisi `main.py`, `README.md`, dan `.gitignore`. Perintah berikut membuat repositori lokal di folder tersebut. Ganti nilai nama dan email dengan identitas GitHub sendiri.

   ```bash
   git init -b main
   git config user.name "Nama lengkap Anda"
   git config user.email "Email yang terhubung ke akun GitHub Anda"
   git add main.py README.md .gitignore
   git commit -m "Tambahkan program dasar Daftar Tugas"
   git remote add origin https://github.com/USERNAME/NAMA-REPO.git
   git push -u origin main
   ```

3. Undang enam anggota lain sebagai *collaborator*. Maintainer juga mengerjakan satu perubahan kode lewat branch fitur.

Simpan PDF berisi NIM di luar repositori publik. Aturan dalam `.gitignore` menjaga `tugas.json` tetap lokal.

### Alur untuk setiap anggota

1. Terima undangan GitHub, lalu clone repositori dan buka folder hasil clone. Setelah clone pertama, mulai fitur baru dari `main` yang sudah diperbarui dan gunakan nama branch sesuai fitur yang dikerjakan.

   ```bash
   git clone https://github.com/USERNAME/NAMA-REPO.git
   cd NAMA-REPO
   git switch main
   git pull --ff-only
   git switch -c fitur/konfirmasi-hapus
   ```

   Maintainer dapat memakai folder proyek yang sudah terhubung ke GitHub dan mulai dari `git switch main`.

2. Di folder hasil clone, atur identitas commit dengan `git config user.name` dan `git config user.email` seperti pada bagian Maintainer. Kerjakan dan uji perubahan dengan `python main.py`. Periksa perubahan dengan `git diff`, lalu simpan setiap bagian yang sudah diuji dalam commit dengan pesan yang jelas. Berikut contoh untuk fitur konfirmasi hapus.

   ```bash
   git add main.py
   git commit -m "Tambahkan konfirmasi sebelum menghapus tugas"
   git push -u origin fitur/konfirmasi-hapus
   ```

3. Buka *pull request* dari branch fitur ke `main` dan jelaskan cara menguji perubahan. Setelah ditinjau, Maintainer menggabungkan *pull request* ke `main`. Pilih **Create a merge commit** jika tersedia agar commit anggota tetap tercatat di riwayat `main`.
4. Sebelum pengumpulan, jalankan kembali program dari `main` terbaru dan periksa apakah riwayat commit menunjukkan kontribusi kode dari setiap anggota.

### Usulan pembagian kontribusi

| Peran | Branch | Perubahan kode |
| --- | --- | --- |
| Maintainer | `fitur/ringkasan` | Tampilkan jumlah tugas selesai dan belum selesai di menu. |
| Anggota 1 | `fitur/validasi-judul` | Batasi panjang judul dan beri pesan jika melebihi batas. |
| Anggota 2 | `fitur/filter-status` | Beri pilihan untuk melihat tugas selesai atau belum selesai. |
| Anggota 3 | `fitur/buka-kembali` | Tambahkan opsi mengubah tugas selesai menjadi belum selesai. |
| Anggota 4 | `fitur/konfirmasi-hapus` | Minta konfirmasi sebelum menghapus tugas. |
| Anggota 5 | `fitur/ubah-judul` | Tambahkan opsi mengganti judul tugas. |
| Anggota 6 | `fitur/ekspor` | Tambahkan opsi ekspor daftar tugas ke berkas teks. |
