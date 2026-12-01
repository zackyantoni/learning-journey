waktu_parkir = int(input("Berapa jam lama parkir mobil: "))
jam_pertama = 10000
satu_jam_lebih = 7000
if waktu_parkir == 1:
    total = jam_pertama
    print(
        f"Waktu parkir: {waktu_parkir} jam | Bayar parkir Rp. {total:,}".replace(",", "."))
elif waktu_parkir > 1:
    total = jam_pertama + (satu_jam_lebih * (waktu_parkir - 1))
    print(
        f"Waktu parkir: {waktu_parkir} jam | Bayar parkir Rp. {total:,}".replace(",", "."))
