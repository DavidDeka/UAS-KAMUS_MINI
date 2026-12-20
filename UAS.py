NAMA_FILE = "kamus.txt"
PEMISAH = "|"


def bersihkan(teks):
    teks = teks.strip().lower()
    teks = " ".join(teks.split())
    return teks


def muat_data(nama_file=NAMA_FILE):
    kamus = {}

    try:
        with open(nama_file, "r", encoding="utf-8") as file:
            for nomor, baris in enumerate(file, start=1):
                if baris.strip() == "":
                    continue

                bagian = baris.strip().split(PEMISAH)

                if len(bagian) != 2:
                    print("Baris", nomor, "rusak dan dilewati.")
                    continue

                indo = bersihkan(bagian[0])
                inggris = bersihkan(bagian[1])

                if not indo or not inggris:
                    print("Baris", nomor, "tidak valid.")
                    continue

                if not any(huruf.isalpha() for huruf in indo):
                    print("Baris", nomor, "tidak valid.")
                    continue

                if not any(huruf.isalpha() for huruf in inggris):
                    print("Baris", nomor, "tidak valid.")
                    continue

                if indo in kamus:
                    print("Baris", nomor, "kata Indonesia sudah ada.")
                    continue

                kamus[indo] = inggris

    except FileNotFoundError:
        print("File kamus belum tersedia.")

    except (OSError, UnicodeDecodeError):
        print("File gagal dibaca.")

    return kamus


def simpan_data(kamus, nama_file=NAMA_FILE):
    try:
        with open(nama_file, "w", encoding="utf-8") as file:
            for indo, inggris in sorted(kamus.items()):
                file.write(indo + PEMISAH + inggris + "\n")

        return True

    except OSError:
        print("Data gagal disimpan.")
        return False


def tambah_kata(kamus, indo, inggris):
    if indo in kamus:
        return False

    kamus[indo] = inggris
    return True


def cari_inggris(kamus, indo):
    return kamus.get(indo)


def cari_indonesia(kamus, inggris):
    hasil = []

    for indo, arti in kamus.items():
        if arti == inggris:
            hasil.append(indo)

    return hasil


def hapus_kata(kamus, indo):
    if indo in kamus:
        del kamus[indo]
        return True

    return False


def baca_input(pesan):
    try:
        teks = input(pesan)
        return bersihkan(teks)

    except (EOFError, KeyboardInterrupt):
        print()
        return ""



def menu_tambah(kamus):
    while True:
        indo = baca_input("Kata Indonesia : ")
        if indo == "":
            print("Kata tidak boleh kosong!")
            continue
        if not any(huruf.isalpha() for huruf in indo):
            print("Kata harus mengandung huruf.")
            continue
        if indo in kamus:
            print("Sudah ada di kamus.")
            print("Bahasa Inggrisnya:", kamus[indo])
            pilihan = input("Tambah kata lagi? (y/n): ").lower()
            if pilihan == "y":
                continue
            else: pilihan == "n"
            return
        break

    while True:
        inggris = baca_input("Kata Inggris   : ")
        if inggris == "":
            print("Kata tidak boleh kosong!")
            continue
        if not any(huruf.isalpha() for huruf in inggris):
            print("Kata harus mengandung huruf.")
        break

    if tambah_kata(kamus, indo, inggris):
        if simpan_data(kamus):
            print("Kata berhasil ditambahkan.")



def menu_indo_ke_inggris(kamus):
    indo = baca_input("Masukkan kata Indonesia : ")

    hasil = cari_inggris(kamus, indo)

    if hasil:
        print("Terjemahan :", hasil)
    else:
        print("Kata tidak ditemukan.")


def menu_inggris_ke_indo(kamus):
    inggris = baca_input("Masukkan kata Inggris : ")

    if not inggris:
        print("Input tidak boleh kosong.")
        return

    hasil = cari_indonesia(kamus, inggris)

    if hasil:
        print("Terjemahan :", ", ".join(hasil))
    else:
        print("Kata tidak ditemukan.")


def menu_hapus(kamus):
    indo = baca_input("Kata yang ingin dihapus : ")

    if not indo:
        print("Input tidak boleh kosong.")
        return

    if hapus_kata(kamus, indo):
        if simpan_data(kamus):
            print("Kata berhasil dihapus.")
        else:
            print("Data gagal disimpan.")
    else:
        print("Kata tidak ditemukan.")


def menu_daftar(kamus):
    if len(kamus) == 0:
        print("Kamus masih kosong.")
        return

    print()
    print("DAFTAR KATA")
    print("-------------------------------")
    print("Indonesia           Inggris")

    for indo, inggris in sorted(kamus.items()):
        print(indo, "             ", inggris)

    print("-------------------------------")
    print("Jumlah kata :", len(kamus))


def tampilkan_menu():
    print()
    print("===== KAMUS MINI =====")
    print("1. Tambah kata")
    print("2. Indonesia ke Inggris")
    print("3. Inggris ke Indonesia")
    print("4. Hapus kata")
    print("5. Lihat semua kata")
    print("6. Keluar")


def main():
    kamus = muat_data()

    while True:
        tampilkan_menu()

        pilihan = baca_input("Pilih menu : ")

        if pilihan == "1":
            menu_tambah(kamus)
        elif pilihan == "2":
            menu_indo_ke_inggris(kamus)
        elif pilihan == "3":
            menu_inggris_ke_indo(kamus)
        elif pilihan == "4":
            menu_hapus(kamus)
        elif pilihan == "5":
            menu_daftar(kamus)
        elif pilihan == "6":
            simpan_data(kamus)
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak tersedia.")


if __name__ == "__main__":
    main()
