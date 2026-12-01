import random

from utils import input_angka

# nama tingkat: (angka maksimum, jumlah kesempatan)
TINGKAT = {
    1: ("Mudah", 50, 10),
    2: ("Sedang", 100, 7),
    3: ("Sulit", 200, 6),
}


def pilih_tingkat():
    print("\nPilih tingkat kesulitan:")
    for nomor, (nama, maksimum, kesempatan) in TINGKAT.items():
        print(f"{nomor}. {nama} (angka 1-{maksimum}, {kesempatan} kesempatan)")

    pilihan = input_angka("Pilih tingkat (1/2/3): ", 1, 3)
    return TINGKAT[pilihan]


def mulai_game():
    nama, maksimum, kesempatan = pilih_tingkat()
    rahasia = random.randint(1, maksimum)

    print(f"\nTingkat {nama}. Tebak angka antara 1 dan {maksimum}.")
    print(f"Kamu punya {kesempatan} kesempatan.")

    percobaan = 0
    while percobaan < kesempatan:
        sisa = kesempatan - percobaan
        tebakan = input_angka(f"\nTebakan (sisa {sisa} kesempatan): ", 1, maksimum)
        percobaan += 1

        if tebakan == rahasia:
            print(f"\nSELAMAT! Kamu benar dalam {percobaan} percobaan.")
            return {"tingkat": nama, "menang": True, "percobaan": percobaan}

        if tebakan < rahasia:
            print("Terlalu kecil!")
        else:
            print("Terlalu besar!")

    print(f"\nKesempatan habis! Angka rahasianya adalah {rahasia}.")
    return {"tingkat": nama, "menang": False, "percobaan": percobaan}
