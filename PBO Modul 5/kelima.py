import tkinter as tk
from tkinter import messagebox, ttk


# [Latihan 5.b] Class representasi objek tugas untuk disimpan dalam list of objects
class Tugas:
    def __init__(self, judul, prioritas="Sedang", selesai=False):
        self.judul = judul
        self.prioritas = prioritas
        self.selesai = selesai

    def status_teks(self):
        return "Selesai" if self.selesai else "Belum Selesai"


# [Latihan 5.a] Aplikasi GUI untuk manajemen tugas (to-do list)
class AplikasiTodoGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Manajemen Tugas (To-Do List OOP)")
        self.root.geometry("620x420")

        # [Latihan 5.b] List of objects untuk menyimpan data tugas
        self.daftar_tugas = []

        # Frame Input
        frame_input = tk.Frame(root, padx=10, pady=10)
        frame_input.pack(fill=tk.X)

        tk.Label(frame_input, text="Judul Tugas:").grid(row=0, column=0, sticky=tk.W, padx=5)
        self.entry_tugas = tk.Entry(frame_input, width=35)
        self.entry_tugas.grid(row=0, column=1, padx=5)

        tk.Label(frame_input, text="Prioritas:").grid(row=0, column=2, sticky=tk.W, padx=5)
        self.combo_prioritas = ttk.Combobox(
            frame_input, values=["Rendah", "Sedang", "Tinggi"], width=12, state="readonly"
        )
        self.combo_prioritas.set("Sedang")
        self.combo_prioritas.grid(row=0, column=3, padx=5)

        # [Latihan 5.c] Tombol fitur: tambah, edit, tandai selesai, hapus
        frame_tombol = tk.Frame(root, padx=10, pady=5)
        frame_tombol.pack()

        tk.Button(frame_tombol, text="Tambah", width=12, command=self.tambah_tugas).pack(
            side=tk.LEFT, padx=4
        )
        tk.Button(frame_tombol, text="Edit", width=12, command=self.edit_tugas).pack(
            side=tk.LEFT, padx=4
        )
        tk.Button(
            frame_tombol, text="Tandai Selesai", width=14, command=self.tandai_selesai
        ).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_tombol, text="Hapus", width=12, command=self.hapus_tugas).pack(
            side=tk.LEFT, padx=4
        )

        # [Latihan 5.d] Tampilkan tugas dalam Treeview
        frame_tabel = tk.Frame(root, padx=10, pady=10)
        frame_tabel.pack(fill=tk.BOTH, expand=True)

        self.tree = ttk.Treeview(
            frame_tabel,
            columns=("No", "Tugas", "Prioritas", "Status"),
            show="headings",
        )
        self.tree.heading("No", text="No")
        self.tree.heading("Tugas", text="Judul Tugas")
        self.tree.heading("Prioritas", text="Prioritas")
        self.tree.heading("Status", text="Status")

        self.tree.column("No", width=45, anchor=tk.CENTER)
        self.tree.column("Tugas", width=300)
        self.tree.column("Prioritas", width=100, anchor=tk.CENTER)
        self.tree.column("Status", width=120, anchor=tk.CENTER)

        self.tree.pack(fill=tk.BOTH, expand=True)
        self.tree.bind("<<TreeviewSelect>>", self.isi_form_dari_seleksi)

    def refresh_tabel(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for idx, tugas in enumerate(self.daftar_tugas, start=1):
            self.tree.insert(
                "",
                tk.END,
                iid=str(idx - 1),
                values=(idx, tugas.judul, tugas.prioritas, tugas.status_teks()),
            )

    def isi_form_dari_seleksi(self, event=None):
        selected = self.tree.selection()
        if selected:
            idx = int(selected[0])
            tugas = self.daftar_tugas[idx]
            self.entry_tugas.delete(0, tk.END)
            self.entry_tugas.insert(0, tugas.judul)
            self.combo_prioritas.set(tugas.prioritas)

    # [Latihan 5.c] Fitur tambah tugas
    def tambah_tugas(self):
        judul = self.entry_tugas.get().strip()
        prioritas = self.combo_prioritas.get()
        if not judul:
            messagebox.showwarning("Peringatan", "Judul tugas tidak boleh kosong!")
            return
        self.daftar_tugas.append(Tugas(judul, prioritas))
        self.entry_tugas.delete(0, tk.END)
        self.refresh_tabel()

    # [Latihan 5.c] Fitur edit tugas
    def edit_tugas(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih tugas yang ingin diedit!")
            return
        judul_baru = self.entry_tugas.get().strip()
        if not judul_baru:
            messagebox.showwarning("Peringatan", "Judul tugas tidak boleh kosong!")
            return
        idx = int(selected[0])
        self.daftar_tugas[idx].judul = judul_baru
        self.daftar_tugas[idx].prioritas = self.combo_prioritas.get()
        self.refresh_tabel()
        messagebox.showinfo("Sukses", "Tugas berhasil diperbarui.")

    # [Latihan 5.c] Fitur tandai selesai
    def tandai_selesai(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih tugas yang ingin ditandai selesai!")
            return
        idx = int(selected[0])
        self.daftar_tugas[idx].selesai = True
        self.refresh_tabel()

    # [Latihan 5.c] Fitur hapus tugas
    def hapus_tugas(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Peringatan", "Pilih tugas yang ingin dihapus!")
            return
        idx = int(selected[0])
        del self.daftar_tugas[idx]
        self.refresh_tabel()


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiTodoGUI(root)
    root.mainloop()