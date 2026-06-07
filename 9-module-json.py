import json
import os

def simpan_json() :
    name_input = input("Masukkan nama: ")
    umur_input = input("Masukkan umur: ")

    data = {
        "name" : name_input,
        "umur" : umur_input
    }

    data_dump = json.dumps(data)

    with open("siswa.json", "w") as file :
        file.write(data_dump)
    
    
    with open("siswa.json", "r") as file :
        baca_lagi = file.read()
        print(baca_lagi)

        siswa = json.loads(baca_lagi)
        print("nama: ", siswa.get("name"))
        print("umur: ", siswa.get("umur"))


def open_json() :
    file = open("contoh.json", "r") 
    text = file.read()
    file.close()

    print(text)
    murid = json.loads(text)
    print("type: ", type(murid))
    print("nama: ", murid.get("nama"))
    print("umur: ", murid.get("umur"))
    print("umur: ", murid.get("nilai"))

def set_json() :
    sekolah = {
        "kampus" : "Unisma",
        "alamat" : "jakarta",
        "jurusan" : [
            "teknik informatika",
            "sistem informasi"
        ]
    }

    text_json = json.dumps(sekolah)
    print(text_json)

    file = open("sekolah.json", "w")
    file.write(text_json)
    file.close()

# latihan program

def tambah_data() :
    siswas = []
    data = {
        "name": input("Masukkan nama: "),
        "umur": input("Masukkan umur: ")
    }

    if os.path.isfile("siswa.json") :
        with open("siswa.json", "r") as file :
            try :
                siswas = json.load(file)
            except json.decoder.JSONDecodeError :
                siswas = []

        siswas.append(data)

        with open("siswa.json", "w") as file :
            json.dump(siswas, file)

        print(f"berhasil tambah data {data['name']} dengan {data['umur']}")

def lihat_data() :
    with open("siswa.json", "r") as file :
        siswas = json.load(file)

        number = 1
        for i in siswas :
            print(f"{number}. nama: {i['name']}, umurnya: {i['umur']}")
            number += 1

def main() :
    print("silahkan pilih operasi")
    print("1. tambah siswa")
    print("2. lihat siswa")
    print("3. keluar")

    input_user = input("Masukan pilihan: ")
    if (input_user == "1") :
        tambah_data()
    elif (input_user == "2") :
        lihat_data()
    else :
        print("Program selesai")

main()
# open_json()
# set_json()
# simpan_json()