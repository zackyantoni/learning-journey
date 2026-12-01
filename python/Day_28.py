data_0 = [1,2]
data_1 =[3,4,5]

data_list_biasa = [1,2,3,4]
print(f"ini adalah list biasa : {data_list_biasa}")

list_2d = [data_0,data_1,6,7]
print(f"list 2d = {list_2d}")

# contoh penggunaan

peserta_0 = ["Ucup",25,"Laki-laki"]
peserta_1 = ["Dudung",22,"Laki-laki"]
peserta_2 = ["Dedeh",50,"Perempuan"]

list_peserta = [peserta_0,peserta_1,peserta_2]

print(f"peserta = {list_peserta}")

for peserta in list_peserta:
    print(f"Name\t : {peserta[0]}")
    print(f"Age\t : {peserta[1]}")
    print(f"Gender\t : {peserta[2]}\n")

