def konversi(umur):
    hasil = umur * 366
    return hasil


def sapa(nama, umur):
    print(f"Hallo {nama}, anda berumur {hasil} hari")


nama = str(input("nama: "))
umur = int(input("umur: "))

hasil = (konversi(umur))

(sapa(nama, umur))
