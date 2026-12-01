def hitung_ongkir(kode, berat):

    if kode == "R":
        if berat <= 5:
            tarif = 10000
        elif berat <= 15:
            tarif = 8500
        else:
            tarif = 7000

    elif kode == "E":
        if berat <= 5:
            tarif = 18000
        elif berat <= 15:
            tarif = 15000
        else:
            tarif = 12500

    elif kode == "K":
        if berat <= 5:
            tarif = 7000
        elif berat <= 15:
            tarif = 5500
        else:
            tarif = 4000
    total = berat*tarif

    return total


def tampil_resi(kode, berat, total):
    tarif = total // berat
    tarif_rapi = f"{tarif:,}".replace(",", ".")
    total_rapi = f"{tarif:,}".replace(",", ".")
    print("-----RESI PENGIRIMAN-----")
    print("Kode Layanan: ", kode)
    print("Berat Paket: ", berat)
    print("Tarif per Kg: Rp.", tarif_rapi)
    print("Total Pembayaran: Rp.", total_rapi)


print("-----Selamat Datang di Menu Tarif Pengiriman Ekspedisi-----")

lanjut = "y"
while lanjut != "n":
    kode = str(input("Masukkan Kode: ")).upper()
    while kode != "R" and kode != "E" and kode != "K":
        print("Kode salah, Masukkan kode R, E atau K")
        kode = str(input("Masukkan Kode: ")).upper()

    berat = int(input("Masukkan Berat (kg): "))
    while berat <= 0:
        print("Berat tidak boleh kurang dari 0")
        berat = int(input("Masukkan Berat (kg): "))
    total = hitung_ongkir(kode, berat)
    tampil_resi(kode, berat, total)

    lanjut = input("Apakah anda ingin lanjut? (y/n): ")
