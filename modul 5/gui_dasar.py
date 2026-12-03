import tkinter as tk
from tkinter import messagebox

class AplikasiGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi GUI Sederhana")
        self.root.geometry("320x240")

        # Poin a: Komponen 1 - Label
        self.label = tk.Label(root, text="Masukkan Teks / Nama Anda:", font=("Arial", 11))
        self.label.pack(pady=10)

        # Poin a: Komponen 2 - Entry
        self.entry = tk.Entry(root, width=30)
        self.entry.pack(pady=5)

        # Poin a & b: Komponen 3 - Button Tampilkan ke Messagebox
        self.button_tampil = tk.Button(root, text="Tampilkan Pesan", command=self.tampilkan_isi)
        self.button_tampil.pack(pady=5)

        # Poin c: Tambahan Button untuk menghapus isi Entry
        self.button_hapus = tk.Button(root, text="Hapus", command=self.hapus_entry)
        self.button_hapus.pack(pady=5)

        # Button Keluar
        self.exit_button = tk.Button(root, text="Keluar", command=root.quit)
        self.exit_button.pack(pady=5)

    # Poin b: Fungsi menampilkan isi Entry di messagebox
    def tampilkan_isi(self):
        teks = self.entry.get().strip()
        if teks:
            messagebox.showinfo("Info Input", f"Isi Entry: {teks}")
        else:
            messagebox.showwarning("Peringatan", "Kolom input masih kosong!")

    # Poin c: Fungsi untuk menghapus seluruh isi Entry
    def hapus_entry(self):
        self.entry.delete(0, tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiGUI(root)
    root.mainloop()