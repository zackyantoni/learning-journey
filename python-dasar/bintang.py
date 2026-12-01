# # for i in range(1, 10):
# #     for j in range(i):
# #         print("x", end="")
# #     print()

# # baris = 3
# # nama = []
# # umur = []
# # hobi = []
# # for i in range(baris):
# #     nama.append(input("Masukkan Nama :"))
# #     umur.append(input("Masukkan Umur :"))
# #     hobi.append(input("Masukkan Hobi :"))
# # print("no\tNama\tUmur\tHobi")

# # for i in range(baris):
# #     print(i+1, nama[i], umur[i], hobi[i])

baris_bus = 10
kolom_bus = ["A", "B", "C", "D"]
print("-----Denah Bus-----")
for i in range(1, baris_bus+1):
    for j in kolom_bus:
        print(f"[{i}{j}]", end="")
        if j == "B":
            print("\t|\t", end="")
    print()

total = 0
n = 3
for i in range(n):
    