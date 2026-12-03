import tkinter as tk
from tkinter import messagebox

# Poin b: Menggunakan class untuk mengorganisir komponen GUI
class KonversiSuhuGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Konversi Suhu (Celsius ke Fahrenheit)")
        self.root.geometry("350x220")

        # Judul Aplikasi
        self.label_judul = tk.Label(root, text="Konverter Celsius ke Fahrenheit", font=("Arial", 12, "bold"))
        self.label_judul.pack(pady=10)

        # Label & Entry Input Celsius
        self.label_input = tk.Label(root, text="Masukkan Suhu (°C):", font=("Arial", 10))
        self.label_input.pack()

        self.entry_celsius = tk.Entry(root, width=25, font=("Arial", 11), justify="center")
        self.entry_celsius.pack(pady=5)

        # Frame untuk tombol Konversi dan Reset
        frame_tombol = tk.Frame(root)
        frame_tombol.pack(pady=10)

        self.btn_konversi = tk.Button(frame_tombol, text="Konversi", width=12, command=self.konversi_suhu)
        self.btn_konversi.grid(row=0, column=0, padx=5)

        self.btn_reset = tk.Button(frame_tombol, text="Reset", width=12, command=self.reset_form)
        self.btn_reset.grid(row=0, column=1, padx=5)

        # Label untuk menampilkan hasil
        self.label_hasil = tk.Label(root, text="Hasil: - °F", font=("Arial", 11, "bold"), fg="blue")
        self.label_hasil.pack(pady=10)

    # Poin a & c: Fungsi konversi suhu disertai validasi input
    def konversi_suhu(self):
        nilai_str = self.entry_celsius.get().strip()

        # Validasi 1: Cek jika input kosong
        if nilai_str == "":
            messagebox.showwarning("Peringatan", "Input suhu tidak boleh kosong!")
            return

        # Validasi 2: Cek jika input bukan angka menggunakan try-except ValueError
        try:
            celsius = float(nilai_str)
            fahrenheit = (celsius * 9 / 5) + 32
            self.label_hasil.config(text=f"Hasil: {fahrenheit:.2f} °F")
        except ValueError:
            messagebox.showerror("Input Tidak Valid", "Harap masukkan angka yang benar (contoh: 30 atau 36.5)!")
            self.entry_celsius.delete(0, tk.END)

    def reset_form(self):
        self.entry_celsius.delete(0, tk.END)
        self.label_hasil.config(text="Hasil: - °F")


if __name__ == "__main__":
    root = tk.Tk()
    app = KonversiSuhuGUI(root)
    root.mainloop()