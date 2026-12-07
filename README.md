# Game Tebak Angka

## 1. Judul Program

**Game Tebak Angka** --- permainan berbasis terminal menggunakan Python.

## 2. Pendahuluan

Pemain menebak angka rahasia yang dipilih komputer secara acak. Program
memberikan petunjuk apakah tebakan terlalu kecil atau terlalu besar
sampai angka berhasil ditebak atau kesempatan habis.

## 3. Fitur Utama

-   Menu untuk memulai permainan, melihat riwayat, atau keluar.
-   Tiga tingkat kesulitan.
-   Angka rahasia acak.
-   Petunjuk terlalu kecil atau terlalu besar.
-   Validasi masukan angka.
-   Batas kesempatan sesuai tingkat kesulitan.
-   Informasi hasil dan riwayat permainan.

## 4. Struktur Berkas

  Berkas       Fungsi
  ------------ --------------------------------------------------
  `main.py`    Mengatur menu utama dan alur program.
  `game.py`    Mengatur tingkat kesulitan dan proses permainan.
  `utils.py`   Membantu validasi masukan angka.

## 5. Panduan Instalasi

Pastikan Python 3 dan Git tersedia. Jalankan:

``` bash
git clone https://github.com/philiptani368-tech/tebak-angka-python.git
cd tebak-angka-python
```

Atau unduh repository sebagai ZIP dari GitHub lalu ekstrak.

## 6. Panduan Menjalankan

Jalankan dari terminal di folder proyek:

``` bash
python main.py
```

Jika diperlukan, gunakan `python3 main.py`.

## 7. Panduan Penggunaan

1.  Jalankan program.
2.  Pilih menu mulai permainan.
3.  Pilih tingkat kesulitan.
4.  Masukkan tebakan berupa bilangan bulat sesuai rentang.
5.  Ikuti petunjuk sampai angka berhasil ditebak atau kesempatan habis.
6.  Lihat hasil dan pilih apakah ingin bermain kembali.

## 8. Dokumentasi Teknis

### Alur program

``` mermaid
flowchart TD
    A([Mulai]) --> B[Tampilkan menu utama]
    B --> C{Pilihan menu}
    C -->|Mulai| D[Pilih tingkat kesulitan]
    D --> E[Komputer membuat angka rahasia]
    E --> F[Masukkan tebakan]
    F --> G{Tebakan benar?}
    G -->|Ya| H[Tampilkan menang]
    G -->|Tidak| I[Berikan petunjuk]
    I --> J{Kesempatan tersisa?}
    J -->|Ya| F
    J -->|Tidak| K[Tampilkan kalah]
    H --> L[Simpan hasil permainan]
    K --> L
    L --> B
    C -->|Riwayat| M[Tampilkan riwayat]
    M --> B
    C -->|Keluar| N([Selesai])
```

### Penjelasan teknis

-   `main.py` mengatur menu dan alur aplikasi.
-   `game.py` mengelola mekanisme tebak angka.
-   `utils.py` membantu menerima dan memvalidasi masukan.
-   Konsep yang digunakan: variabel, input/output, percabangan,
    perulangan, fungsi, modul, dan validasi masukan.

## 9. Daftar Kontributor

  -------------------------------------------------------------------------------------------------
  Nama              NIM               Peran             Link Akun GitHub
  ----------------- ----------------- ----------------- -------------------------------------------
  Philip Jean Tani  260211060052      Maintainer        https://github.com/philiptani368-tech

  Rafael Aryo       260211060144      Contributor       https://github.com/rafaelwungow026-sketch
  Wungow                                                

  Miracle Gilbert   260211060117      Contributor       https://github.com/ludongmiracle-crypto
  Ludong                                                

  Anodeo Dominggus  260211060018      Contributor       https://github.com/deoopenguasa-it
  Ezer Silahoy                                          
  -------------------------------------------------------------------------------------------------

## 10. Repository

-   **Repository utama:**
    https://github.com/philiptani368-tech/tebak-angka-python
-   **Dokumentasi program:**
    https://github.com/philiptani368-tech/tebak-angka-python/blob/main/README.md

------------------------------------------------------------------------

Dokumentasi Program --- Kelompok Dream, Kelas D.
