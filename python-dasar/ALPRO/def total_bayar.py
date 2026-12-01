def total_bayar(harga, jumlah):
    total = harga * jumlah
    if total > 100000:
        total = total - total * 0.10
    return total


def tampil(harga, jumlah, total):
    total = total_bayar(harga, jumlah)
    diskon = harga * jumlah - total
    print(f"harga barang: {harga} | jumlah barang: {jumlah}")
    print(f"mendapatkan potongan: {diskon}")
    print(f"jumlah yang harus di bayar adalah: {total}")


harga = int(input("Masukkan harga barang: "))
jumlah = int(input("Masukkan jumlah barang: "))
total = total_bayar(harga, jumlah)
tampil(harga, jumlah, total)
