x = int(input("Masukkan x: "))
y = int(input("Masukkan y: "))

p = x+y
print("p = ", p)
if p % 2 == 0:
    q = x * y
    print(f"p adalah genap, jadi nilai q adalah: {q}")
elif y != 0:
    q = x/y
    print(f"p adalah ganjil, jadi nilai q adalah: {q}  ")
else:
    print("p adalah ganjil, tetapi q tidak bisa di hitung karena y adalah 0")
