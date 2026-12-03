# Poin a: Membuat class Penulis dengan atribut nama
class Penulis:
    def __init__(self, nama):
        self.nama = nama

# Poin b: Membuat class Buku yang memiliki Penulis (composition)
class Buku:
    def __init__(self, judul, penulis):
        self.judul = judul
        self.penulis = penulis  # Menyimpan objek Penulis sebagai atribut

    def info(self):
        return f"Buku '{self.judul}' ditulis oleh {self.penulis.nama}"

# Poin c: Demonstrasi cara mengakses data penulis dari objek buku
penulis1 = Penulis("Andrea Hirata")
buku1 = Buku("Laskar Pelangi", penulis1)

# Cara 1: Mengakses melalui method info()
print(buku1.info())

# Cara 2: Mengakses atribut objek Penulis secara langsung melalui objek Buku
print(f"Nama Penulis: {buku1.penulis.nama}")