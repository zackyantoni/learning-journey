def nilai_ujian(jumlah_benar):
    nilai = (jumlah_benar/30)*100
    return nilai


def cek(nama, jumlah_benar):
    hasil = nilai_ujian(jumlah_benar)
    if hasil >= 70:
        print("LULUS")
    else:
        print("TIDAK LULUS")
    print("nama", nama)
    print("dengan nilai", jumlah_benar)


nama = input("Masukkan Nama: ")
jumlah_benar = int(input("Jumlah Benar: "))


cek(nama, jumlah_benar)
