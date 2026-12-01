# fungsi dengan argument argument

# def nama_fungsi(argument/input):
#     # badan fungsi

def hello_world(nama):
    # fungsi hello world menerima input dengan nama
    print(f"selamat datang dunia wahai {nama}")


hello_world("ucup")

def tambah(angka1,angka2):
    # fungsi tambah
    hasil = angka1+angka2
    print(f"{angka1} + {angka2} = {hasil}")

tambah (1,5)

def say_hi(list_peserta):
    data_peserta = list_peserta.copy()
    for peserta in data_peserta:
        print(f"yang terhormat {peserta}")


prajurit = ["jaki","zacky","zackyyyy"]

say_hi(prajurit)

    

