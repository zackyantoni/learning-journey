def jumlah_bil_genap(batas_N):
    jumlah = 0
    for i in range(1, -batas_N - 1, -1):
        if i % 2 == 0:
            jumlah = jumlah + i
    return jumlah


def deret_genap(batas_N):
    for i in range(1, -batas_N - 1, -1):
        if i % 2 == 0:
            print(i)
    total = jumlah_bil_genap(batas_N)
    print("\njumlah bilangan genap: ", total)


batas_N = int(
    input("Masukkan angka yang ingin anda hitung jumlahg genap nya: "))
deret_genap(batas_N)
