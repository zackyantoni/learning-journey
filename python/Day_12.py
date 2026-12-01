# operator dalam bentuk methods

# merubah case dari string

# merubah semua ke upper case

salam = "bro!"
print("normal = " + salam)

salam = salam.upper()
print("upper = " + salam)

# merubah semua ke lower case

alay = "Aku Kece Abizz"
print("normal = " + alay)

alay = alay.lower()
print("lower = " + alay)

# pengecekan dengan isX method

# contoh pengecekan lower case

salam = "sist"
apakah_lower = salam.islower() #hasilnya boolean
print(salam + " is  lower =", " " + str(apakah_lower))
apakah_upper = salam.isupper() #hasilnya boolean
print(salam + " is upper =", " " + str(apakah_upper))

# isalpha() <-- untuk mengecek semuanya huruf
kalimat = "akujawa"
apakah_alpha = kalimat.isalpha() #hasilnya boolean
print(kalimat + " is  alpha =", " " + str(apakah_alpha))
kalimat = "aku jawa"
apakah_alpha = kalimat.isalpha() #hasilnya boolean
print(kalimat + " is  alpha =", " " + str(apakah_alpha))




# isalnum() <-- huruf dan angka
reaksi = "gggggggg123"
apakah_alnum = reaksi.isalnum() #hasilnya boolean
print(reaksi + " is  alnum =", " " + str(apakah_alnum))


# isdecimal() <-- angka saja
bilangan = "12"
apakah_alnum = bilangan.isdecimal() #hasilnya boolean
print(bilangan + " is  alnum =", " " + str(apakah_alnum))

# isspace() <-- spasi.tab,newline \n
spasi = "   "
apakah_spasi = spasi.isspace()
print(spasi + " is spasi ="," ",str(apakah_spasi))

# istitle() <-- semua kata dimulai dengan huruf besar
judul = "The Loser"
cek_judul = judul.istitle()
print(judul + " is title ="," ",str(cek_judul))

## ngecek komponen startswitch() end switch() <-- keren

cek_start ="Prabowo wowo".startswith("Prabowo")
print("start " + str(cek_start))

cek_end ="Prabowo wowo".endswith("wowo")
print("end " + str(cek_start))

## penggabungan komponen join() split()
pisah = ['aku','adalah','manusia']
gabungan =  ','.join(pisah)
print(pisah)
print(gabungan)
pisah = ['aku','adalah','manusia']
gabungan =  ' '.join(pisah)
print(pisah)
print(gabungan)


gabungan =  "akuemmadalahemmmanusia"
print(gabungan.split('emm'))

# alokasi karakter
kanan = "kanan".rjust(10)
print("'"+kanan+"'")

kiri = "kiri".ljust(10)
print("'"+kiri+"'")

tengah = "tengah".center(20,"-")
print("'"+tengah+"'")

# kebalikannya <--- strip

tengah = "tengah".strip("-")
print("'"+tengah+"'")

