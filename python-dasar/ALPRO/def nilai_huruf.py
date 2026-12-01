def nilai_huruf(nilai):
    if nilai >= 85:
        return "A"
    elif nilai >= 70:
        return "B"
    elif nilai >= 55:
        return "C"
    else:
        return "D"


nilai = int(input("Masukkan nilai: "))

print("Nilai huruf", nilai_huruf(nilai))
