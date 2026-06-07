from ujian_sekolah import app

if __name__ == "__main__" :
    soal_ujian = app.acak_soal(5, "soal.txt")

    nilai = 0
    urutan_jawaban = ["a", "b", "c", "d"]

    for i in range(len(soal_ujian)):
        print(f"({i + 1}). {soal_ujian[i]['soal']}")

        for j in range(len(soal_ujian[i]['jawaban'])):
            print(f"{urutan_jawaban[j]}. {soal_ujian[i]['jawaban'][j]}")

        jawaban_user = input("masukan jawaban anda (a/b/c/d) : ")
        if jawaban_user in urutan_jawaban:
            index_jawaban_user = urutan_jawaban.index(jawaban_user)

            if (soal_ujian[i]['jawaban_benar'] == soal_ujian[i]['jawaban'][index_jawaban_user]):
                nilai += 10
        else:
            print("pilihan tidak valid")
    print(f"Nilai akhir: {nilai}")