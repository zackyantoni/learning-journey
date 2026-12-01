'''**kwargs'''

def fungsi(nama,tinggi,berat):
    '''fungsi biasa'''
    print(f"{nama} punya tinggi {tinggi} dan punya berat {berat}")

fungsi("Ucup",183,79)

def fungsi(**kwargs):
    '''fungsi biasa'''
    nama = kwargs["nama"]
    tinggi = kwargs["tinggi"]
    berat = kwargs["berat"]
    print(f"{nama} punya tinggi {tinggi} dan punya berat {berat}")

fungsi(nama="Ucup",tinggi=183,berat=79)

# studi kasus

def math(*args,**kwargs):
    if kwargs["option"] == "tambah":
        print("operasi penjumlahan")
    elif kwargs["option"] == "kali":
        print("operasi perkalian")

    return 0

hasil = math(1,2,3,4,5,6,option="tambah")
hasil = math(1,2,3,4,5,6,option="kali")


def math(*args,**kwargs):
    output = 0
    if kwargs["option"] == "tambah":
        for angka in args:
            output +=angka

    elif kwargs["option"] == "kali":
        output = 1
        for angka in args:
            output *=angka
    else:
        print("tidak ada operasi")

    return output

hasil = math(1,2,3,4,5,6,option="tambah")
print(f"hasil jumlah {hasil}")

hasil = math(1,2,3,4,option="kali")
print(f"hasil kali {hasil}")