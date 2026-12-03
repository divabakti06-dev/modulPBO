# 1. Class Parent: Karyawan
class Karyawan:
    def __init__(self, nama, gaji_pokok):
        self.nama = nama
        self.gaji_pokok = gaji_pokok

    def info_gaji(self):
        return f"Karyawan: {self.nama} | Gaji Pokok: Rp{self.gaji_pokok:,}"

# 2. Child Class: Manager (inherits Karyawan)
class Manager(Karyawan):
    def __init__(self, nama, gaji_pokok, tunjangan):
        super().__init__(nama, gaji_pokok)
        self.tunjangan = tunjangan

    # Override method info_gaji()
    def info_gaji(self):
        gaji_total = self.gaji_pokok + self.tunjangan
        return f"Manager: {self.nama} | Gaji Total: Rp{gaji_total:,} (Pokok: Rp{self.gaji_pokok:,} + Tunjangan: Rp{self.tunjangan:,})"

# 3. Child Class: Programmer (inherits Karyawan)
class Programmer(Karyawan):
    def __init__(self, nama, gaji_pokok, bonus):
        super().__init__(nama, gaji_pokok)
        self.bonus = bonus

    # Override method info_gaji()
    def info_gaji(self):
        gaji_total = self.gaji_pokok + self.bonus
        return f"Programmer: {self.nama} | Gaji Total: Rp{gaji_total:,} (Pokok: Rp{self.gaji_pokok:,} + Bonus: Rp{self.bonus:,})"

# 4. Composition: Class Departemen
class Departemen:
    def __init__(self, nama_departemen):
        self.nama_departemen = nama_departemen
        self.daftar_karyawan = []  # List of objects

    def tambah_karyawan(self, karyawan):
        self.daftar_karyawan.append(karyawan)

    def tampilkan_karyawan(self):
        print(f"=== Daftar Karyawan Departemen {self.nama_departemen} ===")
        for k in self.daftar_karyawan:
            print(k.info_gaji())

# 5. Instansiasi & Demonstrasi
# a. Buat 2 Manager dan 2 Programmer
mgr1 = Manager("Budi Santoso", 8000000, 3000000)
mgr2 = Manager("Rina Wijaya", 8500000, 3500000)
prog1 = Programmer("Andi Pratama", 6000000, 1500000)
prog2 = Programmer("Siti Aminah", 6500000, 2000000)

# b. Tambahkan ke dalam departemen
dept_it = Departemen("Teknologi Informasi")
dept_it.tambah_karyawan(mgr1)
dept_it.tambah_karyawan(mgr2)
dept_it.tambah_karyawan(prog1)
dept_it.tambah_karyawan(prog2)

# c. Tampilkan info gaji semua karyawan
dept_it.tampilkan_karyawan()