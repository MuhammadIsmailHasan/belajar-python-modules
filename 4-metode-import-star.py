from modules.matematika import *

"""
    harus hati hati jika menggunakan bintang
    karena bisa saja ada fungsi yang sama dengan fungsi di lokal
    karena cara manggilnya dengan metode from adalah langsung tanpa alias
"""

if __name__ == "__main__" :
    print("Ini adalah file utama, bisa menjalankan kode disini")
    hasil_tambah = tambah(5, 3)
    hasil_kurang = kurang(5, 3)

    print(f"Hasil tambah: {hasil_tambah}")
    print(f"Hasil kurang: {hasil_kurang}")

    print(f"Nama pembuat: {NAMA_PEMBUAT}")