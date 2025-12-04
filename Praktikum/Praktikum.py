class DaftarNilaiMahasiswa:
    def __init__(self):
        self.data_mahasiswa = {}

    def tambah(self):
        nama = input("Masukkan nama mahasiswa: ")
        nilai = float(input("Masukkan nilai mahasiswa: "))
        self.data_mahasiswa[nama] = nilai
        print(f"Data mahasiswa {nama} dengan nilai {nilai} telah ditambahkan.")

    def tampilkan(self):
        if not self.data_mahasiswa:
            print("Tidak ada data mahasiswa.")
        else:
            print("Daftar Nilai Mahasiswa:")
            for nama, nilai in self.data_mahasiswa.items():
                print(f"Nama: {nama}, Nilai: {nilai}")

    def hapus(self, nama):
        if nama in self.data_mahasiswa:
            del self.data_mahasiswa[nama]
            print(f"Data mahasiswa {nama} telah dihapus.")
        else:
            print(f"Mahasiswa dengan nama {nama} tidak ditemukan.")

    def ubah(self, nama):
        if nama in self.data_mahasiswa:
            nilai_baru = float(input(f"Masukkan nilai baru untuk {nama}: "))
            self.data_mahasiswa[nama] = nilai_baru
            print(f"Nilai mahasiswa {nama} telah diubah menjadi {nilai_baru}.")
        else:
            print(f"Mahasiswa dengan nama {nama} tidak ditemukan.")


# Program utama dengan menu
def main():
    daftar = DaftarNilaiMahasiswa()
    while True:
        print("\nMenu:")
        print("1. Tambah data mahasiswa")
        print("2. Tampilkan data mahasiswa")
        print("3. Hapus data mahasiswa")
        print("4. Ubah data mahasiswa")
        print("5. Keluar")
        pilihan = input("Pilih menu (1-5): ")

        if pilihan == '1':
            daftar.tambah()
        elif pilihan == '2':
            daftar.tampilkan()
        elif pilihan == '3':
            nama = input("Masukkan nama mahasiswa yang ingin dihapus: ")
            daftar.hapus(nama)
        elif pilihan == '4':
            nama = input("Masukkan nama mahasiswa yang ingin diubah: ")
            daftar.ubah(nama)
        elif pilihan == '5':
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid. Coba lagi.")


if __name__ == "__main__":
    main()
