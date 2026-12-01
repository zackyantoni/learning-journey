import os

if __name__ == "__main__":
    sistem_operasi = os.name

    while(True):
        match sistem_operasi:
            case "posix": os.system("clear")
            case "nt": os.system("cls")

        print("SELAMAT DATANG DI PROGRAM")
        print("DATA BASE PERPUSAKAAN")
        print("="*30)
        

        print(f"1. Read Data")
        print(f"2. Create Data")
        print(f"3. Update Data")
        print(f"4. Delete Data\n")

        user_option = input("Masukkan opsi: ")

        print("\n" + "="*30 + "\n")

        match user_option:
            case "1": print("1. Read Data")
            case "2": print("2. Create Data")
            case "3": print("3. Update Data")
            case "4": print("4. Delete Data")
        
        print("\n" + "="*30 + "\n")

        is_done = input("Apakah Selesai ? y/n")
        if is_done == "y" or is_done  == "Y":
            break

print("Program berakhir, Terima kasih !!!")
        





