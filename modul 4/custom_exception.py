# Definisi Custom Exception
class UmurTidakValidError(Exception):
    """Kesalahan untuk umur yang tidak masuk akal."""
    pass

# Poin b: Custom exception jika umur < 5
class UmurTerlaluMudaError(Exception):
    """Kesalahan jika umur terlalu muda (di bawah 5 tahun)."""
    pass

# Poin c: Custom exception jika umur > 100
class UmurTerlaluTuaError(Exception):
    """Kesalahan jika umur melebihi batas maksimum 100 tahun."""
    pass

# Poin e: Custom exception jika umur < 18 saat daftar akun
class AkunTidakDiizinkanError(Exception):
    """Kesalahan jika umur belum memenuhi syarat pembuatan akun (minimal 18 tahun)."""
    pass


# Fungsi validasi umur (mencakup poin b & c)
def set_umur(umur):
    if umur < 0:
        raise UmurTidakValidError("Umur tidak boleh negatif!")
    if umur < 5:
        raise UmurTerlaluMudaError("Umur terlalu muda! Minimal umur adalah 5 tahun.")
    if umur > 100:
        raise UmurTerlaluTuaError("Umur terlalu tua! Maksimal umur adalah 100 tahun.")
    return umur


# Poin e: Fungsi baru daftar_akun(umur)
def daftar_akun(umur):
    if umur < 18:
        raise AkunTidakDiizinkanError("Pendaftaran ditolak! Umur minimal untuk daftar akun adalah 18 tahun.")
    return f"Akun berhasil didaftarkan untuk pengguna berusia {umur} tahun."


if __name__ == "__main__":
    # Poin d: Perulangan while True agar user bisa input berkali-kali hingga valid
    while True:
        try:
            u = int(input("Masukkan umur: "))
            umur = set_umur(u)
        except ValueError:
            print("Input harus berupa bilangan bulat! Silakan coba lagi.\n")
        except (UmurTidakValidError, UmurTerlaluMudaError, UmurTerlaluTuaError) as e:
            print(f"Error Validasi Umur: {e} Silakan coba lagi.\n")
        else:
            print("Umur berhasil disimpan:", umur)
            break  # Keluar dari loop jika umur sudah valid

    # Demonstrasi fungsi daftar_akun() (Poin e)
    print("\n--- Proses Pendaftaran Akun ---")
    try:
        status = daftar_akun(umur)
    except AkunTidakDiizinkanError as e:
        print("Gagal Daftar:", e)
    else:
        print(status)