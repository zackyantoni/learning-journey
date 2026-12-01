# List

# kumpulan data numbers

data_angka = [1,2,2]
print(data_angka)

# kumpulan data string

data_string = ["ucup", "otong", "odah"]
print(data_string)

# kumplan data boolean

data_boolean = [True, False, True, True]
print(data_boolean)

# kumpulan campuran

data_campuran = [1, "ucup",True]
print(data_campuran)

## cara alternatif membuat list

data_range = range(0,10,2) # range (start,stop, step)
print(data_range)
data_list = list(data_range)
print(data_list)

# membuat list dengan for loop, list comprehnsip
list_pakai_for = [i for i in range(0,10)]
print(list_pakai_for)
# pakai kuadrat/pangkat
list_pakai_for = [i**2 for i in range(0,10)]

#  membuat list menggunakan for if
list_pake_for_if = [i for i in range(0,10) if i !=5]
print(list_pake_for_if)

# genap pake modulus
list_pake_for_if = [i for i in range(0,10) if i%2 ==0]
print(list_pake_for_if)

list_pake_for_if = [i for i in range(0,10) if i%2 !=0]
print(list_pake_for_if)
