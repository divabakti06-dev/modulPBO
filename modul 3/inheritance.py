# Poin b: Membuat parent class Person
class Person:
    def __init__(self, nama, umur):
        self.nama = nama
        self.umur = umur

    def info(self):
        return f"Person: {self.nama} ({self.umur} tahun)"

# Poin c & d: Membuat child class Mahasiswa yang mewarisi Person menggunakan super()
class Mahasiswa(Person):
    def __init__(self, nama, umur, nim):
        super().__init__(nama, umur)  # Inisialisasi atribut dari parent class
        self.nim = nim

    def info(self):
        return f"Mahasiswa: {self.nama}, NIM: {self.nim} ({self.umur} tahun)"

# Poin e: Instansiasi objek dan memanggil method info()
p = Person("Budi", 30)
m = Mahasiswa("Siti", 20, "202401001")

print(p.info())
print(m.info())