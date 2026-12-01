
#  exception akan terjadi saat program
# mengalami error saat runtime

## contoh
input_user = int(input("masukkan angka: "))
hasil = 0

try:
    hasil =10/input_user
except:
    print("input tidak boleh 0")

print(f"hasil = {hasil}")

## contoh di aplikasi

while(True):
    angka = int(input("masukkan angka pembagi: "))
    try:
        hasil = 10/angka
        print(f"hasil = {hasil}")
        is_done = input ("lanjut y/n ? ")
        if is_done == "n":
            break
    except:
        print("Pembagi tidak boleh 0")

print("akhir dari program 1")

while(True):
    try:
        with open("data.txt",'r') as file:
            print(file.read())
        break
    except:
        print("file data.txt tidak di temukan , membuat file baru")
        with open("data.txt",'w',encoding='utf-8') as file:
            file.write("file baru")
        break

print("akhir dari program 2")

## contoh exception

from numbers import Number

def tambah(a,b):
    if not isinstance(a,Number) or not isinstance(b,Number):
        raise "input harus angka"
    return a+b

print(tambah(1,5))
print("akhir dari program 3")

try:
    hasil = 10/angka
except Exception as error_massage:
    print(error_massage)

try:
    hasil = 10/angka
except ZeroDivisionError as error_massage:
    print(error_massage)
