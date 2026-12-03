from abc import ABC, abstractmethod

# 4. Custom Exception: Membuat class PoinTidakValidError
class PoinTidakValidError(Exception):
    """Kesalahan jika poin bernilai negatif (< 0)."""
    pass


# 1. Abstraction: Membuat abstract class Pengguna
class Pengguna(ABC):
    def __init__(self, nama):
        self.nama = nama

    @abstractmethod
    def akses(self):
        pass


# 1 & 2. Class Turunan Member dengan Special Methods
class Member(Pengguna):
    def __init__(self, nama, poin):
        super().__init__(nama)
        # Validasi poin tidak boleh negatif (Poin 4)
        if poin < 0:
            raise PoinTidakValidError("Poin tidak boleh bernilai negatif (< 0)!")
        self.poin = poin

    # Implementasi abstract method akses()
    def akses(self):
        return f"Hak Akses {self.nama}: Akses penuh ke fitur member dan penukaran poin."

    # Special Method __str__
    def __str__(self):
        return f"Member: {self.nama} - Poin: {self.poin}"

    # Special Method __add__
    def __add__(self, other):
        return self.poin + other.poin

    # Special Method __len__
    def __len__(self):
        return len(self.nama)


# 3 & 4. Fungsi input dengan Exception Handling & Custom Exception
def input_member(urutan):
    while True:
        try:
            nama = input(f"Masukkan nama Member {urutan}: ").strip()
            if nama == "":
                raise ValueError("Nama tidak boleh kosong!")

            poin_str = input(f"Masukkan poin Member {urutan}: ").strip()
            # Cek jika input kosong
            if poin_str == "":
                raise ValueError("Input poin tidak boleh kosong!")

            # Konversi ke integer (otomatis memicu ValueError jika bukan angka)
            poin = int(poin_str)

            # Membuat objek Member (memicu PoinTidakValidError jika poin < 0)
            return Member(nama, poin)

        except ValueError as ve:
            print(f"[Error Input] {ve} (Pastikan poin berupa angka dan tidak kosong). Silakan coba lagi.\n")
        except PoinTidakValidError as pe:
            print(f"[Error Validasi Poin] {pe} Silakan masukkan poin >= 0.\n")


# 5. Program Utama: Buat 2 objek Member dan tampilkan hasilnya
if __name__ == "__main__":
    print("=== Program Manajemen Poin Member ===")
    m1 = input_member(1)
    print()
    m2 = input_member(2)

    print("\n=== Hasil Informasi Member ===")
    # Info Member menggunakan print() (__str__) dan hak akses
    print(m1)
    print(m1.akses())
    print(m2)
    print(m2.akses())

    # Jumlah poin menggunakan m1 + m2 (__add__)
    print(f"\nTotal Poin ({m1.nama} + {m2.nama}): {m1 + m2}")

    # Panjang nama menggunakan len(m1) (__len__)
    print(f"Panjang karakter nama '{m1.nama}': {len(m1)} huruf")