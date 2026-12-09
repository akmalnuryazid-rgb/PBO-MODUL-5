from datetime import datetime
import tkinter as tk
from tkinter import filedialog, messagebox, ttk


# [Tugas 1.a & 1.b] Class Mahasiswa dengan atribut nim, nama, jurusan, ipk serta method __init__, info, update_ipk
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


# [Tugas 5.a & 5.b] Aplikasi GUI berbasis OOP menggunakan module tkinter
class SistemManajemenMahasiswaGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Manajemen Mahasiswa - Modul 5")
        self.root.geometry("820x560")

        # [Tugas 2.a] Dictionary untuk menyimpan objek Mahasiswa dengan NIM sebagai key
        self.data_mahasiswa = {}

        # [Tugas 3.a] Frame input data mahasiswa (NIM, Nama, Jurusan, IPK)
        frame_input = tk.LabelFrame(root, text="Form Data Mahasiswa", padx=12, pady=10)
        frame_input.pack(fill=tk.X, padx=12, pady=(10, 5))

        tk.Label(frame_input, text="NIM:").grid(row=0, column=0, sticky=tk.W, padx=5, pady=4)
        self.entry_nim = tk.Entry(frame_input, width=25)
        self.entry_nim.grid(row=0, column=1, padx=5, pady=4)

        tk.Label(frame_input, text="Nama:").grid(row=0, column=2, sticky=tk.W, padx=5, pady=4)
        self.entry_nama = tk.Entry(frame_input, width=30)
        self.entry_nama.grid(row=0, column=3, padx=5, pady=4)

        tk.Label(frame_input, text="Jurusan:").grid(row=1, column=0, sticky=tk.W, padx=5, pady=4)
        self.combo_jurusan = ttk.Combobox(
            frame_input,
            values=["Teknik Informatika", "Sistem Informasi", "Teknik Elektro", "Manajemen"],
            width=22,
        )
        self.combo_jurusan.grid(row=1, column=1, padx=5, pady=4)

        tk.Label(frame_input, text="IPK (0.00 - 4.00):").grid(
            row=1, column=2, sticky=tk.W, padx=5, pady=4
        )
        self.entry_ipk = tk.Entry(frame_input, width=30)
        self.entry_ipk.grid(row=1, column=3, padx=5, pady=4)

        # [Tugas 3.b] Tombol untuk operasi CRUD (Create, Read, Update, Delete) & Reset Form
        frame_crud = tk.Frame(root, padx=12, pady=4)
        frame_crud.pack(fill=tk.X)

        tk.Button(
            frame_crud, text="Tambah (Create)", width=15, command=self.tambah_mahasiswa
        ).pack(side=tk.LEFT, padx=4)
        tk.Button(
            frame_crud, text="Tampilkan Semua (Read)", width=20, command=self.tampilkan_semua
        ).pack(side=tk.LEFT, padx=4)
        tk.Button(
            frame_crud, text="Update Data", width=15, command=self.update_mahasiswa
        ).pack(side=tk.LEFT, padx=4)
        tk.Button(
            frame_crud, text="Hapus (Delete)", width=15, command=self.hapus_mahasiswa
        ).pack(side=tk.LEFT, padx=4)
        tk.Button(
            frame_crud, text="Bersihkan Form", width=14, command=self.bersihkan_form
        ).pack(side=tk.RIGHT, padx=4)

        # [Tugas 3.d & 3.e] Pencarian berdasarkan NIM atau Nama + Filter berdasarkan Jurusan
        frame_filter = tk.LabelFrame(root, text="Pencarian & Filter", padx=12, pady=8)
        frame_filter.pack(fill=tk.X, padx=12, pady=5)

        tk.Label(frame_filter, text="Cari (NIM / Nama):").pack(side=tk.LEFT, padx=(0, 4))
        self.entry_cari = tk.Entry(frame_filter, width=22)
        self.entry_cari.pack(side=tk.LEFT, padx=4)
        tk.Button(frame_filter, text="Cari", width=10, command=self.cari_mahasiswa).pack(
            side=tk.LEFT, padx=4
        )

        tk.Label(frame_filter, text="Filter Jurusan:").pack(side=tk.LEFT, padx=(16, 4))
        self.combo_filter_jurusan = ttk.Combobox(
            frame_filter,
            values=[
                "Semua Jurusan",
                "Teknik Informatika",
                "Sistem Informasi",
                "Teknik Elektro",
                "Manajemen",
            ],
            width=20,
            state="readonly",
        )
        self.combo_filter_jurusan.set("Semua Jurusan")
        self.combo_filter_jurusan.pack(side=tk.LEFT, padx=4)
        tk.Button(
            frame_filter, text="Terapkan Filter", width=14, command=self.filter_jurusan
        ).pack(side=tk.LEFT, padx=4)

        # [Tugas 3.c] Treeview untuk menampilkan daftar mahasiswa
        frame_tabel = tk.Frame(root, padx=12, pady=5)
        frame_tabel.pack(fill=tk.BOTH, expand=True)

        self.tree = ttk.Treeview(
            frame_tabel,
            columns=("NIM", "Nama", "Jurusan", "IPK"),
            show="headings",
        )
        self.tree.heading("NIM", text="NIM")
        self.tree.heading("Nama", text="Nama Mahasiswa")
        self.tree.heading("Jurusan", text="Jurusan")
        self.tree.heading("IPK", text="IPK")

        self.tree.column("NIM", width=120, anchor=tk.CENTER)
        self.tree.column("Nama", width=250)
        self.tree.column("Jurusan", width=220)
        self.tree.column("IPK", width=90, anchor=tk.CENTER)

        scrollbar = ttk.Scrollbar(frame_tabel, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.bind("<<TreeviewSelect>>", self.pilih_baris_tabel)

        # [Tugas 4.a, 4.b, 4.c] Fitur tambahan: rata-rata IPK, IPK tertinggi, dan export ke file teks
        frame_fitur = tk.LabelFrame(root, text="Statistik & Ekspor", padx=12, pady=8)
        frame_fitur.pack(fill=tk.X, padx=12, pady=(4, 10))

        tk.Button(
            frame_fitur, text="Rata-rata IPK", width=15, command=self.hitung_rata_ipk
        ).pack(side=tk.LEFT, padx=4)
        tk.Button(
            frame_fitur, text="IPK Tertinggi", width=15, command=self.tampil_ipk_tertinggi
        ).pack(side=tk.LEFT, padx=4)
        tk.Button(
            frame_fitur, text="Ekspor ke File (.txt)", width=18, command=self.ekspor_ke_txt
        ).pack(side=tk.LEFT, padx=4)

        self.lbl_info_stat = tk.Label(
            frame_fitur, text="Total Mahasiswa: 0", font=("Arial", 10, "bold")
        )
        self.lbl_info_stat.pack(side=tk.RIGHT, padx=6)

    # [Tugas 5.d] Validasi input form mahasiswa
    def _ambil_dan_validasi_input(self, cek_duplikat=True):
        nim = self.entry_nim.get().strip().upper()
        nama = self.entry_nama.get().strip()
        jurusan = self.combo_jurusan.get().strip()
        raw_ipk = self.entry_ipk.get().strip().replace(",", ".")

        if not nim or not nama or not jurusan or not raw_ipk:
            messagebox.showwarning("Validasi Gagal", "Semua field (NIM, Nama, Jurusan, IPK) wajib diisi!")
            return None

        try:
            ipk = float(raw_ipk)
        except ValueError:
            messagebox.showerror("Validasi Gagal", "IPK harus berupa angka desimal (contoh: 3.75)!")
            return None

        if ipk < 0.0 or ipk > 4.0:
            messagebox.showerror("Validasi Gagal", "IPK harus berada pada rentang 0.00 sampai 4.00!")
            return None

        if cek_duplikat and nim in self.data_mahasiswa:
            messagebox.showwarning(
                "Duplikat NIM", f"Mahasiswa dengan NIM '{nim}' sudah terdaftar!"
            )
            return None

        return nim, nama, jurusan, ipk

    def _render_tabel(self, daftar_objek):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for mhs in daftar_objek:
            self.tree.insert("", tk.END, values=(mhs.nim, mhs.nama, mhs.jurusan, f"{mhs.ipk:.2f}"))
        self.lbl_info_stat.config(text=f"Total Mahasiswa: {len(self.data_mahasiswa)}")

    def pilih_baris_tabel(self, event=None):
        selected = self.tree.selection()
        if selected:
            nilai = self.tree.item(selected[0])["values"]
            self.entry_nim.delete(0, tk.END)
            self.entry_nim.insert(0, nilai[0])

            self.entry_nama.delete(0, tk.END)
            self.entry_nama.insert(0, nilai[1])

            self.combo_jurusan.set(nilai[2])

            self.entry_ipk.delete(0, tk.END)
            self.entry_ipk.insert(0, nilai[3])

    def bersihkan_form(self):
        self.entry_nim.delete(0, tk.END)
        self.entry_nama.delete(0, tk.END)
        self.combo_jurusan.set("")
        self.entry_ipk.delete(0, tk.END)

    # [Tugas 2.b & 3.b] Tambah mahasiswa ke dictionary
    def tambah_mahasiswa(self):
        data = self._ambil_dan_validasi_input(cek_duplikat=True)
        if not data:
            return
        nim, nama, jurusan, ipk = data
        mhs_baru = Mahasiswa(nim, nama, jurusan, ipk)
        self.data_mahasiswa[nim] = mhs_baru
        self._render_tabel(self.data_mahasiswa.values())
        self.bersihkan_form()
        messagebox.showinfo("Berhasil", f"Data mahasiswa {mhs_baru.info()} berhasil ditambahkan.")

    # [Tugas 2.b & 3.b] Tampilkan semua mahasiswa
    def tampilkan_semua(self):
        if not self.data_mahasiswa:
            messagebox.showinfo("Info", "Belum ada data mahasiswa yang tersimpan.")
        self._render_tabel(self.data_mahasiswa.values())

    # [Tugas 3.b] Update data mahasiswa (termasuk method update_ipk)
    def update_mahasiswa(self):
        nim = self.entry_nim.get().strip().upper()
        if not nim:
            messagebox.showwarning("Peringatan", "Masukkan atau pilih NIM mahasiswa yang ingin diupdate.")
            return
        if nim not in self.data_mahasiswa:
            messagebox.showerror("Tidak Ditemukan", f"Mahasiswa dengan NIM '{nim}' tidak ada.")
            return

        data = self._ambil_dan_validasi_input(cek_duplikat=False)
        if not data:
            return
        _, nama, jurusan, ipk = data

        mhs = self.data_mahasiswa[nim]
        mhs.nama = nama
        mhs.jurusan = jurusan
        mhs.update_ipk(ipk)

        self._render_tabel(self.data_mahasiswa.values())
        messagebox.showinfo("Berhasil", f"Data NIM '{nim}' berhasil diperbarui.")

    # [Tugas 2.b & 3.b] Hapus mahasiswa berdasarkan NIM
    def hapus_mahasiswa(self):
        nim = self.entry_nim.get().strip().upper()
        if not nim:
            selected = self.tree.selection()
            if selected:
                nim = str(self.tree.item(selected[0])["values"][0]).upper()

        if not nim or nim not in self.data_mahasiswa:
            messagebox.showwarning("Peringatan", "Pilih atau masukkan NIM mahasiswa yang valid untuk dihapus.")
            return

        konfirmasi = messagebox.askyesno(
            "Konfirmasi Hapus", f"Yakin ingin menghapus mahasiswa dengan NIM '{nim}'?"
        )
        if konfirmasi:
            del self.data_mahasiswa[nim]
            self._render_tabel(self.data_mahasiswa.values())
            self.bersihkan_form()
            messagebox.showinfo("Berhasil", f"Mahasiswa NIM '{nim}' telah dihapus.")

    # [Tugas 2.b & 3.d] Cari mahasiswa berdasarkan NIM atau Nama
    def cari_mahasiswa(self):
        keyword = self.entry_cari.get().strip().lower()
        if not keyword:
            messagebox.showwarning("Peringatan", "Masukkan NIM atau Nama yang ingin dicari.")
            return

        hasil = [
            mhs for mhs in self.data_mahasiswa.values()
            if keyword in mhs.nim.lower() or keyword in mhs.nama.lower()
        ]
        self._render_tabel(hasil)
        if not hasil:
            messagebox.showinfo("Hasil Pencarian", "Tidak ada mahasiswa yang cocok dengan kata kunci.")

    # [Tugas 3.e] Filter berdasarkan jurusan
    def filter_jurusan(self):
        pilihan = self.combo_filter_jurusan.get()
        if pilihan == "Semua Jurusan":
            self._render_tabel(self.data_mahasiswa.values())
            return

        hasil = [
            mhs for mhs in self.data_mahasiswa.values()
            if mhs.jurusan.lower() == pilihan.lower()
        ]
        self._render_tabel(hasil)
        if not hasil:
            messagebox.showinfo("Filter Jurusan", f"Tidak ada data untuk jurusan '{pilihan}'.")

    # [Tugas 4.a] Hitung rata-rata IPK semua mahasiswa
    def hitung_rata_ipk(self):
        if not self.data_mahasiswa:
            messagebox.showinfo("Rata-rata IPK", "Belum ada data mahasiswa untuk dihitung.")
            return
        rata = sum(mhs.ipk for mhs in self.data_mahasiswa.values()) / len(self.data_mahasiswa)
        messagebox.showinfo(
            "Rata-rata IPK",
            f"Rata-rata IPK dari {len(self.data_mahasiswa)} mahasiswa adalah: {rata:.2f}",
        )

    # [Tugas 4.b] Tampilkan mahasiswa dengan IPK tertinggi
    def tampil_ipk_tertinggi(self):
        if not self.data_mahasiswa:
            messagebox.showinfo("IPK Tertinggi", "Belum ada data mahasiswa.")
            return
        ipk_max = max(mhs.ipk for mhs in self.data_mahasiswa.values())
        tertinggi = [mhs for mhs in self.data_mahasiswa.values() if mhs.ipk == ipk_max]
        detail = "\n".join(mhs.info() for mhs in tertinggi)
        messagebox.showinfo("Mahasiswa IPK Tertinggi", detail)

    # [Tugas 4.c] Ekspor data ke file teks (.txt)
    def ekspor_ke_txt(self):
        if not self.data_mahasiswa:
            messagebox.showwarning("Ekspor Gagal", "Tidak ada data mahasiswa untuk diekspor.")
            return

        lokasi_file = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")],
            initialfile="data_mahasiswa.txt",
            title="Simpan Data Mahasiswa ke File Teks",
        )
        if not lokasi_file:
            return

        try:
            with open(lokasi_file, "w", encoding="utf-8") as f:
                f.write("=== REKAP DATA MAHASISWA ===\n")
                f.write(f"Tanggal Ekspor: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write("-" * 60 + "\n")
                for idx, mhs in enumerate(self.data_mahasiswa.values(), start=1):
                    f.write(f"{idx}. {mhs.info()}\n")
                rata = sum(mhs.ipk for mhs in self.data_mahasiswa.values()) / len(self.data_mahasiswa)
                f.write("-" * 60 + "\n")
                f.write(f"Jumlah Mahasiswa : {len(self.data_mahasiswa)}\n")
                f.write(f"Rata-rata IPK    : {rata:.2f}\n")

            messagebox.showinfo("Ekspor Berhasil", f"Data berhasil disimpan ke:\n{lokasi_file}")
        except OSError as err:
            messagebox.showerror("Error Ekspor", f"Gagal menyimpan file: {err}")


if __name__ == "__main__":
    root = tk.Tk()
    app = SistemManajemenMahasiswaGUI(root)
    root.mainloop()