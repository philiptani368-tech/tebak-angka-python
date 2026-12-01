
def input_angka(pesan, minimum=1, maksimum=100):
    while True:
        teks = input(pesan).strip()

        try:
            angka = int(teks)

        except ValueError:
            print("Input tidak valid! Masukkan angka bulat.")
            continue

        if angka < minimum or angka > maksimum:
            print(
                f"Angka harus berada antara {minimum} dan {maksimum}."
            )
            continue

        return angka
# Update project1