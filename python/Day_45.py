# Latihan fungsi

import os

# program menghitung luas dan keliling persegi panjang

# membuat header program

# print(f"{'program menghitung luas':^40}")
# print(f"{'dan keliling persegi panjang':^40}")
# print(f"{'-'*40:^40}")

# # mengambil input user

# LEBAR  = int(input("Masukkan nilai lebar :"))
# PANJANG = int(input("Masukkan nilai panjang :"))

# # program menghitung luas

# LUAS = PANJANG+LEBAR
# KELILING = 2*(PANJANG*LEBAR)

# # tampilkan hasilnya 
# print(f"hasil perhitungan LUAS = {LUAS} ")
# print(f"hasil perhitungan KELILING = {KELILING} ")
os.system("cls")
def header():
    '''fungsi header'''
    os.system("cls")
    print(f"{'program menghitung luas':^40}")
    print(f"{'dan keliling persegi panjang':^40}")
    print(f"{'-'*40:^40}")

def input_user():
    '''fungsi input user'''
    # mengambil input user
    lebar = int(input("Masukkan nilai lebar :"))
    panjang = int(input("Masukkan nilai panjang :"))

    return lebar,panjang

def hitung_luas(lebar,panjang):
    '''fungsi luas'''
    return lebar*panjang

def hitung_keliling(lebar,panjang):
    '''fungsi keliling'''
    return 2*(lebar+panjang)


def display(message,value):
    print(f"hasil perhitungan {message} = {value}")
    
# program utamanya
while True:
    header()
    LEBAR,PANJANG = input_user()
    LUAS = hitung_luas(LEBAR,PANJANG)
    KELILING = hitung_keliling(LEBAR,PANJANG)

    display("luas", LUAS)
    display("keliling", KELILING)



    iscontinue = input("Apakah lanjut (y/n)?")
    if iscontinue == "n":
        break
print("program selesai terima kasih")




