# __main__ adalah top level environment

# __name__ == "__main__" akan terjadi jika ada di file program utama

## __name__ pada file program utama
print(f"nilai __name__ pada main.py = {__name__}")

## name pada program eksternal

from package import fungsi

## contoh penggunaan main

# deklarasi

def fungsi_tambah(a:int,b:int)->int:
    return a+b

# fungsi utama
if __name__ == "__main__":
    angka1 = 10
    angka2 = 30
    hasil = fungsi_tambah(angka1,angka2)
    print(f"hasil tambah ={hasil}")