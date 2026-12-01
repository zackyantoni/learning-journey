# Break

angka = 0

while angka < 5:
    angka += 1
    print(f"angka sekarang -> {angka}")

    if angka == 3:
        print("nicee")
        break
    print("wassup")
print("enough")



data_int = int(input("hitung sampai :"))
angka = 0

while True:
    angka += 1
    print(f"count = {angka}")

    if angka == data_int:
        print("nicee")
        break
    print("wassup")
print("enough")