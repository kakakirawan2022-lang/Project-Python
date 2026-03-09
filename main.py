# ==============================
# PROGRAM MANAJEMEN TUGAS SEKOLAH
# ==============================

username = "admin"
password = "123"

data_tugas = []

# ---------- LOGIN ----------
def login():
    print("=== LOGIN ===")
    while True:
        user = input("Username: ")
        pw = input("Password: ")

        if user == username and pw == password:
            print("Login berhasil\n")
            break
        else:
            print("Login salah\n")

# ---------- TAMBAH TUGAS ----------
def tambah_tugas():
    nama = input("Nama tugas: ")
    mapel = input("Mata pelajaran: ")

    tugas = {
        "nama": nama,
        "mapel": mapel
    }

    data_tugas.append(tugas)
    print("Tugas berhasil ditambah")

# ---------- LIHAT TUGAS ----------
def lihat_tugas():
    if len(data_tugas) == 0:
        print("Belum ada tugas")
    else:
        print("\nDaftar Tugas:")
        for i in range(len(data_tugas)):
            print(i+1, data_tugas[i]["nama"], "-", data_tugas[i]["mapel"])

# ---------- EDIT TUGAS ----------
def edit_tugas():
    lihat_tugas()
    if len(data_tugas) > 0:
        nomor = int(input("Pilih nomor tugas: ")) - 1

        nama = input("Nama tugas baru: ")
        mapel = input("Mapel baru: ")

        data_tugas[nomor]["nama"] = nama
        data_tugas[nomor]["mapel"] = mapel

        print("Tugas berhasil diubah")

# ---------- HAPUS TUGAS ----------
def hapus_tugas():
    lihat_tugas()
    if len(data_tugas) > 0:
        nomor = int(input("Pilih nomor yang dihapus: ")) - 1
        data_tugas.pop(nomor)
        print("Tugas berhasil dihapus")

# ---------- MENU ----------
def menu():
    while True:
        print("\n=== MENU ===")
        print("1. Tambah Tugas")
        print("2. Lihat Tugas")
        print("3. Edit Tugas")
        print("4. Hapus Tugas")
        print("5. Keluar")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            tambah_tugas()
        elif pilih == "2":
            lihat_tugas()
        elif pilih == "3":
            edit_tugas()
        elif pilih == "4":
            hapus_tugas()
        elif pilih == "5":
            print("Program selesai")
            break
        else:
            print("Menu tidak ada")

# ---------- PROGRAM ----------
login()
menu()