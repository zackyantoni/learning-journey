# belajar casting  
# merubah dari satu ke tipe lain
# tipe data = int, float, str, bool



# INTEGER
print("====INTEGER====")
data_int = 9
print("data = ", data_int, ",type =", type(data_int))

data_float = float(data_int)
data_str = str(data_int)
data_bool = bool(data_int) # false jika 0

print("data = ", data_float, ",type =", type(data_float))
print("data = ", data_str, ",type =", type(data_str))
print("data = ", data_bool, ",type =", type(data_bool))

# FLOAT
print("====FLOAT====")
data_float = 9.5;
print("data = ", data_float, ",type =", type(data_float))

data_int = int(data_float) # di bulatkan ke bawah
data_str = str(data_float)
data_bool = bool(data_float) # false jika 0

print("data = ", data_int, ",type =", type(data_int))
print("data = ", data_str, ",type =", type(data_str))
print("data = ", data_bool, ",type =", type(data_bool))

# BOOLEAN
print("====BOOLEAN====")
data_bool = True;
print("data = ", data_bool, ",type =", type(data_bool))

data_int = int(data_bool) # di bulatkan ke bawah
data_str = str(data_bool)
data_float = float(data_bool)

print("data = ", data_int, ",type =", type(data_int))
print("data = ", data_str, ",type =", type(data_str))
print("data = ", data_float, ",type =", type(data_float))

# STRING
print("====STRING====")
data_str = "20"
print("data = ", data_str, ",type =", type(data_str))

data_int = int(data_str) # di bulatkan ke bawah
data_float = float(data_str)
data_bool = bool(data_str)

print("data = ", data_int, ",type =", type(data_int))
print("data = ", data_float, ",type =", type(data_float))
print("data = ", data_bool, ",type =", type(data_bool))




