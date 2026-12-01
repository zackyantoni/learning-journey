import os

def header():
    '''fungsi header'''
    os.system("cls")
    print(f"{'program menghitung persegi panjang':^40}")
    print(f"{'-'*40}")

def input_user():
    lebar = int(input("Masukkan nilai lebar :"))
    panjang = int(input("Masukkan nilai panjang :"))
    return panjang,lebar

def pilihan_operasi():
    print("\nPilihan operasi")
    print("1. HItung luas")
    print("2. HItung keliling")
    print("3. HItung luas dan keliling")

    pilihan = input("Masukkan pilihan (1/2/3)")
    return pilihan

def hitung_luas(lebar,panjang):
    '''fungsi luas'''
    return lebar*panjang

def hitung_keliling(lebar,panjang):
    '''fungsi keliling'''
    return 2*(lebar+panjang)

def display(message, value):
    '''fungsi display'''
    print(f"Hasil perhitungan {message} = {value}")

# program utama

while True:
    header()

    LEBAR,PANJANG = input_user()
    pilihan = pilihan_operasi()

    print()

    if pilihan == "1":
        LUAS = hitung_luas(LUAS,LEBAR)
        display("luas", LUAS)
    
    elif pilihan == "2":
        KELILING = hitung_keliling(LEBAR,PANJANG)
        display("keliling", KELILING)
    
    elif pilihan == "3":
        LUAS = hitung_luas(LUAS,LEBAR)
        KELILING = hitung_keliling(LEBAR,PANJANG)

        display("luas", LUAS)
        display("keliling", KELILING)

    else:
        print("Pilihan tidak valid")
    
    iscontinue = input("\nApakah lanjut (y/n)? ")
    if iscontinue.lower() == "n":
        break

print("Program selesai, terima kasih.")
