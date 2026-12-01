from game import mulai_game


def main():
    print("==============================")
    print("       GAME TEBAK ANGKA")
    print("==============================")

    while True:
        print("\n1. Mulai Permainan")
        print("2. Keluar")

        pilihan = input("Pilih menu (1/2): ")

        if pilihan == "1":
            mulai_game()
        elif pilihan == "2":
            print("Terima kasih sudah bermain!")
            break
        else:
            print("Pilihan tidak valid!")


if __name__ == "__main__":
    main()
# Update project