# Poin a: Membuat dua class berbeda dengan method nyalakan()
class Laptop:
    def nyalakan(self):
        return "Laptop menyala: Booting sistem operasi..."

class Smartphone:
    def nyalakan(self):
        return "Smartphone menyala: Menampilkan layar kunci..."

# Poin b: Membuat fungsi tes_nyala(obj) yang memanggil method nyalakan()
def tes_nyala(obj):
    print(obj.nyalakan())

# Poin c: Demonstrasi duck typing dengan memanggil fungsi untuk kedua objek
laptop = Laptop()
hp = Smartphone()

tes_nyala(laptop)
tes_nyala(hp)