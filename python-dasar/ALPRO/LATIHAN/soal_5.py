def harga_paket(operator):
    if operator == "telkomsel":
        return 50000, 100000
    elif operator == "xl":
        return 45000, 90000
    elif operator == "indosat":
        return 40000, 85000


def hitung_subtotal(operator, jumlah10, jumlah25):
    harga10, harga25 = harga_paket(operator)

    subtotal = (harga10 * jumlah10) + (harga25 * jumlah25)
    return subtotal


def hitung_diskon(total_harga, total_paket):
    if total_paket > 10:
        diskon = total_harga * 0.10
    else:
        diskon = 0
    return diskon


def cek_bonus(total_bayar):
    if total_bayar > 500000:
        bonus = "Voucher 5GB"
    elif total_bayar > 250000:
        bonus = "Stiker"
    else:
        bonus = "Tidak Dapat Bonus"

    print(f"Nama: {nama}")
    print(f"Operator: {operator}")
    print(f"Jumlah Paket 10GB: {jumlah10}")
    print(f"Jumlah Paket 25GB: {jumlah25}")
    print(f"Total Harga: {total_harga}")
    print(f"Diskon: {diskon}")
    print(f"Total Bayar: {total_bayar}")
    print(f"BonusL {bonus}")


nama = str(input("Nama: "))
total_harga = 0
total_paket = 0


lanjut = "y"
while lanjut != "n":

    operator = input(
        "Daftar Operator: \nTelkomsel\nXL\nIndosat\nPilihan: ").lower()
    while operator not in ("telkomsel", "xl", "indosat"):
        print("Operator tidak valid!")
        operator = input("Pilih Operator: ").lower()
    jumlah10 = int(input("Jumlah Paket 10GB: "))
    jumlah25 = int(input("Jumlah Paket 25GB: "))

    subtotal = hitung_subtotal(operator, jumlah10, jumlah25)
    total_harga += subtotal
    total_paket += jumlah10 + jumlah25

    lanjut = input("Apakah Ingin Menambah Pembelian? (y/n): ").lower()

    while lanjut != "y" and lanjut != "n":
        print("Pilihan tidak valid!")
        lanjut = input("Masukkan y atau n: ").lower()

diskon = hitung_diskon(total_harga, total_paket)
total_bayar = total_harga - diskon
cek_bonus(total_bayar)
