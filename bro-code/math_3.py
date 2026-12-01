import math

# keliling dan luas lingkaran

jari_jari1 = float(input("Masukkan jari jari lingkaran: "))

jari_jari2 = float(input("Masukkan jari jari luas: "))

keliling = 2 * math.pi * jari_jari1

# pow itu buat pangkat dan, 2 itu pangkat yang di inginkan
luas = math.pi * pow(jari_jari2, 2)


# sisi_miring_segitiga

a = float(input("Masukkan nilai sisi A: "))
b = float(input("Masukkan nilai sisi B: "))

c = math.sqrt(pow(a, 2) + pow(b, 2))


# round membulatkan nilai dan ,2 itu batas angka setelah koma yang kita mau
print(f"Keliling lingkaran adalah: {round(keliling, 2)}cm")
print(f"Luas dari lingkaran adalah: {round(luas, 3)}cm^2")

print(f"sisi miring segitiga adalah: {c}")
