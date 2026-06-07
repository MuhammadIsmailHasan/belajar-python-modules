import os

def penjelajah_folder() :
    lokasi = os.getcwd()
    print("folder saat ini: ", lokasi)

    isi_folder = os.listdir()

    jumlah_file = 0
    jumlah_folder = 0

    print("isi folder")
    for index, item in enumerate(isi_folder, start=1) :
        print(f"{index}. {item}")

        if os.path.isfile(item) :
            jumlah_file += 1
        elif os.path.isdir(item) :
            jumlah_folder += 1

    print(f"\nJumlah file: {jumlah_file}")
    print(f"Jumlah folder: {jumlah_folder}")

def is_file_exists() :
    print("File ada: ", os.path.exists("2-struktur-code.py"))
    print("Direktori ada: ", os.path.exists("modules"))

    print("File tidak ada: ", os.path.exists("tes.py"))
    print("Direktori tidak ada: ", os.path.exists("20-modules"))

def info_file() :
    if os.path.exists("1-matematika-panggil.py") :
        print("adalah file: ", os.path.isfile("1-matematika-panggil.py"))
        print("adalah directory: ", os.path.isdir("1-matematika-panggil.py"))
        print("ukuran file: ", os.path.getsize("1-matematika-panggil.py"), "bytes")

def path_operation() :
    file_path = os.getcwd()
    print("direktori: ", os.path.dirname(file_path))
    print("nama file: ", os.path.basename(file_path))
    print("nama dule tanpa ekstensi: ", os.path.splitext(file_path)[0])
    print("ekstensi: ", os.path.splitext(file_path)[1])


penjelajah_folder()
is_file_exists()
info_file()
path_operation()