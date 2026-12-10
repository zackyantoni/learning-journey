# perulangan untuk system kasir

def jenis_mie(merek):
    if merek == "indomie":
        kuah = 55000
        goreng = 65000
    elif merek == "sedap":
        kuah = 53000
        goreng = 62500
    elif merek == "sarimi":
        kuah = 62500
        goreng = 60000
    else:
        print("merek tidak ditemukan")
        kuah = 0
        goreng = 0
    return kuah, goreng


def hitung_subtotal(harga_kuah, harga_goreng, jumlah_kuah, jumlah_goreng):
    subtotal = (harga_kuah * jumlah_kuah) + (harga_goreng * jumlah_goreng)
    karton = jumlah_kuah + jumlah_goreng
    return subtotal, karton


def hitung_diskon(total_harga, total_karton):
    if total_karton > 20:
        diskon = total_harga * 0.10
    else:
        diskon = 0
    return diskon


def cek_bonus(total_bayar):
    if total_bayar > 2000000:
        print("Bonus : Tas Cantik")
    elif total_bayar > 1000000:
        print("Bonus : Jas Hujan")
    else:
        print("Tidak dapat bonus")


nama = input("Masukkan Nama : ")
merek = input("Pilih Merek (Indomie, Sedap, Sarimi ): ").lower()

while merek != "indomie" and merek != "sedap" and merek != "sarimi":
    print("Merek salah, harap Piih Merek yang Tersedia")
    merek = input("Pilih Merek (Indomie, Sedap, Sarimi ): ").lower()

total_bayar = 0
total_karton = 0

lanjut = "y"

while lanjut == "y":
    harga_kuah, harga_goreng = jenis_mie(merek)

    jumlah_kuah = int(input("Jumlah Mie Kuah (karton): "))
    jumlah_goreng = int(input("Jumlah Mie Goreng (karton): "))

    subtotal, karton = hitung_subtotal(
        harga_kuah, harga_goreng, jumlah_kuah, jumlah_goreng)

    total_bayar += subtotal
    total_karton += karton

    lanjut = input("Beli merek lain? (y/n): ").lower()

    while lanjut != "y" and lanjut != "n":
        print("Jawaban salah, harap ketik y atau n")
        lanjut = input("Beli merek lain? (y/n): ").lower()

    if lanjut == "y":
        merek = input("Pilih Merek (Indomie, Sedap, Sarimi): ").lower()
        while merek != "indomie" and merek != "sedap" and merek != "sarimi":
            print("Merek salah, harap masukkan merek yang tersedia")
            merek = input("Pilih Merek (Indomie, Sedap, Sarimi): ").lower()

diskon = hitung_diskon(total_bayar, total_karton)
total_akhir = total_bayar - diskon

print("Nama:", nama)
print("Total karton:", total_karton)
print("Total belanja:", total_bayar)
print("Diskon:", diskon)
print("Total bayar:", total_akhir)
cek_bonus(total_akhir)
