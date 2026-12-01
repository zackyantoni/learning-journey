## Global dan local scope

nama_global = "Otong" # <- ini variabel global


# akses variabel global dalam fungsi
def fungsi():
    print(f"fungsi menampilkan {nama_global}")


fungsi()

# akses variabel global dalam loop
for i in range(0,5):
    print(f"loop {i} - {nama_global}")

# percabangan 
if True:
    print(f"if menampilkan {nama_global}")


# variabel lokal scope

def fungsi2():
    nama_lokal = "Ucup" # <- variabel lokal scope

fungsi2()
# print(nama_local) # tidak bisa di lakukan

## Contoh 1: penggunaan

def say_otong():
    print(f"Hello {nama}")

nama = "Otong"
say_otong()

## contoh 2: merubah variabel

angka = 0
name = "Ucup"

def ubah(nilai_baru, nama_baru):
    global angka # fungsi ini mendapatkan akses global
    global name
    angka = nilai_baru
    name = nama_baru

print(f"Sebelum {angka, name}")

ubah(10,"Otong")

print(f"Sesudah {angka, name}")

## contoh 3:
angka = 0

for i in range(0,5):
    angka += i
    angka_dummy = 0

print(angka)
print(angka_dummy)

if True:
    angka = 10
    angka_dummy

print(angka)
print(angka_dummy)



