import math


def hitung_volume(bangun):
    if bangun == "balok":
        p = float(input("masukkan panjang: "))
        l = float(input("Masukkan lebar: "))
        t = float(input("Masukkan tinggi: "))
        rumus = p * l * t
    elif bangun == "tabung":
        r = float(input("Masukkan jari-jari: "))
        t = float(input("Masukkan tinggi: "))
        rumus = math.pi * (r**2) * t
    elif bangun == "bola":
        r = float(input("Masukkan jari-jari: "))
        rumus = (4/3) * math.pi * (r**3)
    return rumus


def hitung_luas(bangun):
    if bangun == "jajar genjang":
        a = float(input("Masukkan alas: "))
        t = float(input("Masukkan tinggi: "))
        rumus = a * t
    elif bangun == "segitiga sama sisi (jika tinggi diketahui)":
        a = float(input("Masukkan alas: "))
        t = float(input("Masukkan tinggi: "))
        rumus = (1/2) * a * t
    elif bangun == "segitiga sama sisi (jika sisi diketahui)":
        a = float(input("Masukkan alas: "))
        s = float(input("Masukkan sisi: "))
        rumus = (1/4) * (s**2) * math.sqrt(3)
    print("Luas:", rumus)


print("Selamat Datang di Program Hitung Bangun Datar dan Bangun Ruang")
print("pilih bangun bangun datar dan bangun ruang  yang ingin anda hitung")
print("="*66)
print("Bangun ruang:")
print("1.Balok\n2.Tabung\n3.Bola\n")
print("Bangun Datar: ")
print("1.Jajar genjang\n2.Segitiga Sama Sisi (jika diktahui tingginya)\n3.segitiga sama sisi (jika diktahui sisi )")
print("="*66)

pilih_ruang = input("Pilih Bangun ruang (1-3): ")
pilih_datar = input("Pilih Bangun Datar (1-3): ")

if pilih_ruang == "1":
    bangun_ruang = "balok"
elif pilih_ruang == "2":
    bangun_ruang = "tabung"
elif pilih_ruang == "3":
    bangun_ruang = "nola"

if pilih_datar == "1":
    bangun_datar = "jajar genjang"
elif pilih_datar == "2":
    bangun_datar = "segitiga sama sisi (jika tinggi diketahui)"
elif pilih_datar == "3":
    bangun_datar = "segitiga sama sisi (jika sisi diketahui)"


print("volume: ", hitung_volume(bangun_ruang))
print("="*66)
hitung_luas(bangun_datar)
