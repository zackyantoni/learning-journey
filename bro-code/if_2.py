while True:
    respon = input("Apakah anda menyukai mkananan? (y/n): ")

    if respon.lower() == "y":
        print("Silahkan ini makanan anda")
    else:
        print("Tidak ada makanan untuk anda")

    while True:
        nama = input("Masukkan nama anda: ")
        if nama == "":
            print("anda belum memasukkan nama anda! ")
        else:
            print(f"hallo", {nama})
            break

    lanjut = input("Apakah anda ingin lanjut ? (y/n): ")

    if lanjut.lower() != "y":
        print("program selesai")
        break
