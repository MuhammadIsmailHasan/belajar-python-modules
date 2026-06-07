def ambil_soal(lokasi_file) :
    data_soal_list = []
    with open(lokasi_file, "r") as file :
        for i in file :
            data_soal_list.append(i)
    return data_soal_list

def acak_soal(jumlah, lokasi_file) :
    ambil = ambil_soal(lokasi_file)
    import random

    random.shuffle(ambil)

    soal_ujian = []
    for i in range(jumlah) :
        soal_jawaban = ambil[i].split("|")

        jawaban_list = soal_jawaban[1].strip().split(",")
        jawaban_benar = jawaban_list[0]
        random.shuffle(jawaban_list)

        soal_ujian.append({
            "soal" : soal_jawaban[0],
            "jawaban" : jawaban_list,
            "jawaban_benar" : jawaban_benar
        })

    return soal_ujian