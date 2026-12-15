def cek_prima(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True


def jumlah_prima(batas):
    total = 0
    for n in range(1, batas + 1):
        if cek_prima(n):
            total += n
    return total


def tampilkan_deret_prima(batas):
    for i in range(1, batas + 1):
        if cek_prima(i):
            print(i, end=" ")

    print()
    print(f"Jumlah: {jumlah_prima(batas)}")


batas = int(input("Masukkan batas: "))
tampilkan_deret_prima(batas)
