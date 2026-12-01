import random
from utils import input_angka


def mulai_game():
    angka_rahasia = random.randint(1, 100)
    percobaan = 0

    print("\n=== GAME TEBAK ANGKA ===")
    print("Saya telah memilih angka dari 1 sampai 100.")
    print("Coba tebak angka tersebut!")

    while True:
        tebakan = input_angka("\nMasukkan tebakan: ")

        if tebakan < 1 or tebakan > 100:
            print("Masukkan angka antara 1 sampai 100!")
            continue

        percobaan += 1

        if tebakan < angka_rahasia:
            print("Terlalu kecil! Coba lagi.")
        elif tebakan > angka_rahasia:
            print("Terlalu besar! Coba lagi.")
        else:
            print("\nSELAMAT! Tebakan kamu benar!")
            print("Angka rahasianya:", angka_rahasia)
            print("Jumlah percobaan:", percobaan)
            break
