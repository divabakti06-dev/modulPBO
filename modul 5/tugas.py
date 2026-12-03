import tkinter as tk
from tkinter import messagebox, ttk, filedialog

# 1. Class Mahasiswa
class Mahasiswa:
    def __init__(self, nim, nama, jurusan, ipk):
        self.nim = nim
        self.nama = nama
        self.jurusan = jurusan
        self.ipk = float(ipk)

    def info(self):
        return f"{self.nim} - {self.nama} ({self.jurusan}) | IPK: {self.ipk:.2f}"

    def update_ipk(self, ipk_baru):
        self.ipk = float(ipk_baru)


# 5. Aplikasi GUI berpendekatan OOP menggunakan Tkinter
class SistemManajemenMahasiswa:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Manajemen Mahasiswa - STITEK")
        self.root.geometry("820x560")

        # 2a. Collections: Dictionary menyimpan objek Mahasiswa dengan NIM sebagai key
        self.data_mahasiswa = {}

        # Data awal contoh (opsional, agar tabel langsung terlihat saat dijalankan)
        self._isi_data_awal()

        # --- 3a. Frame Input Data Mahasiswa ---
        frame_input = tk.LabelFrame(root, text="Form Data Mahasiswa", padx=10, pady=10)
        frame_input.pack(fill=tk.X, padx=10, pady=5)

        tk.Label(frame_input, text="NIM:").grid(row=0, column=0, sticky=tk.W, pady=3)
        self.entry_nim = tk.Entry(frame_input, width=25)
        self.entry_nim.grid(row=0, column=1, padx=5, pady=3)

        tk.Label(frame_input, text="Nama:").grid(row=0, column=2, sticky=tk.W, padx=(15, 0), pady=3)
        self.entry_nama = tk.Entry(frame_input, width=35)
        self.entry_nama.grid(row=0, column=3, padx=5, pady=3)

        tk.Label(frame_input, text="Jurusan:").grid(row=1, column=0, sticky=tk.W, pady=3)
        self.combo_jurusan = ttk.Combobox(
            frame_input,
            values=["Teknik Informatika", "Teknik Elektro", "Teknik Sipil", "Sistem Informasi"],
            width=22
        )
        self.combo_jurusan.grid(row=1, column=1, padx=5, pady=3)

        tk.Label(frame_input, text="IPK (0.00 - 4.00):").grid(row=1, column=2, sticky=tk.W, padx=(15, 0), pady=3)
        self.entry_ipk = tk.Entry(frame_input, width=35)
        self.entry_ipk.grid(row=1, column=3, padx=5, pady=3)

        # --- 3b. Frame Tombol Operasi CRUD ---
        frame_crud = tk.Frame(root, padx=10, pady=5)
        frame_crud.pack(fill=tk.X)

        tk.Button(frame_crud, text="Tambah (Create)", width=15, command=self.tambah_mahasiswa).pack(side=tk.LEFT, padx=3)
        tk.Button(frame_crud, text="Update Data/IPK", width=15, command=self.update_mahasiswa).pack(side=tk.LEFT, padx=3)
        tk.Button(frame_crud, text="Hapus (Delete)", width=15, command=self.hapus_mahasiswa).pack(side=tk.LEFT, padx=3)
        tk.Button(frame_crud, text="Tampilkan Semua", width=15, command=self.tampilkan_semua).pack(side=tk.LEFT, padx=3)
        tk.Button(frame_crud, text="Bersihkan Form", width=14, command=self.bersihkan_form).pack(side=tk.LEFT, padx=3)

        # --- 3d & 3e. Frame Pencarian & Filter Jurusan ---
        frame_filter = tk.LabelFrame(root, text="Pencarian & Filter", padx=10, pady=8)
        frame_filter.pack(fill=tk.X, padx=10, pady=5)

        tk.Label(frame_filter, text="Cari (NIM / Nama):").pack(side=tk.LEFT)
        self.entry_cari = tk.Entry(frame_filter, width=25)
        self.entry_cari.pack(side=tk.LEFT, padx=5)
        tk.Button(frame_filter, text="Cari", width=10, command=self.cari_mahasiswa).pack(side=tk.LEFT, padx=3)

        tk.Label(frame_filter, text="Filter Jurusan:").pack(side=tk.LEFT, padx=(20, 5))
        self.combo_filter_jurusan = ttk.Combobox(
            frame_filter,
            values=["Semua Jurusan", "Teknik Informatika", "Teknik Elektro", "Teknik Sipil", "Sistem Informasi"],
            state="readonly",
            width=20
        )
        self.combo_filter_jurusan.set("Semua Jurusan")
        self.combo_filter_jurusan.pack(side=tk.LEFT, padx=5)
        tk.Button(frame_filter, text="Filter", width=10, command=self.filter_jurusan).pack(side=tk.LEFT, padx=3)

        # --- 3c. Treeview untuk Menampilkan Daftar Mahasiswa ---
        frame_tabel = tk.Frame(root, padx=10, pady=5)
        frame_tabel.pack(fill=tk.BOTH, expand=True)

        self.tree = ttk.Treeview(frame_tabel, columns=("NIM", "Nama", "Jurusan", "IPK"), show="headings")
        self.tree.heading("NIM", text="NIM")
        self.tree.heading("Nama", text="Nama Mahasiswa")
        self.tree.heading("Jurusan", text="Jurusan")
        self.tree.heading("IPK", text="IPK")

        self.tree.column("NIM", width=120, anchor="center")
        self.tree.column("Nama", width=260)
        self.tree.column("Jurusan", width=220)
        self.tree.column("IPK", width=100, anchor="center")
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(frame_tabel, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Klik baris tabel untuk mengisi form otomatis
        self.tree.bind("<<TreeviewSelect>>", self.pilih_baris)

        # --- 4. Frame Fitur Tambahan (Rata-rata IPK, IPK Tertinggi, Eksport Teks) ---
        frame_ekstra = tk.LabelFrame(root, text="Statistik & Laporan", padx=10, pady=8)
        frame_ekstra.pack(fill=tk.X, padx=10, pady=8)

        tk.Button(frame_ekstra, text="Hitung Rata-Rata IPK", command=self.hitung_rata_ipk).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_ekstra, text="Mahasiswa IPK Tertinggi", command=self.tampilkan_ipk_tertinggi).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_ekstra, text="Eksport ke File Teks (.txt)", command=self.eksport_ke_txt).pack(side=tk.RIGHT, padx=5)

        self.label_statistik = tk.Label(frame_ekstra, text="Statistik: -", font=("Arial", 9, "bold"), fg="navy")
        self.label_statistik.pack(side=tk.LEFT, padx=15)

        # Muat tabel pertama kali
        self.tampilkan_semua()

    def _isi_data_awal(self):
        contoh = [
            Mahasiswa("20240101", "Ahmad Fauzi", "Teknik Informatika", 3.75),
            Mahasiswa("20240102", "Siti Nurhaliza", "Sistem Informasi", 3.88),
            Mahasiswa("20240103", "Budi Santoso", "Teknik Elektro", 3.40),
        ]
        for m in contoh:
            self.data_mahasiswa[m.nim] = m

    # 5d. Validasi Input
    def validasi_input(self, cek_duplikat_nim=True):
        nim = self.entry_nim.get().strip()
        nama = self.entry_nama.get().strip()
        jurusan = self.combo_jurusan.get().strip()
        ipk_str = self.entry_ipk.get().strip()

        if not nim or not nama or not jurusan or not ipk_str:
            messagebox.showwarning("Validasi Input", "Semua kolom (NIM, Nama, Jurusan, IPK) wajib diisi!")
            return None

        if cek_duplikat_nim and nim in self.data_mahasiswa:
            messagebox.showerror("Validasi NIM", f"NIM '{nim}' sudah terdaftar! Gunakan NIM lain atau klik Update.")
            return None

        try:
            ipk = float(ipk_str)
            if ipk < 0.0 or ipk > 4.0:
                messagebox.showerror("Validasi IPK", "Nilai IPK harus berada di antara 0.00 hingga 4.00!")
                return None
        except ValueError:
            messagebox.showerror("Validasi IPK", "IPK harus berupa angka desimal (contoh: 3.65)!")
            return None

        return nim, nama, jurusan, ipk

    def refresh_treeview(self, daftar_objek):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for mhs in daftar_objek:
            self.tree.insert("", tk.END, values=(mhs.nim, mhs.nama, mhs.jurusan, f"{mhs.ipk:.2f}"))

    def bersihkan_form(self):
        self.entry_nim.config(state="normal")
        self.entry_nim.delete(0, tk.END)
        self.entry_nama.delete(0, tk.END)
        self.combo_jurusan.set("")
        self.entry_ipk.delete(0, tk.END)

    def pilih_baris(self, event):
        selected = self.tree.selection()
        if selected:
            values = self.tree.item(selected[0])["values"]
            nim = str(values[0])
            if nim in self.data_mahasiswa:
                mhs = self.data_mahasiswa[nim]
                self.bersihkan_form()
                self.entry_nim.insert(0, mhs.nim)
                self.entry_nim.config(state="disabled")  # NIM sebagai primary key dikunci saat mode edit
                self.entry_nama.insert(0, mhs.nama)
                self.combo_jurusan.set(mhs.jurusan)
                self.entry_ipk.insert(0, str(mhs.ipk))

    # --- 2b & 3b. Fungsi CRUD ---
    def tambah_mahasiswa(self):
        hasil = self.validasi_input(cek_duplikat_nim=True)
        if not hasil:
            return

        nim, nama, jurusan, ipk = hasil
        self.data_mahasiswa[nim] = Mahasiswa(nim, nama, jurusan, ipk)
        self.tampilkan_semua()
        self.bersihkan_form()
        messagebox.showinfo("Sukses", f"Mahasiswa '{nama}' berhasil ditambahkan.")

    def update_mahasiswa(self):
        nim = self.entry_nim.get().strip()
        if nim not in self.data_mahasiswa:
            messagebox.showwarning("Peringatan", "Pilih data mahasiswa dari tabel terlebih dahulu untuk di-update!")
            return

        hasil = self.validasi_input(cek_duplikat_nim=False)
        if not hasil:
            return

        _, nama, jurusan, ipk = hasil
        mhs = self.data_mahasiswa[nim]
        mhs.nama = nama
        mhs.jurusan = jurusan
        mhs.update_ipk(ipk)  # Memanggil method update_ipk() dari class Mahasiswa

        self.tampilkan_semua()
        self.bersihkan_form()
        messagebox.showinfo("Sukses", f"Data mahasiswa NIM '{nim}' berhasil diperbarui.")

    def hapus_mahasiswa(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih baris mahasiswa di tabel yang akan dihapus!")
            return

        nim = str(self.tree.item(selected[0])["values"][0])
        if nim in self.data_mahasiswa:
            konfirmasi = messagebox.askyesno("Konfirmasi Hapus", f"Yakin ingin menghapus data NIM {nim}?")