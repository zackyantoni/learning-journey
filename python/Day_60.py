## Tutorial cara membaca file eksternal

print(3*"=", " membaca file txt ", 3*"=")
# file = open("data.txt", mode="r")
file = open("PY/data.txt",mode="r")

print(f"status read : {file.readable()}")
print(f"status write : {file.writable()}")

## print(file.read()) # print semua file

# print(file.readline(),end="") # baca baris pertama
# print(file.readline(),end="") # baca baris kedua

## baca semua baris sebagai list
# print(file.readlines())

print(f"apakah file sudah di close : {file.closed}")
file.close()
print(f"apakah file sudah di close : {file.closed}")

## salah satu teknik membuka file di python
print("\n",3*"=", " membaca file txt ", 3*"=")

with open("PY/data.txt", mode="r") as file:
    content = file.readline()
    print(content,end="")
    print(f"apakah file sudah di close : {file.closed}")
    
print(f"apakah file sudah di close : {file.closed}")

