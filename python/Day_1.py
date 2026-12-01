import time
start_time = time.time()

print ("hello world")
print ("hallo")

a = 10
b = 9
print ("nilai a =",a)
print ("nilai b =",b)
print (time.time() - start_time, "detik")
a = 11
b = a

print ("nilai a =",b)
print ("nilai a =",a)
# tipe data (integer) = angka satuan
data_integer = 1
print("data : ", data_integer)
print("-bertipe : ", type(data_integer))

# tipe data (float) = angka dengan koma
data_float = 1.5
print("data : ", data_float)
print("-bertipe" , type(data_float))

#tipe daya (string) = kumpulan karakter
data_string = "ucup"
print("data : ", data_string)
print("-bertipe" , type(data_string))

# tipe data (booleoan) = biner true/false
data_bool = False
print("data : ", data_bool)
print("-bertipe" , type(data_bool))

#tipe data kompleks
data_complex = complex (5,6)
print("data : ", data_complex)
print("-bertipe" , type(data_complex))

# tipe data dari bahasa C
from ctypes import c_double, c_char

data_c_double = c_double(10.5)
print("data : ", data_c_double)
print("-bertipe" , type(data_c_double))
