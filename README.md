# TEBAK-ANGKA-PYTHON

# Game Tebak Angka Python

Program permainan tebak angka berbasis terminal menggunakan bahasa pemrograman Python. Pemain harus menebak angka rahasia yang dipilih komputer secara acak dengan memilih salah satu tingkat kesulitan.

---

## Pendahuluan

Game Tebak Angka adalah aplikasi sederhana berbasis terminal. Komputer memilih angka rahasia, kemudian pemain memasukkan tebakan sampai angka tersebut berhasil ditemukan atau kesempatan yang tersedia habis.

Program disusun ke dalam beberapa file Python agar bagian menu, logika permainan, dan validasi input terpisah sehingga lebih mudah dipahami dan dikembangkan bersama.

Fungsi utama program:
- Menghasilkan angka rahasia secara acak.
- Memberikan petunjuk apakah tebakan terlalu kecil atau terlalu besar.
- Menyediakan tiga tingkat kesulitan dengan rentang angka dan jumlah kesempatan berbeda.
- Menyimpan riwayat hasil permainan selama program masih berjalan.

---

## Fitur Utama

- **Tiga tingkat kesulitan:**
  - Mudah: angka 1–50 dengan 10 kesempatan.
  - Sedang: angka 1–100 dengan 7 kesempatan.
  - Sulit: angka 1–200 dengan 6 kesempatan.
- **Angka acak:** komputer menentukan angka rahasia menggunakan modul `random`.
- **Petunjuk tebakan:** program menampilkan pesan “Terlalu kecil!” atau “Terlalu besar!”.
- **Validasi input:** hanya menerima bilangan bulat dalam rentang yang ditentukan.
- **Batas kesempatan:** jumlah tebakan dibatasi sesuai tingkat kesulitan.
- **Riwayat permainan:** menampilkan tingkat kesulitan, status menang/kalah, jumlah percobaan, total permainan, dan total kemenangan selama program berjalan.
- **Menu utama:** mulai permainan, melihat riwayat, atau keluar.
- **Main kembali:** pemain dapat memilih untuk mengulang permainan tanpa menjalankan program dari awal.
