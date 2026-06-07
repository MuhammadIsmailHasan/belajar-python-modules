from kalkulator.operasi import tambah, kurang, kali, bagi

if __name__ == "__main__" :
    while True:
        print("Halo, pilih operasi yang di inginkan: ")
        print("1. Tambah")
        print("2. Kurang")
        print("3. Kali")
        print("4. Bagi")
        print("5. Keluar")

        pilihan_user = int(input("masukan pilihan anda:"))
        if pilihan_user == 5:
            print("terima kasih sudah menggunakan kalkulator ini")
            break
        else:
            angka_a = int(input("masukan angka pertama: "))
            angka_b = int(input("masukan angka kedua: "))

            if pilihan_user == 1:
                print(f"hasil penjumlahan: {tambah(angka_a, angka_b)}")
            elif pilihan_user == 2:
                print(f"hasil pengurangan: {kurang(angka_a, angka_b)}")
            elif pilihan_user == 3:
                print(f"hasil perkalian: {kali(angka_a, angka_b)}")
            elif pilihan_user == 4:
                print(f"hasil pembagian: {bagi(angka_a, angka_b)}")
        break

    print("program selesai")