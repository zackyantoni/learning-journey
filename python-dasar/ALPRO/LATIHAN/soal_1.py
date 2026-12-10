def hitung_BMI(berat, tinggi):
    BMI = berat / (tinggi**2)
    return BMI


def tampilkan_BMI(nama, berat, tinggi):
    BMI = hitung_BMI(berat, tinggi)
    if BMI < 18.15:
        kondisi = "kurus"
    elif BMI < 25:
        kondisi = "Normal"
    elif BMI < 30:
        kondisi = "Gemuk"
    else:
        kondisi = "Obesitas"
    print(f"Nama: {nama}\nBerat Massa Tubuh: {BMI}\nKondisi: {kondisi}")


nama = str(input("Masukkan Nama: "))
berat = float(input("Masukkan Berat Badan (Kg): "))
tinggi = float(input("Masukkan Tinggi Badan (Cm 2): "))
tampilkan_BMI(nama, berat, tinggi)
