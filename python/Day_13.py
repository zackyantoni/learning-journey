# format string


# contoh generic
nama = "marlene"
format_str = f"hello {nama}"

print(format_str)

# boolean
boolean =True
format_str = f"boolean = {boolean}"
print(format_str)

# angka 
angka  = 2005.5
format_str = f"angka = {angka}"
print(format_str)

# bilangan bulat
angka = 15
format_str = f"bilangan bulat = {angka:d}"
print(format_str)

# bilangan dengan ordo ribuan
angka = 2000
format_str = f"Ribuan = {angka:,}"
print(format_str)

# bilaangan desimal
angka  = 2005.54321
format_str = f"desimal = {angka:.3f}"
print(format_str)

# menampilkan leading zero
angka  = 2005.54321
format_str = f"desimal = {angka:010.3f}"
print(format_str)

# menampilkan tada + / -
angka_minus = -10
angka_plus = 10
format_minus = f"minus = {angka_minus:+d}"
format_plus = f"plus = {angka_plus:.2f}"
format_plus
print(format_minus)
print(format_plus)

# memformat persen
peresentase = 0.045
format_persen = f"peresen {peresentase:.2%}"
print(format_persen)

# melakukan operasi artimatika didalam place holder
harga = 10000
jumlah = 5

format_string = f"harga total = Rp. {harga*jumlah:,}"
print(format_string)

# format angka lain (binary, octa, hexadecimal)

angka = 255
format_binary = f"binary = {bin(angka)}"
format_octal = f"octal = {oct(angka)}"
format_hexadecimal = f"hex = {hex(angka)}"

print(format_binary)
print(format_octal)
print(format_hexadecimal)