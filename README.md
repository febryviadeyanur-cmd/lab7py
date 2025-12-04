**Nama : Febryvia Deya Nur Havidtar Murti Aqsa**

**NIM : 312510194**

**Kelas : TI.25.A.2**

**Mata Kuliah : Pengantar Pemrograman**

##PRAKTIKUM 7

# Program Daftar Nilai Mahasiswa

Program sederhana ini dibuat menggunakan bahasa Python untuk mengelola daftar nilai mahasiswa. Program ini mengaplikasikan konsep Object-Oriented Programming (OOP) dengan menggunakan class `DaftarNilaiMahasiswa`

## Fitur

- **Tambah Data**: Menambah data mahasiswa (nama dan nilai)

- **Tampilkan Data**: Menampilkan semua data mahasiswa yang tersimpan

- **Hapus Data**: Menghapus data mahasiswa berdasarkan nama

- **Ubah Data**: Mengubah nilai mahasiswa berdasarkan nama

## Struktur Program

Program terdiri dari:

- Class `DaftarNilaiMahasiswa` dengan atribut `data_mahasiswa` (dictionary) dan method sesuai ketentuan
- 
- Fungsi `main()` untuk menjalankan menu interaktif

## Diagram Class

#Struktur Class

Class: NilaiMahasiswa

Atribut: data_mahasiswa: Sebuah list yang menyimpan data setiap mahasiswa.

Format Data Mahasiswa: Setiap elemen dalam list adalah sebuah dictionary dengan kunci:

'nama' (string)

'nilai' (float/int)

#Fungsionalitas (Metode)

A. tambah(nama, nilai)
Metode ini digunakan untuk menambahkan data mahasiswa baru ke dalam data_mahasiswa

B. tampilkan()
Metode ini digunakan untuk menampilkan semua data mahasiswa yang tersimpan. Data akan dicetak dalam format yang terstruktur

C. hapus(nama)
Metode ini digunakan untuk menghapus data mahasiswa dari data_mahasiswa berdasarkan nama. Pencarian dilakukan berdasarkan kecocokan nama

D. ubah(nama, nilai_baru)
Metode ini digunakan untuk mengubah nilai seorang mahasiswa. Pencarian dilakukan berdasarkan nama, dan jika ditemukan, nilai lama akan diganti dengan nilai_baru

##Class

• Membuat Instance class
 
 class Person(): # definisi class
 
 def __init__(self, nama):
 
 self.nama= nama
 
 self.alamat = ""

 ari = Person('Ari')

 dina = Person('Dina')

• Mengakses Atribut
 
 def hitung(a, b):  # definisifungsi
 
 return a + b
 
• Menambahkan Method atau Fungsi
 
 class Person():
 
 def __init__(self, nama):
 
 self.nama= nama
 
 self.alamat = ""
 
 def cetak(self):
 
 print("\nNama: {}\nAlamat: {}"\
 
 .format(self.nama, self.alamat))

# ALGORITMA PROGRAM DAFTAR NILAI MAHASISWA

1. Mulai

2. Bentuk struktur data:

      data_mahasiswa ← dictionary kosong

3. Ulangi selama program belum dihentikan:
      
      1) Tampilkan menu:

         1. Tambah data mahasiswa
   
            2. Tampilkan data mahasiswa

            3. Hapus data mahasiswa

            4. Ubah data mahasiswa

            5. Keluar

      2) Input pilihan dari pengguna

      3) Jika pilihan = 1:

              - Input nama mahasiswa

              - Input nilai mahasiswa

              - Simpan data ke dalam dictionary:

                    data_mahasiswa[nama] ← nilai

              - Tampilkan pesan bahwa data berhasil ditambahkan

              - Kembali ke menu

      4) Jika pilihan = 2:

              - Jika dictionary kosong:

                    tampilkan "Tidak ada data mahasiswa"

                Jika tidak kosong:

                    tampilkan seluruh pasangan nama–nilai

              - Kembali ke menu

      5) Jika pilihan = 3:

              - Input nama yang ingin dihapus

              - Jika nama ada dalam dictionary:

                    hapus data tersebut

           tampilkan "Data berhasil dihapus"

                Jika nama tidak ditemukan:

               tampilkan pesan "Nama tidak ditemukan"

              - Kembali ke menu

      7) Jika pilihan = 4:

              - Input nama yang ingin diubah nilainya

           - Jika nama ada dalam dictionary:

                    input nilai baru

              perbarui nilai

                    tampilkan "Nilai berhasil diubah"

         Jika tidak ditemukan:

                tampilkan "Nama tidak ditemukan"

              - Kembali ke menu

      9) Jika pilihan = 5:

           - Tampilkan "Program selesai"

           - Keluar dari perulangan

      10) Jika pilihan selain 1–5:
   
              - Tampilkan "Pilihan tidak valid"
   
              - Kembali ke menu

