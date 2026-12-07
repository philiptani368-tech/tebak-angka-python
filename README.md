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

---

## Panduan Instalasi

### Prasyarat

- Python 3 sudah terpasang.
- Git (opsional, jika ingin mengunduh repository menggunakan perintah clone).
- Terminal atau Command Prompt.

Program menggunakan modul bawaan Python (`random`), sehingga tidak memerlukan instalasi library tambahan melalui `pip`.

### Langkah-langkah

1. Clone repository:

   ```bash
   git clone https://github.com/philiptani368-tech/tebak-angka-python.git
   ```

2. Masuk ke folder proyek:

   ```bash
   cd tebak-angka-python
   ```

3. Periksa instalasi Python:

   ```bash
   python --version
   ```

   Jika perintah `python` tidak tersedia, coba:

   ```bash
    python3 --version
   ```

Jika tidak menggunakan Git, buka repository di GitHub, pilih **Code → Download ZIP**, lalu ekstrak file ZIP tersebut.

---
## Panduan Menjalankan

Jalankan perintah berikut dari dalam folder repository:

```bash
python main.py
```

Jika perangkat menggunakan perintah `python3`, jalankan:

```bash
python3 main.py
```

Menu utama akan ditampilkan di terminal:

```text
==============================
 GAME TEBAK ANGKA
==============================

1. Mulai Permainan
2. Lihat Riwayat
3. Keluar
```

Pilih nomor menu sesuai tindakan yang ingin dilakukan.
