import modules.matematika as math
"""
    gunakan alias untuk mempersingkat modul
"""

def tambah(a, b) :
    # jika menggunakan import biasa
    # akan aman jika punya fungsi yg sama dengan modul, 
    # karena fungsi/variabel modul agak manggil dengan alias dahulu
    print("Ini adalah fungsi tambah di file utama")
    return a + b

if __name__ == "__main__" :
    print("Ini adalah file utama, bisa menjalankan kode disini")
    hasil_tambah = math.tambah(5, 3)
    hasil_kurang = math.kurang(5, 3)
    hasil_kali = math.kali(5, 3)
    hasil_bagi = math.bagi(5, 3)

    hasil_tambah = tambah(10, 5)
    print(f"Hasil tambah dengan fungsi lokal: {hasil_tambah}")

    print(f"Hasil tambah: {hasil_tambah}")
    print(f"Hasil kurang: {hasil_kurang}")
    print(f"Hasil kali: {hasil_kali}")
    print(f"Hasil bagi: {hasil_bagi}")

    print(f"Nilai PI: {math.PI}")
    print(f"Nama pembuat: {math.NAMA_PEMBUAT}")