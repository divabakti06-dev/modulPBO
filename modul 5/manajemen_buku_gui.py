import tkinter as tk
from tkinter import messagebox, ttk

# Class model untuk objek Tugas
class Tugas:
    def __init__(self, judul, deskripsi, status="Belum Selesai"):
        self.judul = judul
        self.deskripsi = deskripsi
        self.status = status


# Poin a: Aplikasi GUI untuk manajemen tugas (to-do list)
class AplikasiTodoList:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi Manajemen Tugas (To-Do List)")
        self.root.geometry("650x430")

        # Poin b: List of objects untuk menyimpan data tugas
        self.daftar_tugas = []

        # --- Frame Input ---
        frame_input = tk.Frame(root, padx=10, pady=10)
        frame_input.pack()

        tk.Label(frame_input, text="Nama Tugas:").grid(row=0, column=0, sticky=tk.W)
        self.entry_judul = tk.Entry(frame_input, width=35)
        self.entry_judul.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(frame_input, text="Deskripsi:").grid(row=1, column=0, sticky=tk.W)
        self.entry_deskripsi = tk.Entry(frame_input, width=35)
        self.entry_deskripsi.grid(row=1, column=1, padx=5, pady=5)

        # --- Frame Tombol Fitur (Poin c) ---
        frame_tombol = tk.Frame(root, padx=10, pady=5)
        frame_tombol.pack()

        tk.Button(frame_tombol, text="Tambah Tugas", width=13, command=self.tambah_tugas).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_tombol, text="Edit Tugas", width=13, command=self.edit_tugas).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_tombol, text="Tandai Selesai", width=13, command=self.tandai_selesai).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_tombol, text="Hapus Tugas", width=13, command=self.hapus_tugas).pack(side=tk.LEFT, padx=4)

        # --- Frame Tabel Treeview (Poin d) ---
        frame_tabel = tk.Frame(root, padx=10, pady=10)
        frame_tabel.pack(fill=tk.BOTH, expand=True)

        self.tree = ttk.Treeview(frame_tabel, columns=("Tugas", "Deskripsi", "Status"), show="headings")
        self.tree.heading("Tugas", text="Nama Tugas")
        self.tree.heading("Deskripsi", text="Deskripsi")
        self.tree.heading("Status", text="Status")

        self.tree.column("Tugas", width=180)
        self.tree.column("Deskripsi", width=280)
        self.tree.column("Status", width=120, anchor="center")
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Scrollbar untuk Treeview
        scrollbar = ttk.Scrollbar(frame_tabel, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Event klik baris pada tabel agar data otomatis masuk ke kolom Entry saat akan diedit
        self.tree.bind("<<TreeviewSelect>>", self.pilih_baris)

    def refresh_tabel(self):
        # Mengosongkan isi Treeview lalu memuat ulang dari list self.daftar_tugas
        for item in self.tree.get_children():
            self.tree.delete(item)
        for tugas in self.daftar_tugas:
            self.tree.insert("", tk.END, values=(tugas.judul, tugas.deskripsi, tugas.status))

    def bersihkan_input(self):
        self.entry_judul.delete(0, tk.END)
        self.entry_deskripsi.delete(0, tk.END)

    def pilih_baris(self, event):
        selected = self.tree.selection()
        if selected:
            index = self.tree.index(selected[0])
            tugas = self.daftar_tugas[index]
            self.bersihkan_input()
            self.entry_judul.insert(0, tugas.judul)
            self.entry_deskripsi.insert(0, tugas.deskripsi)

    # Fitur 1: Tambah Tugas
    def tambah_tugas(self):
        judul = self.entry_judul.get().strip()
        deskripsi = self.entry_deskripsi.get().strip()

        if judul and deskripsi:
            tugas_baru = Tugas(judul, deskripsi)
            self.daftar_tugas.append(tugas_baru)
            self.refresh_tabel()
            self.bersihkan_input()
            messagebox.showinfo("Sukses", "Tugas berhasil ditambahkan!")
        else:
            messagebox.showwarning("Peringatan", "Harap isi Nama Tugas dan Deskripsi!")

    # Fitur 2: Edit Tugas
    def edit_tugas(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih tugas pada tabel yang ingin diedit!")
            return

        judul_baru = self.entry_judul.get().strip()
        deskripsi_baru = self.entry_deskripsi.get().strip()

        if judul_baru and deskripsi_baru:
            index = self.tree.index(selected[0])
            self.daftar_tugas[index].judul = judul_baru
            self.daftar_tugas[index].deskripsi = deskripsi_baru
            self.refresh_tabel()
            self.bersihkan_input()
            messagebox.showinfo("Sukses", "Tugas berhasil diperbarui!")
        else:
            messagebox.showwarning("Peringatan", "Nama Tugas dan Deskripsi tidak boleh kosong!")

    # Fitur 3: Tandai Selesai
    def tandai_selesai(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih tugas yang ingin ditandai selesai!")
            return

        index = self.tree.index(selected[0])
        self.daftar_tugas[index].status = "Selesai"
        self.refresh_tabel()
        self.bersihkan_input()
        messagebox.showinfo("Sukses", f"Tugas '{self.daftar_tugas[index].judul}' ditandai Selesai!")

    # Fitur 4: Hapus Tugas
    def hapus_tugas(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih tugas yang ingin dihapus!")
            return

        index = self.tree.index(selected[0])
        nama_tugas = self.daftar_tugas[index].judul
        del self.daftar_tugas[index]
        self.refresh_tabel()
        self.bersihkan_input()
        messagebox.showinfo("Sukses", f"Tugas '{nama_tugas}' berhasil dihapus!")


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiTodoList(root)
    root.mainloop()