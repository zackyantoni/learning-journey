# for i in range(2):
#     for j in range(3):
#         print("i =", i, " j =", j)

baris = 3
kolom = 4
nomor = 1

for i in range(baris):
    for j in range(kolom):
        print(nomor, end="\t")
        nomor += 1
    print()


baris = 8
kolom = 4
nomor = 1

for i in range(baris):
    for j in range(kolom):
        print(nomor, end="\t")
        nomor += 1
    print()


nama = []
alamat = []
umur = []
n = 3
for i in range(n):
    nama.append(input("Nama   : "))
    alamat.append(input("Alamat : "))
    umur.append(int(input("Umur   : ")))

print("No\tNama\tAlamat\tUmur")
for i in range(n):
    print(i+1, nama[i], alamat[i], umur[i], sep="\t")
