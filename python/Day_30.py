# looping dari list

# for loop
print("for loop")
kumpulan_angka = [4,3,2,1,5,6,]

for angka in kumpulan_angka:
    print(f"angka = {angka}")

peserta = ["Ucup","Otong","Dudung","Diding"]

for nama in peserta:
    print(f"peserta = {nama}")

# for loop dan range #yg atas lebih simpel dan cepat
print("\nfor loop and range")

kumpulan_angka = [19,2,4,6,8,2]

panjang = len(kumpulan_angka)
for i in range(panjang):
    print(f"angka = {kumpulan_angka[i]}")

# while 
print("\nwhile")

kumpulan_angka = [19,2,4,6,8,2]

panjang = len(kumpulan_angka)
i = 0
while i < panjang:
    print(f"angka = {kumpulan_angka[i]}")
    i += 1

# list coprehension
print("\nlist coprehension")

data = ["Ucup",1,2,3,"Otong"]
[print(f"data={i}") for i in data]

angka = [3,4,6,9,1,2,3,]

angka_kudrat = [i**2 for i in angka]
print(f"angka kuadrat = {angka_kudrat}")

# enumerate
print("\nenumerate")
data_list = ["Ucup",1,2,3,"Otong"]

for index,data in enumerate(data_list):
    print(f"index = {index}, data = {data}")