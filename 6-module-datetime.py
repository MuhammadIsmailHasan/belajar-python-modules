import datetime
from zoneinfo import ZoneInfo

sekarang = datetime.datetime.now(ZoneInfo("UTC")).astimezone(
    ZoneInfo("Asia/Jakarta")
)
print("Tanggal dan waktu sekarang:", sekarang)

hari_ini = datetime.date.today()
print("Tanggal hari ini:", hari_ini)

waktu_sekarang = datetime.datetime.now().time()
print("Waktu sekarang:", waktu_sekarang)

ulang_tahun = datetime.date(1997, 11, 7)
print("Ulang tahun: ", ulang_tahun)

jadian = datetime.datetime(2023, 11, 7, 20, 5, 0)
print("Jadian: ", jadian)

format_jadian = jadian.strftime("%A, %d %B %Y")
print("Format jadian:", format_jadian)

print("===================")


def hitung_umur() :
    input_tanggal = input("Masukkan tanggal lahir dengan format dd-mm-yyy: ")

    # ubah string ke tanggal
    tanggal_lahir = datetime.datetime.strptime(input_tanggal, "%d-%m-%Y").date()
    sekarang = datetime.datetime.today().date()
    selisih = sekarang - tanggal_lahir
    umur_hari = selisih.days
    umur_tahun = umur_hari // 365

    print("anda lahir di: ", tanggal_lahir.strftime("%A, %d %B %Y"))
    print(f"umur anda secara hari : {umur_hari}")
    print("umur anda secara tahuh: ", umur_tahun)


hitung_umur()