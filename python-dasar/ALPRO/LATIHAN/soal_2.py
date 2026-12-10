def hitung_kWh(watt, jam, hari):
    kwh = (watt * jam * hari) / 1000
    return kwh


def tagihan_listrik(nama_alat, watt, jam, hari):
    kwh = hitung_kWh(watt, jam, hari)
    biaya = 1500 * kwh
    if kwh <= 50:
        kondisi = "Hemat"
    else:
        kondisi = "Boros"

    print(
        f"\nNama Alat: {nama_alat}\nkWh: {kwh} kWh\nBiaya: Rp.{biaya}\nKategori: {kondisi}")


nama_alat = str(input("Nama Alat: "))
watt = int(input("Watt: "))
jam = int(input("Pemakaian (jam) per hari: "))
hari = int(input("Pemakaian (hari): "))

tagihan_listrik(nama_alat, watt, jam, hari)
