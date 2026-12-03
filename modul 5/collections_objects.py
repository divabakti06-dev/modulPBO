# Poin a: Membuat class Buku dengan atribut judul, penulis, tahun
class Buku:
    def __init__(self, judul, penulis, tahun):
        self.judul = judul
        self.penulis = penulis
        self.tahun = tahun

    def info(self):
        return f"'{self.judul}' oleh {self.penulis} ({self.tahun})"

# Poin b: Membuat list yang berisi 5 objek buku
daftar_buku = [
    Buku("Laskar Pelangi", "Andrea Hirata", 2005),
    Buku("Sang Pemimpi", "Andrea Hirata", 2006),
    Buku("Bumi Manusia", "Pramoedya Ananta Toer", 1980),
    Buku("Negeri 5 Menara", "Ahmad Fuadi", 2009),
    Buku("Filosofi Teras", "Henry Manampiring", 2018)
]

# Poin c: Implementasi fungsi untuk mencari buku berdasarkan penulis
def cari_buku_by_penulis(list_buku, nama_penulis):
    hasil = []
    for buku in list_buku:
        if nama_penulis.lower() in buku.penulis.lower():
            hasil.append(buku)
    return hasil

# Poin d: Menampilkan hasil pencarian
print("=== Semua Daftar Buku ===")
for b in daftar_buku:
    print(b.info())

keyword_penulis = "Andrea Hirata"
hasil_pencarian = cari_buku_by_penulis(daftar_buku, keyword_penulis)

print(f"\n=== Hasil Pencarian Buku Penulis: '{keyword_penulis}' ===")
if hasil_pencarian:
    for b in hasil_pencarian:
        print(b.info())
else:
    print("Buku tidak ditemukan.")