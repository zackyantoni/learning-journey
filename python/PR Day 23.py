sisi = int(input("Masukan panjang sisi :"))
spasi = 1
count = 1
while True:

    if (count < sisi):
        print((spasi*"*").center(sisi+1))
        count += 2
        spasi += 2
    else:
        print((spasi*"*").center(sisi+1))
        spasi -= 2
    
    if spasi < 1:
        break