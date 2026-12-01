## operasi

# index 0(-3)   1(-2)   2(-1)
data = ["Ucup","Otong","Dungdung"]

# mengammbil data dari list ini
data_0 = data[0]
print(f"data pertama (index 0) = {data_0}")

data_terakhir = data [-1]
print(f"data terakhir adalah = {data_terakhir}\n")    

# mengambil info jumlah data dalam list
panjang_data = len(data)
print(f"panjang data = {panjang_data}")

## manipulasi data list
print(f"data sebelum ditambah = \n {data}")

data.insert(1,"Asep")
print(f"data sesudah di tambah = \n {data}")

# menambah di akhir list
data.append("Jajang")
print(f"data yang di tambah lagi =\n {data}")

# menambah list dengan list

data_baru = ["Ujang,","Asep","Dadang"]
data.extend(data_baru)
print(f"data gabungan =\n {data}")

# merubah data
data[2] = "michael"
print(f"data rubah =\n {data}")

# menghapus data
## huruf harus sesuai dengan data yang akan di hapus , kalau tidak akan terjadi error

data.remove("Jajang")
print(f"data remove = {data}")

# meremove data paling belakang

data.pop()
print(f"data akhir = \n {data}")
