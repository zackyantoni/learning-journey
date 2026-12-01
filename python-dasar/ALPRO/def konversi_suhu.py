def konversi_suhu(c):
    hasil = 9/5 * c + 32
    return hasil


c = float(input("Masukkan suhu dalam celcius: "))

print(f"{c} C = {konversi_suhu(c)} F")
