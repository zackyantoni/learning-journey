# program list buku
list_buku = []
while True:
    print("Masukkan data buku")
    judul = input("Judul buku\t: ")
    penulis = input("Nama peulis\t: ")

    data_buku = [judul,penulis]
    list_buku.append(data_buku)


    print("\n\n","="*10,"Data buku","="*10)

    for index,buku in enumerate(list_buku):
        print(f"{index+1} | {buku[0]} | {judul[1]}")

    print("\n\n","="*20)
    isLanjut = input("Apakah anda ingin lanjut ?(y/n) ")

    if isLanjut == "n":
        break

print("program selesai")

