import tkinter as tk
from tkinter import messagebox


class AplikasiSapaGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Latihan GUI Dasar")
        self.root.geometry("340x220")

        # [Latihan 3.a] Komponen 1: Label
        self.label = tk.Label(root, text="Masukkan Nama Anda:", font=("Arial", 12))
        self.label.pack(pady=(15, 5))

        # [Latihan 3.a] Komponen 2: Entry
        self.entry = tk.Entry(root, width=30, font=("Arial", 11))
        self.entry.pack(pady=5)

        # [Latihan 3.a & 3.b] Komponen 3: Button untuk menampilkan isi Entry di messagebox
        self.btn_tampil = tk.Button(
            root,
            text="Tampilkan Pesan",
            command=self.tampilkan_isi_entry,
        )
        self.btn_tampil.pack(pady=5)

        # [Latihan 3.c] Button untuk menghapus isi Entry
        self.btn_hapus = tk.Button(
            root,
            text="Hapus Isi Entry",
            command=self.hapus_isi_entry,
        )
        self.btn_hapus.pack(pady=5)

    # [Latihan 3.b] Fungsi menampilkan isi Entry di messagebox ketika button diklik
    def tampilkan_isi_entry(self):
        teks = self.entry.get().strip()
        if teks:
            messagebox.showinfo("Informasi", f"Halo, {teks}!")
        else:
            messagebox.showwarning("Peringatan", "Isi Entry masih kosong!")

    # [Latihan 3.c] Fungsi menghapus isi Entry
    def hapus_isi_entry(self):
        self.entry.delete(0, tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiSapaGUI(root)
    root.mainloop()