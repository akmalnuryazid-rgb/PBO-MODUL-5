# [Latihan 2.a] Buat class Pelanggan dengan atribut: id_pelanggan, nama, email
class Pelanggan:
    def __init__(self, id_pelanggan, nama, email):
        self.id_pelanggan = id_pelanggan
        self.nama = nama
        self.email = email

    def info(self):
        return f"[{self.id_pelanggan}] {self.nama} <{self.email}>"


# [Latihan 2.c] Fungsi menambah pelanggan ke dictionary (key: id_pelanggan)
def tambah_pelanggan(data_pelanggan, pelanggan):
    data_pelanggan[pelanggan.id_pelanggan] = pelanggan


# [Latihan 2.c] Fungsi menghapus pelanggan berdasarkan id
def hapus_pelanggan(data_pelanggan, id_pelanggan):
    if id_pelanggan in data_pelanggan:
        del data_pelanggan[id_pelanggan]
        return True
    return False


# [Latihan 2.c] Fungsi mencari pelanggan berdasarkan id
def cari_pelanggan(data_pelanggan, id_pelanggan):
    return data_pelanggan.get(id_pelanggan)


# [Latihan 2.d] Fungsi menampilkan seluruh daftar pelanggan
def tampilkan_semua_pelanggan(data_pelanggan, judul="=== Daftar Pelanggan ==="):
    print(judul)
    if not data_pelanggan:
        print("Belum ada data pelanggan.")
        return
    for id_p, p in data_pelanggan.items():
        print(f"Key '{id_p}' -> {p.info()}")


if __name__ == "__main__":
    # [Latihan 2.b] Buat dictionary yang menyimpan objek pelanggan dengan id sebagai key
    pelanggan_db = {}

    # [Latihan 2.c] Tambah pelanggan
    tambah_pelanggan(pelanggan_db, Pelanggan("PLG01", "Rina Putri", "rina@example.com"))
    tambah_pelanggan(pelanggan_db, Pelanggan("PLG02", "Dimas Aji", "dimas@example.com"))
    tambah_pelanggan(pelanggan_db, Pelanggan("PLG03", "Salsa Nabila", "salsa@example.com"))

    # [Latihan 2.d] Tampilkan seluruh daftar pelanggan
    tampilkan_semua_pelanggan(pelanggan_db)

    # [Latihan 2.c] Cari pelanggan
    ditemukan = cari_pelanggan(pelanggan_db, "PLG02")
    print("\n=== Cari Pelanggan ID 'PLG02' ===")
    print(ditemukan.info() if ditemukan else "Tidak ditemukan")

    # [Latihan 2.c] Hapus pelanggan
    hapus_pelanggan(pelanggan_db, "PLG01")
    print("\n=== Setelah Menghapus 'PLG01' ===")
    tampilkan_semua_pelanggan(pelanggan_db, "=== Daftar Pelanggan Terbaru ===")