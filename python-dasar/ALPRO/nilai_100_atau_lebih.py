nilai_1 = int(input("Masukkan NIlai ke-1 :"))
nilai_2 = int(input("Masukkan NIlai ke-2 :"))
nilai_3 = int(input("Masukkan NIlai ke-3 :"))
nilai_4 = int(input("Masukkan NIlai ke-4 :"))
nilai_5 = int(input("Masukkan NIlai ke-5 :"))
nilai_6 = int(input("Masukkan NIlai ke-6 :"))
nilai_7 = int(input("Masukkan NIlai ke-7 :"))

total = nilai_1 + nilai_2 + nilai_3 + nilai_4 + nilai_5 + nilai_6 + nilai_7
if total > 100:
    print("Nilai lebih dari 100")
elif total < 100:
    print("Nilai kurang dari 100")
else:
    print("Nilai tepat 100")
