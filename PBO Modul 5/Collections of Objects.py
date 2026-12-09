# [Latihan 1.a] Buat class Buku dengan atribut: judul, penulis, tahun
class Buku:
    def __init__(self, judul, penulis, tahun):
        self.judul = judul
        self.penulis = penulis
        self.tahun = tahun

    def info(self):
        return f"{self.judul} - {self.penulis} ({self.tahun})"


# [Latihan 1.c] Implementasikan fungsi untuk mencari buku berdasarkan penulis
def cari_buku_berdasarkan_penulis(daftar_buku, nama_penulis):
    return [
        buku for buku in daftar_buku
        if nama_penulis.lower() in buku.penulis.lower()
    ]


if __name__ == "__main__":
    # [Latihan 1.b] Buat list yang berisi 5 objek buku
    koleksi_buku = [
        Buku("Laskar Pelangi", "Andrea Hirata", 2005),
        Buku("Bumi", "Tere Liye", 2014),
        Buku("Negeri 5 Menara", "Ahmad Fuadi", 2009),
        Buku("Hujan", "Tere Liye", 2016),
        Buku("Cantik Itu Luka", "Eka Kurniawan", 2002),
    ]

    print("=== Semua Koleksi Buku ===")
    for b in koleksi_buku:
        print("-", b.info())

    # [Latihan 1.c & 1.d] Cari buku berdasarkan penulis dan tampilkan hasilnya
    target_penulis = "Tere Liye"
    hasil_cari = cari_buku_berdasarkan_penulis(koleksi_buku, target_penulis)

    print(f"\n=== Hasil Pencarian Penulis: '{target_penulis}' ===")
    if hasil_cari:
        for buku in hasil_cari:
            print("-", buku.info())
    else:
        print("Buku tidak ditemukan.")