5. Selesai

# Flowchart

`````
                  ┌───────────────────────────┐
                  │        MULAI PROGRAM      │
                  └───────────────┬───────────┘
                                  │
                                  ▼
                      ┌────────────────────┐
                      │ Inisialisasi class │
                      │ data_mahasiswa = {}│
                      └───────────┬────────┘
                                  │
                                  ▼
                         ┌────────────────┐
                         │ Tampilkan Menu │
                         └───────┬────────┘
                                 │
                                 ▼
                      ┌───────────────────────┐
                      │ Input pilihan (1–5)   │
                      └──────────┬────────────┘
                                 │
         ┌───────────────────────┼────────────────────────┐
         │                       │                        │
         ▼                       ▼                        ▼
 ┌──────────────┐       ┌─────────────────┐      ┌─────────────────┐
 │ Pilihan = 1  │       │ Pilihan = 2     │      │ Pilihan = 3     │
 │ Tambah Data  │       │ Tampilkan Data  │      │ Hapus Data      │
 └──────┬───────┘       └───────┬────────┘      └───────┬────────┘
        │                       │                       │
        ▼                       ▼                       ▼
 ┌───────────────┐    ┌────────────────────┐   ┌──────────────────────┐
 │ Input nama     │    │ Apakah data kosong?│   │ Input nama yang mau  │
 │ Input nilai    │    └──────────┬────────┘   │ dihapus              │
 │ Simpan ke dict │               │            └──────────┬───────────┘
 └───────┬────────┘               │                       │
         │                        │                       ▼
         ▼                        ▼               ┌────────────────────┐
 ┌────────────────────┐   ┌────────────────────┐ │ Apakah nama ada?   │
 │ Data berhasil       │   │ Jika kosong:        │ └────────┬──────────┘
 │ ditambahkan         │   │ tampilkan "Tidak ada│          │
 └──────────┬─────────┘   │ data"                │          │
            │              │ Jika ada: tampilkan │          │
            └─────────────► seluruh data         │          ▼
                           └─────────┬──────────┘   ┌─────────────────┐
                                     │              │ Hapus data       │
                                     │              └────────┬────────┘
                                     │                       │
                                     │                       ▼
                                     │              ┌────────────────────┐
                                     │              │ Data dihapus        │
                                     │              └─────────┬──────────┘
                                     │                        │
         ┌───────────────────────────┼─────────────────────────┘
         │                           │
         ▼                           ▼
 ┌─────────────────┐        ┌─────────────────┐
 │ Pilihan = 4     │        │ Pilihan = 5     │
 │ Ubah Data       │        │ Keluar Program  │
 └───────┬─────────┘        └──────────┬──────┘
         │                               │
         ▼                               ▼
 ┌────────────────────┐         ┌────────────────────────┐
 │ Input nama         │         │ Tampilkan "Program      │
 │ Cek apakah ada?    │         │ selesai"                │
 └──────────┬─────────┘         └──────────┬─────────────┘
            │                               │
            ▼                               ▼
 ┌────────────────────┐             ┌──────────────────────┐
 │ Jika ada: input     │            │         SELESAI       │
 │ nilai baru, update  │            └──────────────────────┘
 │ data                │
 └──────────┬──────────┘
            │
            ▼
     ┌──────────────┐
     │ Data diubah   │
     └───────┬───────┘
             │
             ▼
      ┌─────────────┐
      │ Kembali ke   │
      │     Menu     │
      └─────────────┘
  `````

# Hasil :

<img width="1604" height="850" alt="Hasil py(1)" src="https://github.com/user-attachments/assets/ef345e18-23b9-4d04-a8a6-bde35ce9aedf" />

<img width="1679" height="842" alt="Hasil py(2)" src="https://github.com/user-attachments/assets/240d7249-a9bd-4389-99f0-98c328914c4b" />

<img width="1639" height="850" alt="Hasil py(3)" src="https://github.com/user-attachments/assets/23087d3c-0fb4-495b-8937-d61682d50f3f" />

<img width="1606" height="851" alt="Hasil py(4)" src="https://github.com/user-attachments/assets/f04e5ba0-371d-46fc-a9b0-456584eac8bb" />

<img width="1525" height="836" alt="Hasil py(5)" src="https://github.com/user-attachments/assets/e06f7acc-db30-4842-9c7b-15de93138707" />


# Commit dan push :

<img width="1812" height="1007" alt="Screenshot 2025-12-04 191520" src="https://github.com/user-attachments/assets/3ebfdaa3-3bbd-4cb5-be6e-4428a98c0cf7" />

