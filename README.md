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

### Cara Bermain

1. Pilih menu `1` untuk memulai permainan.
2. Pilih tingkat kesulitan:
   - `1` untuk Mudah.
   - `2` untuk Sedang.
   - `3` untuk Sulit.
3. Masukkan tebakan berupa angka bulat sesuai rentang yang ditampilkan.
4. Baca petunjuk dari program:
   - `Terlalu kecil!` berarti angka tebakan lebih rendah dari angka rahasia.
   - `Terlalu besar!` berarti angka tebakan lebih tinggi dari angka rahasia.
5. Terus menebak sampai jawaban benar atau kesempatan habis.
6. Setelah permainan selesai, masukkan `y` jika ingin bermain lagi atau masukkan jawaban lain untuk kembali ke menu utama.
7. Pilih menu `2` untuk melihat riwayat permainan atau menu `3` untuk keluar.

### Validasi Input

Program memeriksa masukan pemain:
- Jika masukan bukan bilangan bulat, program menampilkan pesan bahwa input tidak valid.
- Jika angka di luar rentang yang ditentukan, program meminta pemain memasukkan angka dalam rentang yang benar.
- Pemain dapat melanjutkan setelah memasukkan nilai yang valid.


---

## Dokumentasi Teknis

### Struktur File

```text
tebak-angka-python/
├── main.py       # Menu utama dan riwayat permainan
├── game.py       # Logika permainan tebak angka
├── utils.py      # Validasi input angka
├── README.md     # Dokumentasi proyek
└── .gitignore    # Pengaturan file yang diabaikan Git
```

### Peran Tiap Modul

| File | Fungsi utama | Tanggung jawab |
|---|---|---|
| `main.py` | `main()`, `lihat_skor()` | Menampilkan menu utama, memanggil permainan, menyimpan hasil ke riwayat sementara, dan menampilkan rekap permainan. |
| `game.py` | `pilih_tingkat()`, `mulai_game()` | Menentukan tingkat kesulitan, membuat angka rahasia secara acak, menerima tebakan, memberi petunjuk, dan mengembalikan hasil permainan. |
| `utils.py` | `input_angka()` | Memastikan masukan berupa bilangan bulat dan berada di antara nilai minimum dan maksimum. |

### Flowchart 1: Arsitektur Program

Diagram ini menunjukkan hubungan antarfile dalam program. Panah menunjukkan pemanggilan atau penggunaan fungsi dari modul lain.

```mermaid
flowchart LR
    A["main.py<br/>Menu utama dan riwayat"] --> B["game.py<br/>pilih_tingkat() dan mulai_game()"]
    B --> C["utils.py<br/>input_angka()"]
    A --> D["README.md<br/>Dokumentasi proyek"]
```

**Penjelasan:** `main.py` menjadi titik awal program. Saat pemain memilih mulai, `main.py` memanggil `mulai_game()` dari `game.py`. Modul `game.py` menggunakan `input_angka()` dari `utils.py` untuk memvalidasi masukan pemain.

### Flowchart 2: Alur Menu dan Permainan

```mermaid
flowchart TD
    A(["Mulai"]) --> B["Jalankan main.py"]
    B --> C["Tampilkan menu utama"]
    C --> D{"Pilihan menu"}
    D -->|"1. Mulai"| E["Pilih tingkat kesulitan"]
    E --> F["Buat angka rahasia secara acak"]
    F --> G["Masukkan tebakan yang valid"]
    G --> H{"Tebakan benar?"}
    H -->|"Ya"| I["Tampilkan pesan menang"]
    H -->|"Tidak"| J{"Tebakan lebih kecil?"}
    J -->|"Ya"| K["Tampilkan Terlalu kecil"]
    J -->|"Tidak"| L["Tampilkan Terlalu besar"]
    K --> M{"Kesempatan tersisa?"}
    L --> M
    M -->|"Ya"| G
    M -->|"Tidak"| N["Tampilkan angka rahasia dan pesan kalah"]
    I --> O["Simpan hasil permainan ke riwayat"]
    N --> O
    O --> P{"Main lagi? (y/n)"}
    P -->|"y"| E
    P -->|"n"| C
    D -->|"2. Riwayat"| Q["Tampilkan riwayat dan rekap"]
    Q --> C
    D -->|"3. Keluar"| R(["Selesai"])
```

**Penjelasan:**
1. Program menampilkan menu utama.
2. Jika pemain memilih mulai, program meminta tingkat kesulitan.
3. Program membuat angka rahasia secara acak sesuai batas tingkat kesulitan.
4. Pemain memasukkan tebakan. Fungsi validasi memastikan masukan berupa angka bulat dalam rentang yang diperbolehkan.
5. Program membandingkan tebakan dengan angka rahasia dan menampilkan petunjuk.
6. Proses berulang sampai tebakan benar atau kesempatan habis.
7. Hasil permainan disimpan ke riwayat selama aplikasi masih berjalan.
8. Pemain dapat bermain kembali, melihat riwayat, atau keluar.

### Konsep Pemrograman yang Digunakan

- **Variabel dan tipe data:** menyimpan pilihan, angka rahasia, jumlah percobaan, dan hasil permainan.
- **Percabangan (`if`, `elif`, `else`):** menentukan petunjuk dan hasil tebakan.
- **Perulangan (`while`, `for`):** mengulang proses tebakan dan menampilkan riwayat.
- **Fungsi:** memisahkan tugas program ke dalam fungsi yang lebih terstruktur.
- **Modul:** memisahkan menu, logika permainan, dan validasi input ke beberapa file.
- **Modul `random`:** menghasilkan angka rahasia secara acak.
- **Exception handling:** menangani masukan yang tidak dapat diubah menjadi bilangan bulat melalui `ValueError`.
- **List dan dictionary:** menyimpan kumpulan hasil permainan beserta informasi tingkat, status menang/kalah, dan jumlah percobaan.

### Catatan Riwayat Permainan

Riwayat disimpan di dalam list selama program berjalan. Jika program ditutup, riwayat tersebut tidak disimpan secara permanen ke file.

---

## Daftar Kontributor

| No. | Nama Lengkap | NIM | Link Akun GitHub | Peran |
|---|---|---|---|---|
| 1 | Philip Jean Tani | 260211060052 | [philiptani368-tech](https://github.com/philiptani368-tech) | Maintainer |
| 2 | Rafael Aryo Wungow | 260211060144 | [rafaelwungow026-sketch](https://github.com/rafaelwungow026-sketch) | Contributor |
| 3 | Miracle Gilbert Ludong | 260211060117 | [ludongmiracle-crypto](https://github.com/ludongmiracle-crypto) | Contributor |
| 4 | Anodeo Dominggus Ezer Silahoy | 260211060018 | [deoopenguasa-it](https://github.com/deoopenguasa-it) | Contributor |

---

## Repository

**Repository utama:** [tebak-angka-python](https://github.com/philiptani368-tech/tebak-angka-python)

**Dokumentasi program:** [README.md](https://github.com/philiptani368-tech/tebak-angka-python/blob/main/README.md)

---

**Kelompok Dream — Kelas D**  
Mata Kuliah: Pengenalan Pemrograman
