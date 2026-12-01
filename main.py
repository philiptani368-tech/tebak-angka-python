from game import mulai_game

# Menyimpan hasil permainan selama program berjalan
riwayat = []


def lihat_skor():
    print("\n=== RIWAYAT PERMAINAN ===")

    if not riwayat:
        print("Belum ada permainan.")
        return

    for nomor, hasil in enumerate(riwayat, start=1):
        status = "Menang" if hasil["menang"] else "Kalah"
        print(f"{nomor}. {hasil['tingkat']} - {status} ({hasil['percobaan']} percobaan)")

    total_menang = sum(1 for hasil in riwayat if hasil["menang"])
    print(f"\nTotal: {len(riwayat)} permainan, menang {total_menang}")


def main():
    print("==============================")
    print("       GAME TEBAK ANGKA")
    print("==============================")

    while True:
        print("\n1. Mulai Permainan")
        print("2. Lihat Riwayat")
        print("3. Keluar")

        pilihan = input("Pilih menu (1/2/3): ").strip()

        if pilihan == "1":
            while True:
                hasil = mulai_game()
                # hasil bisa None jika game.py masih versi lama
                if hasil:
                    riwayat.append(hasil)

                lagi = input("\nMain lagi? (y/n): ").strip().lower()
                if lagi != "y":
                    break
        elif pilihan == "2":
            lihat_skor()
        elif pilihan == "3":
            print("Terima kasih sudah bermain!")
            break
        else:
            print("Pilihan tidak valid!")


if __name__ == "__main__":
    main()
# Update project