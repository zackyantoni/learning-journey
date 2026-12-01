# operator dictionary

data_dict = {
    "cup":"ucuprucup",
    "tong":"otong sutotong",
    "dung":"dudung srududung"
}
# panjang dictionary
LENDICT = len(data_dict)
print(f"panjang dictionary = {LENDICT}")

# mengecek key exist atau tidak
KEY = "cup"
CHECK = KEY in data_dict
print(f"apakah {KEY} ada di data_dict :{CHECK}")

# mengakses  value (read) dengan get
print(data_dict["cup"])
print(data_dict.get("cup"))
print(data_dict.get("kiss","key tidak di temukan")) # key tidak di temukan

# mengupdate
data_dict["cup"] = "UCUPPPPPPPPP"
print(data_dict)
# menambah
data_dict["sep"] = "aspp asepppp"
print(data_dict)

data_dict.update({"cup":"ucuprucup"})
print(data_dict)

data_dict.update({"jaki":"jakwiiii"})
print(data_dict)

# mendelete data pada dictionary

del data_dict["jaki"]
print(data_dict)