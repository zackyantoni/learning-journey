'''*args'''

# memasukan data/argument

def fungsi(nama,tinggi,berat):
    print(f"{nama}punya tinggi {tinggi} dan berat {berat}")

fungsi("Ucup",170,45)

def fungsi(data_list):
    data = data_list.copy()
    nama = data[0]
    tinggi = data[1]
    berat = data[2]
    print(f"{nama}punya tinggi {tinggi} dan berat {berat}")

fungsi(["Otong",150,55])


# *args

def fungsi(*args):
    nama = args[0]
    tinggi = args[1]
    berat = args[2]
    print(f"{nama}punya tinggi {tinggi} dan berat {berat}")

fungsi("Dudung",165,45)


# studi kasus

def tambah(*data):
    output = 0
    for angka in data:
        output += angka
    
    return output
hasil = tambah(1,2,3,4,5,6,7,8,9,10)
print(f"hasil = {hasil}")

hasil = tambah(10,11,15)
print(f"hasil = {hasil}")





    
