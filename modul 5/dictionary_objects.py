# Poin a: Membuat class Pelanggan dengan atribut id_pelanggan, nama, email
class Pelanggan:
    def __init__(self, id_pelanggan, nama, email):
        self.id_pelanggan = id_pelanggan
        self.nama = nama
        self.email = email

    def info(self):
        return f"{self.nama} (Email: {self.email})"

# Poin b: Membuat dictionary yang menyimpan objek pelanggan dengan id sebagai key
data_pelanggan = {
    "PLG01": Pelanggan("PLG01", "Budi Santoso", "budi@email.com"),
    "PLG02": Pelanggan("PLG02", "Siti Aminah", "siti@email.com"),
    "PLG03": Pelanggan("PLG03", "Andi Wijaya", "andi@email.com")
}

# Poin c: Implementasi fungsi untuk menambah, menghapus, dan mencari pelanggan
def tambah_pelanggan(kamus, pelanggan):
    kamus[pelanggan.id_pelanggan] = pelanggan
    print(f"[+] Pelanggan '{pelanggan.nama}' berhasil ditambahkan.")

def hapus_pelanggan(kamus, id_pelanggan):
    if id_pelanggan in kamus:
        terhapus = kamus.pop(id_pelanggan)
        print(f"[-] Pelanggan '{terhapus.nama}' ({id_pelanggan}) berhasil dihapus.")
    else:
        print(f"[!] ID '{id_pelanggan}' tidak ditemukan, gagal menghapus.")

def cari_pelanggan(kamus, id_pelanggan):
    if id_pelanggan in kamus:
        print(f"[?] Ditemukan: {id_pelanggan} -> {kamus[id_pelanggan].info()}")
    else:
        print(f"[!] Pelanggan dengan ID '{id_pelanggan}' tidak ditemukan.")

# Poin d: Fungsi untuk menampilkan seluruh daftar pelanggan
def tampilkan_semua(kamus):
    print("\n=== Daftar Pelanggan ===")
    for id_plg, plg in kamus.items():
        print(f"{id_plg}: {plg.info()}")
    print("========================\n")


# --- Demonstrasi Program ---
tampilkan_semua(data_pelanggan)

# Menambah pelanggan baru
plg_baru = Pelanggan("PLG04", "Dewi Lestari", "dewi@email.com")
tambah_pelanggan(data_pelanggan, plg_baru)

# Mencari pelanggan
cari_pelanggan(data_pelanggan, "PLG02")

# Menghapus pelanggan
hapus_pelanggan(data_pelanggan, "PLG01")

# Menampilkan daftar akhir setelah perubahan
tampilkan_semua(data_pelanggan)