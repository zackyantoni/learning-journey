# def jumlah_angka(*angka):
#     total = 0
#     for i in angka:
#         total = total + i
#     return total


# print(jumlah_angka(12, 10, 1))


# def info(**data):
#     print("Hasil Data:", data)
#     for kunci, nilai in data.items():
#         print(f"{kunci} -> {nilai}")


# info(nama="Zacky", prodi="Teknik Informatika", semester=1)

# data_siswa = [
#     {"nama": "Zacky", "nilai": 90},
#     {"nama": "Bayu", "nilai": 50},
#     {"nama": "Lio", "nilai": 70}
# ]

# nilai_tertinggi = sorted(
#     data_siswa, key=lambda mhs: mhs["nilai"], reverse=True)

# for siswa in nilai_tertinggi:
#     print(siswa)


# def hitung_gaji(gaji_pokok, bonus=500000):
#     total_gaji = gaji_pokok + bonus
#     return total_gaji


# print(hitung_gaji(1000000))
# print(hitung_gaji(1000000, 250000))

# poin = 100


# def tambah_poin(poin_sekarang, tambah):
#     return poin_sekarang + tambah


# # Urusan input user ditaruh di luar
# angka_input = int(input("Masukkan poin yang ingin ditambahkan: "))
# poin = tambah_poin(poin, angka_input)

# print(f"Poin sekarang adalah: {poin}")

kas_toko = 1000000
print("Kas toko: ", kas_toko)
riwayat_transaksi = [
    {"pembeli": "Andi", "total": 15000},
    {"pembeli": "Budi", "total": 45000}
]


def hitung_subtotal(*harga_barang):
    total_barang = 0
    for i in harga_barang:
        total_barang += i
    return total_barang


def hitung_total_bayar(subtotal, biaya_admin=5000):
    subtotal += biaya_admin
    return subtotal


def tambah_kas(kas_sekarang, pemasukan):
    total = kas_sekarang + pemasukan
    return total


def cetak_struk(**info_transaksi):
    for kunci, nilai in info_transaksi.items():
        print(f"{kunci} -> {nilai}")


subtotal_zacky = hitung_subtotal(100000, 150000, 50000)

total_bayar_zacky = hitung_total_bayar(subtotal_zacky)
cetak_struk(pembeli="zacky", metode="QRIS", total=total_bayar_zacky)

kas_toko = tambah_kas(kas_toko, total_bayar_zacky)
print("Saldo kas toko saat ini:", kas_toko)
riwayat_transaksi.append({"pembeli": "zacky", "total": total_bayar_zacky})

rekap_terurut = sorted(
    riwayat_transaksi, key=lambda trx: trx["total"], reverse=True)

for i in rekap_terurut:
    print(i)
