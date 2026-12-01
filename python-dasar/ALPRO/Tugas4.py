def hitung_biaya(kode, pakai):

    if kode == "F":
        if pakai <= 100:
            tarif = 12000
        elif pakai <= 150:
            tarif = 10000
        else:
            tarif = 7000
    if kode == "R":
        if pakai <= 100:
            tarif = 15000
        elif pakai <= 150:
            tarif = 12000
        else:
            tarif = 8000
    if kode == "N":
        if pakai <= 100:
            tarif = 35000
        elif pakai <= 150:
            tarif = 25000
        else:
            tarif = 20000
    total = pakai * tarif
    return total


def tampilkan_hasil(kode, pakai, total):
    if pakai >= 0:
        tarif = total // pakai
    else:
        tarif = 0
    print("Rincian Biaya Retribusi")
    print("Kode Pelangan", kode)
    print("Pemakaian Air", pakai)
    print("tarif Per m3: Rp", tarif)
    print("Total Biaya: Rp", total)


lanjut = "y"
while lanjut != "n":
    kode = input("Masukkan Kode Pelanggan (F/R/N): ").upper()
    while kode != "F" and kode != "R" and kode != "N":
        print("Kode salah, masukkan kode pelangagn F, R atau N.")
        kode = input("Masukkan Kode Pelanggan (F/R/N): ").upper()

    pakai = int(input("Masukkan jumlah pemakaian air (m3): "))

    total = hitung_biaya(kode, pakai)
    tampilkan_hasil(kode, pakai, total)

    lanjut = input("Hitung Pelangan Lagi? (y/n): ").lower()
