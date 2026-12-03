class Mahasiswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def __str__(self):
        return f"Nama: {self.nama}, Nilai: {self.nilai}"

    def __gt__(self, other):
        return self.nilai > other.nilai

    def __add__(self, other):
        return self.nilai + other.nilai

    def __mul__(self, faktor):
        return self.nilai * faktor

    # Poin b: Menambahkan method __len__ untuk mengembalikan panjang nama mahasiswa
    def __len__(self):
        return len(self.nama)

    # Poin c: Mengimplementasikan method __eq__ untuk membandingkan kesetaraan nilai
    def __eq__(self, other):
        return self.nilai == other.nilai


# Poin d: Membuat minimal 2 objek Mahasiswa dan demonstrasi
m1 = Mahasiswa("Pouster", 80)
m2 = Mahasiswa("Ahmad", 90)
m3 = Mahasiswa("Budi", 80)

# 1. Representasi string (print(obj))
print(m1)
print(m2)
print(f"Panjang nama {m1.nama}: {len(m1)} karakter")

# 2. Perbandingan kesetaraan nilai menggunakan ==
print(f"Apakah nilai {m1.nama} == {m2.nama}? {m1 == m2}")
print(f"Apakah nilai {m1.nama} == {m3.nama}? {m1 == m3}")

# 3. Operasi matematika (m1 + m2 dan m1 * 2)
print("Total nilai (m1 + m2):", m1 + m2)
print("Nilai m1 * 2 =", m1 * 2)

# 4. Mengurutkan objek menggunakan sorted() dengan key=lambda
list_mahasiswa = [m2, m1, m3]
urut_nilai = sorted(list_mahasiswa, key=lambda x: x.nilai)

print("\nDaftar Mahasiswa setelah diurutkan berdasarkan nilai (terendah ke tertinggi):")
for m in urut_nilai:
    print(m)