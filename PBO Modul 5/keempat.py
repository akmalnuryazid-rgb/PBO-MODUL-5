import tkinter as tk
from tkinter import messagebox


# [Latihan 4.b] Gunakan class untuk mengorganisir komponen GUI
class KonversiSuhuApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Konversi Suhu (Celsius ke Fahrenheit)")
        self.root.geometry("360x230")

        # [Latihan 4.a] Komponen GUI konversi Celsius ke Fahrenheit
        self.lbl_judul = tk.Label(
            root, text="Konversi Celsius ke Fahrenheit", font=("Arial", 13, "bold")
        )
        self.lbl_judul.pack(pady=(12, 8))

        self.lbl_input = tk.Label(root, text="Suhu (°C):", font=("Arial", 11))
        self.lbl_input.pack()

        self.entry_celsius = tk.Entry(root, width=22, font=("Arial", 12), justify="center")
        self.entry_celsius.pack(pady=5)

        self.btn_konversi = tk.Button(
            root,
            text="Konversi ke °F",
            font=("Arial", 10, "bold"),
            command=self.konversi_suhu,
        )
        self.btn_konversi.pack(pady=8)

        self.lbl_hasil = tk.Label(
            root, text="Hasil: - °F", font=("Arial", 12, "bold"), fg="blue"
        )
        self.lbl_hasil.pack(pady=5)

    # [Latihan 4.a & 4.c] Hitung konversi & tambahkan validasi input
    def konversi_suhu(self):
        raw_input = self.entry_celsius.get().strip()

        # [Latihan 4.c] Validasi input kosong
        if not raw_input:
            messagebox.showwarning("Validasi Input", "Silakan masukkan nilai suhu Celsius!")
            return

        # [Latihan 4.c] Validasi format angka (mendukung koma/titik & angka negatif)
        try:
            celsius = float(raw_input.replace(",", "."))
        except ValueError:
            messagebox.showerror("Error Input", "Input harus berupa angka yang valid!")
            return

        # [Latihan 4.a] Rumus Celsius ke Fahrenheit: (C * 9/5) + 32
        fahrenheit = (celsius * 9 / 5) + 32
        self.lbl_hasil.config(text=f"Hasil: {fahrenheit:.2f} °F")


if __name__ == "__main__":
    root = tk.Tk()
    app = KonversiSuhuApp(root)
    root.mainloop()