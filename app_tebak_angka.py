from tebak_angka import app

if __name__ == "__main__" :
    print("-- game tebak angka --")
    print("pilih menu: ")
    print("1. tebak angka")
    print("2. keluar")
    pilihan = int(input("masukan pilihan anda: "))

    if pilihan == 1 :
        app.tebak()
    elif pilihan == 2 :
        print("terima kasih sudah bermain")
    else :
        print("pilihan tidak valid, silahkan coba lagi")