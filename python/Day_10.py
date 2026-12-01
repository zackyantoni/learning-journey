data = "ini adalah string"
print(data)
print(type(data))

# cara membuat string 

#   1.menggunakan single qoute '...'   
#   2.menggunakn double quote "..."

data = 'menggunakan single quote'
print(data)

data = "menggunakan double quote"
print(data)

print('"hallo')
print("'hai'")
print("ini adalah hari jum'at")

# 2.menggunkan tanda \

# membuat tanda ' menjadi string
print('mari kita sholat jum\'at')

# backslash \\
print("c:\\user\\jaki")

# tab ke kanan \t
print("ucup\totong,semakin jauh")

#  backspace, newline (turun ke bawah) \n
print("ucup \notong,jadi deketan")

#  newline, hapus 1 karakter ke belakang  \b
print("ucup \botong,jadi deketan")

# 3. string literal atau raw

# hati hati
print('c:\nnew folder')

# menggunakan raw string
print(r'c:\new folder')

# multiline literal string
print("""
nama : ucup
kelas : 3
""")

# multiline literal string and raw
print(r"""
Nama : ucup
Kelas : 3 SD\new normal
Website : www.ucup.com/newID
""")

