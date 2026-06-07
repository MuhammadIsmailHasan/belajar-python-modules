import math

x1 = 2
y1 = 3
x2 = 8
y2 = 11

# z1 = 1.2
# sqrt = math.sqrt(x1) # akar pangkat
# print(sqrt) 
# print(math.pow(x1, 2)) # pangkat | atau bisa juga x1**2
# print(math.floor(sqrt)) # pembulatan ke atas, meskipun dibawah .4
# print(math.ceil(sqrt)) # pembulatan ke bawah, meskipun diatas .4
# print(math.floor(z1))
# print(math.ceil(z1))

def hitung_jarak_dua_titik() :
    x1 = float(input("Masukkan x1: "))
    x2 = float(input("Masukkan x2: "))
    y1 = float(input("Masukkan y1: "))
    y2 = float(input("Masukkan y2: "))

    dx = math.pow(x2 - x1, 2)
    dy = math.pow(y2 - y1, 2)
    jarak_dua_titik = math.sqrt(dx + dy)

    print("-- pilihlah pembulatan--")
    print("1. untuk keatas")
    print("2. untuk kebawah")
    print("3. tanpa pembulatan")
    input_pembulatan = int(input("Masukan pilihan disini: "))

    if input_pembulatan == 1 :
        result = math.ceil(jarak_dua_titik)
    elif input_pembulatan == 2 :
        result = math.floor(jarak_dua_titik)
    elif input_pembulatan == 2 :
        result = jarak_dua_titik
    else :
        result = round(jarak_dua_titik)

    return result

print(hitung_jarak_dua_titik())

