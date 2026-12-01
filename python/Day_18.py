# Latihan

# Kalkulator sederhana

print(20*"=")
print("kalkulator sederhana")
print(20*"=")

angka_1 = float(input("Masukkan angka 1 ="))
operator = input(" operator (+,-,*,/) :")
angka_2 = float(input("Masukkan angka 2 ="))

if operator == "+":
    hasil = angka_1 + angka_2
    print(f"hasilnya adalah {hasil}")
elif operator == "-":
    hasil = angka_1 - angka_2
    print(f"hasilnya adalah {hasil}")
elif operator == "x":
    hasil = angka_1 * angka_2
    print(f"hasilnya adalah {hasil}")
elif operator == "/":
    hasil = angka_1 / angka_2
    print(f"hasilnya adalah {hasil}")
else:
    print("tolong masukkan angka ddan operator dengN benar")
print("akhir dari program")



