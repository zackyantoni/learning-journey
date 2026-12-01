# struktur data
# program catat nilai
data_siswa = {}


def nilai_siswa(daftar, nama, nilai):

    if nama in daftar:
        daftar[nama].append(nilai)

    else:
        daftar[nama] = [nilai]


def rata_rata(daftar, nama):
    jumlah_nilai = daftar[nama]
    return sum(jumlah_nilai) / len(jumlah_nilai)


nama_nilai_tertinggi = ""
nilai_tertinggi = 0


while True:

    nama = input("Nama Siswa :")
    nilai = int(input("Nilai siswa :"))

    nilai_siswa(data_siswa, nama, nilai)

    lagi = input("Apakah masih lanjut ? (y/n)")
    if lagi == "n":
        break

# muter lewat tiap nama (key)
for siswa in data_siswa:
    # kirim dictionary + nama ke fungsi
    print(f"{siswa}: {rata_rata(data_siswa, siswa)}")


for n in data_siswa:
    if data_siswa[n] > nilai_tertinggi:
        rata = nilai_tertinggi = rata_rata[n]

print(nama_nilai_tertinggi, nilai_tertinggi)


for n in data_siswa:
    rata = rata_rata(data_siswa, n)
    if rata > nilai_tertinggi:
        nama_nilai_tertinggi = n
        nilai_tertinggi = rata

print("Tertinggi:", nama_nilai_tertinggi, nilai_tertinggi)
