import random

def tebak() :
    angka_rahasia = random.randint(1, 20)
    tebakan_sekarang = 0
    tebakan_maksimal = 3

    while tebakan_sekarang < tebakan_maksimal:
        tebakan_user = int(input("masukan tebakan anda: "))

        if tebakan_user == angka_rahasia:
            print(f"selamat tebakan angka {tebakan_user} anda benar!")
            break
        elif tebakan_user < angka_rahasia:
            print(f"tebakan anda {tebakan_user} terlalu kecil")
            tebakan_sekarang += 1
            print(f"sisa kesempatan: {tebakan_maksimal - tebakan_sekarang}")
        else:
            print(f"tebakan anda {tebakan_user} terlalu besar")
            tebakan_sekarang += 1
            print(f"sisa kesempatan: {tebakan_maksimal - tebakan_sekarang}")

    else:
        print(f"maaf tebakan anda sudah maksimal, angka sebenarnya adalah {angka_rahasia}")