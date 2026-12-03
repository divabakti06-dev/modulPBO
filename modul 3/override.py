import math

# Poin a: Membuat parent class Bentuk dengan method luas() mengembalikan 0
class Bentuk:
    def luas(self):
        return 0

# Poin b: Membuat child class Persegi yang meng-override method luas()
class Persegi(Bentuk):
    def __init__(self, sisi):
        self.sisi = sisi

    def luas(self):
        return self.sisi * self.sisi

# Poin b: Membuat child class Lingkaran yang meng-override method luas()
class Lingkaran(Bentuk):
    def __init__(self, jari_jari):
        self.jari_jari = jari_jari

    def luas(self):
        return math.pi * self.jari_jari * self.jari_jari

# Poin c: Demonstrasi pemanggilan method luas() dari objek masing-masing class
b = Bentuk()
p = Persegi(5)
l = Lingkaran(7)

print(f"Luas Bentuk: {b.luas()}")
print(f"Luas Persegi: {p.luas()}")
print(f"Luas Lingkaran: {l.luas():.2f}")