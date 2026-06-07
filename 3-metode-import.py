from modules.matematika import tambah, kurang, NAMA_PEMBUAT

"""
    bisa memanggil fungsi atau variable tanpa harus memanggil nama modulnya, karena sudah diimport langsung.
"""

def tambah(a, b) :
    print("Ini adalah fungsi tambah di file utama")
    return a + b

if __name__ == "__main__" :
    print("Ini adalah file utama, bisa menjalankan kode disini")
    hasil_tambah = tambah(5, 3)
    hasil_kurang = kurang(5, 3)

    print(f"Hasil tambah: {hasil_tambah}")
    print(f"Hasil kurang: {hasil_kurang}")

    print(f"Nama pembuat: {NAMA_PEMBUAT}")