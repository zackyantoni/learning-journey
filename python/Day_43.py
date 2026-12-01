'''fungsi dengan kembalian'''

# template fungsi dengan kembalian

# def nama_fungsi(argument):
#       badan fungsi
#       return output

# fungsi kuadrat

def kuadrat(input_angka):
    '''Fungsi kuadrat'''
    output_kuadrat = input_angka**2
    return output_kuadrat

y = kuadrat(3)
print(y)

print(kuadrat(6))

z = 10 + kuadrat(7)
print(z)

# fugsi tambah
def tambah(angka_1,angka_2):
    '''fungsi return dengan multi input'''
    return angka_1 + angka_2
a = tambah(10,8)
print(a)

def operasi_matematika(angka_1,angka_2):
    tambah = angka_1 + angka_2
    kurang = angka_1 - angka_2
    kali = angka_1 * angka_2
    bagi = angka_1 / angka_2

    return tambah,kurang,kali,bagi
k,l,m,n = operasi_matematika(10,6)
print(k,l,m,n)

print(f"hasil tambah = {k}")
print(f"hasil kurang = {l}")
print(f"hasil kali = {m}")
print(f"hasil bagi = {n}")