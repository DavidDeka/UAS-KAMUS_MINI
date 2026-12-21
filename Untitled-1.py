
NAMA_FILE = "kamus.txt"
FILE_PENGGUNA = "pengguna.txt"
PEMISAH = "|"


def bersihkan(teks):
    teks = teks.strip().lower()
    teks = " ".join(teks.split())
    return teks


def validasi_kata(kata):
    if kata == "":
        return "Input tidak boleh kosong."

    if PEMISAH in kata:
        return "Tidak boleh menggunakan tanda |."

    return None


def muat_data():
    data = {}

    try:
        with open(NAMA_FILE, "r", encoding="utf-8") as file:
            for baris in file:
                baris = baris.strip()

                if PEMISAH in baris:
                    indonesia, inggris = baris.split(PEMISAH, 1)
                    indonesia = bersihkan(indonesia)
                    inggris = bersihkan(inggris)

                    if indonesia and inggris:
                        data[indonesia] = inggris

    except FileNotFoundError:
        pass
    except OSError:
        print("Terjadi kesalahan saat membaca kamus.")

    return data


def simpan_data(data):
    try:
        with open(NAMA_FILE, "w", encoding="utf-8") as file:
            for indonesia, inggris in data.items():
                file.write(indonesia + PEMISAH + inggris + "\n")

    except OSError:
        print("Gagal menyimpan data kamus.")


def muat_pengguna():
    daftar_pengguna = []

    try:
        with open(FILE_PENGGUNA, "r", encoding="utf-8") as file:
            for baris in file:
                nama = bersihkan(baris)

                if nama:
                    daftar_pengguna.append(nama)

    except FileNotFoundError:
        pass
    except OSError:
        print("Terjadi kesalahan saat membaca data pengguna.")

    return daftar_pengguna


def simpan_pengguna(nama):
    try:
        with open(FILE_PENGGUNA, "a", encoding="utf-8") as file:
            file.write(nama + "\n")

    except OSError:
        print("Gagal menyimpan nama pengguna.")


def login_pengguna():
    print("================================")
    print("       SELAMAT DATANG")
    print("       KAMUS MINI")
    print("================================")

    nama = input("Masukkan nama Anda: ")
    nama = bersihkan(nama)

    if nama == "":
        print("Nama tidak boleh kosong.")
        return login_pengguna()

    if len(nama) < 3:
        print("Nama minimal harus 3 karakter.")
        return login_pengguna()

    daftar_pengguna = muat_pengguna()

    # PERINGATAN JIKA NAMA SUDAH TERDAFTAR
    if nama in daftar_pengguna:
        print("\n================================")
        print("PERINGATAN!")
        print("Nama sudah pernah terdaftar!")
        print("Selamat datang kembali,", nama)
        print("================================")
    else:
        simpan_pengguna(nama)
        print("\nNama berhasil didaftarkan!")
        print("Selamat datang,", nama)


def baca_input(pesan):
    try:
        return input(pesan)
    except (EOFError, KeyboardInterrupt):
        print("\nInput dibatalkan.")
        return ""


def tambah_kata(data):
    print("\n=== TAMBAH KATA ===")

    indonesia = bersihkan(baca_input("Masukkan kata Indonesia: "))
    inggris = bersihkan(baca_input("Masukkan terjemahan Inggris: "))

    if validasi_kata(indonesia):
        print(validasi_kata(indonesia))
        return

    if validasi_kata(inggris):
        print(validasi_kata(inggris))
        return

    if indonesia in data:
        print("Kata sudah ada di dalam kamus.")
        return

    data[indonesia] = inggris
    simpan_data(data)

    print("Kata berhasil ditambahkan!")


def cari_inggris(data):
    print("\n=== INDONESIA KE INGGRIS ===")

    kata = bersihkan(baca_input("Masukkan kata Indonesia: "))

    if validasi_kata(kata):
        print(validasi_kata(kata))
        return

    if kata in data:
        print("Terjemahan:", data[kata])
    else:
        print("Kata tidak ditemukan.")


def cari_indonesia(data):
    print("\n=== INGGRIS KE INDONESIA ===")

    kata = bersihkan(baca_input("Masukkan kata Inggris: "))

    if validasi_kata(kata):
        print(validasi_kata(kata))
        return

    ditemukan = False

    for indonesia, inggris in data.items():
        if inggris == kata:
            print("Terjemahan:", indonesia)
            ditemukan = True

    if not ditemukan:
        print("Kata tidak ditemukan.")


def hapus_kata(data):
    print("\n=== HAPUS KATA ===")

    kata = bersihkan(baca_input("Masukkan kata yang ingin dihapus: "))

    if validasi_kata(kata):
        print(validasi_kata(kata))
        return

    if kata in data:
        del data[kata]
        simpan_data(data)
        print("Kata berhasil dihapus!")
    else:
        print("Kata tidak ditemukan.")


def tampilkan_data(data):
    print("\n=== DAFTAR KAMUS ===")

    if not data:
        print("Kamus masih kosong.")
        return

    for nomor, (indonesia, inggris) in enumerate(data.items(), start=1):
        print(nomor, ".", indonesia, "=", inggris)


def main():
    login_pengguna()

    data = muat_data()

    while True:
        print("\n================================")
        print("          MENU KAMUS MINI")
        print("================================")
        print("1. Tambah kata")
        print("2. Indonesia ke Inggris")
        print("3. Inggris ke Indonesia")
        print("4. Hapus kata")
        print("5. Lihat semua kata")
        print("6. Keluar")
        print("================================")

        pilihan = baca_input("Pilih menu (1-6): ")

        if pilihan == "1":
            tambah_kata(data)

        elif pilihan == "2":
            cari_inggris(data)

        elif pilihan == "3":
            cari_indonesia(data)

        elif pilihan == "4":
            hapus_kata(data)

        elif pilihan == "5":
            tampilkan_data(data)

        elif pilihan == "6":
            print("Terima kasih telah menggunakan Kamus Mini!")
            break

        else:
            print("Pilihan tidak valid. Silakan coba lagi.")


if __name__ == "__main__":
    main()
