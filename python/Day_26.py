data_angka = [4,6,2,3,6,9,1,2,4,9,8,7,6,7,8,9,9,6,5,3,2,2]

print(f"data_angka = \n {data_angka}")

# count data

jumlah_data_4 = data_angka.count(4)
print(f"jumlah angka 4 = {jumlah_data_4}")

# ambil posisi data

data = ["Ucup","Otong","Ujang"]

print(f"data = {data}")

index_dudung = data.index("Ucup")
print(f"data index Ucup = {index_dudung}")

# menggurutkan list

print(f"data angka sebelum di sort = \n{data_angka}")
data_angka.sort()
print(f"data angka sesudah di sort = \n{data_angka}")

print(f"data = {data}")
data.sort()
print(f"data sort = {data}")

# reverse
data_angka.reverse()
data.reverse()
print(f"data reverse = \n{data_angka} \n{data}")

