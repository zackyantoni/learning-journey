## teknik menduplikat list

a = ["Ucup","Otong","Dudung"]
print(f"a = {a}")

b = a 
print(f"b = {b}")

# merubah member dari a

# ini akan merubah kedua list
a[1] = "Micheale"
b.sort()

print(f"a = {a}")
print(f"b = {b}")


# addres a dan b itu sama
print(f"address a = {hex(id(a))}")
print(f"address b = {hex(id(b))}")

# menduplikat list dengan copy
print("membuat list c dengan a.copy")
c = a.copy()
print(f"address a = {hex(id(a))}")
print(f"address b = {hex(id(b))}")
print(f"address c = {hex(id(c))}")

print(f"a = {a}")
print(f"b = {b}")
print(f"c = {c}")



