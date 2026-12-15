def hitung_biaya(kode, jam):
    if kode == "r":
        if jam <= 2:
            tarif = 5000
        elif jam <= 3 or jam <= 4:
            tarif = 4000
        elif jam >= 5:
            tarif = 3000
    if kode == "v":
        if jam <= 2:
            tarif = 8000
        elif jam <= 3 or jam <= 4:
            tarif = 7000
        elif jam >= 5:
            tarif = 6000
    if kode == "p":
        if jam <= 2:
            tarif = 25000
        elif jam <= 3 or jam <= 4:
            tarif = 12000
        elif jam >= 5:
            tarif = 10000

    total_bayar = jam * tarif
    return total_bayar


def tampilkan_struk(kode, jam, total_bayar):
    tarif = total_bayar / jam

    print(f"\nKode: {kode}")
    print(f"Lama Sewa: {jam} jam")
    print(f"Tarif per Jam: {tarif}")
    print(f"Total Bayar: {total_bayar}\n")


jumlah_pelanggan = 0
total_pendapatan = 0

lanjut = "y"
while lanjut != "n":
    kode = str(input("Masukkan Kode Pelanggan: ")).lower()
    while kode != "r" and kode != "v" and kode != "p":
        print("Kode Tidak Valid !")
        print("Harap Masukkan Salah Satu Kode (R, V, atau P): ")
        kode = str(input("Masukkan Kode Pelanggan: ")).lower()

    jam = float(input("Lama Sewa: "))
    while jam <= 0:
        print("Lama Sewa harus Lebih dari 0")
        jam = float(input("Lama Sewa: "))
    total_bayar = hitung_biaya(kode, jam)
    jumlah_pelanggan += 1
    total_pendapatan += total_bayar

    tampilkan_struk(kode, jam, total_bayar)
    lanjut = str(
        input("Apakah ingin Menambahkan Data Pelanggan lagi ? (y/n): "))


print(f"Jumlah Pelanggan: {jumlah_pelanggan}")
print(f"Total Pendapatann: {total_pendapatan}")
