# Date and Time

import datetime as dt

hari_ini = dt.date.today()
print(hari_ini)
print(f"hari:{hari_ini:%A}")
print("Silahkan masukkan tanggal, \nbulan dan tahun lahir\n")
tanggal = int(input("tanggal \t:"))
bulan = int(input("bulan \t\t:"))
tahun = int(input("tahun \t\t:"))

tanggal_lahir = dt.date(tahun,bulan,tanggal)
print(f"\ntanggal lahir anda adalah :{tanggal_lahir}")
print(f"pada hari:{tanggal_lahir:%A}")

umur_hari = hari_ini - tanggal_lahir
umur_tahun = umur_hari.days // 365
umur_bulan_sisa = (umur_hari.days % 365) // 30

print(umur_hari)
print(f"jadi umur anda sekarang adalah :{umur_tahun} tahun, {umur_bulan_sisa}, bulan")

