baris = 5
kolom = 3
nomor = 1

for i in range(baris):
    for j in range(kolom):
        print(nomor, end="\t")
        nomor += 1
    print()


kursi = [["O"] * kolom for i in range(baris)]   # O = kosong

kursi[0][1] = "X"    # terisi
kursi[2][3] = "X"

for i in range(baris):
    for j in range(kolom):
        print(kursi[i][j], end=" ")
    print()


terisi = 0

for i in range(baris):
    for j in range(kolom):
        if kursi[i][j] == "X":
            terisi += 1

print("Kursi terisi:", terisi)
print("Kursi kosong:", baris * kolom - terisi)

nama = []
alamat = []
hobi = []
n = 5

for i in range(n):
    nama.append(input("Masukkan Nama : "))
    alamat.append(input("Masukkan Alamat : "))
    hobi.append(input("Masukkan Hobi"))

print("No\tNama\tAlamat\tHobi")

for i in range(n):
    print(i+1, nama[i], alamat[i], hobi[i], sep="\t")
