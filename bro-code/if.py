umur = int(input("Masukkan usia anda: "))

if umur >= 100:
    print("Anda terlalu tua")
elif umur >= 18:
    print("Anda tervertifikasi!")
elif umur <= 0:
    print("Anda belum lahir")

else:
    print("Usia anda harus 18 tahun ke atas")
