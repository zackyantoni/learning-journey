baris_bus = 5
kolom_kursi = ["A", "B", "C", "D"]

print("=== DENAH KURSI BUS ===")
for baris in range(1, baris_bus + 1):
    for huruf in kolom_kursi:
        # Mencetak nomor baris dan huruf kursi (misal: 1A, 1B)
        print(f"[{baris}{huruf}]", end=" ")

        # Menambahkan lorong jalan di tengah antara kursi B dan C
        if huruf == "B":
            print(" | ", end=" ")
    print()  # Pindah ke baris berikutnya

n = 3
nama = []
alamat = []
umur = []

for i in range(n):
    nama.append(input("Nama   : "))
    alamat.append(input("Alamat : "))
    umur.append(int(input("Umur   : ")))

print("No\tNama\tAlamat\tUmur")
for i in range(n):
    print(i+1, nama[i], alamat[i], umur[i], sep="\t")

total = 0
for i in range(n):
    total += umur[i]

print("Rata-rata:", total / n)

terbesar = umur[0]
for i in range(n):
    if umur[i] > terbesar:
        terbesar = umur[i]

print("Umur terbesar:", terbesar)
