# Width and Multiline

# Data

data_nama = "Jaki Jack"
data_umur = 19
data_tingi = 165.
data_ukuran_sepatu = 44

# string  standart
data_string = f"nama = {data_nama},umur = {data_umur},tinggi = {data_tingi},ukuran sepatu = {data_ukuran_sepatu}"
print(5*"="+"DATA STRING"+5*"=" )
print(data_string)

# string multiline (\n)

data_string = f"nama = {data_nama}\numur = {data_umur}\ntinggi = {data_tingi}\nukuran sepatu = {data_ukuran_sepatu}"
print(5*"="+"DATA STRING"+5*"=" )
print(data_string)

# string mulatiline (kutip triplets)

data_string = f"""
nama = {data_nama}
umur = {data_umur}
tinggi = {data_tingi}
ukuran sepatu = {data_ukuran_sepatu}
"""
print(5*"="+"DATA STRING"+5*"=" )
print(data_string)


# mengatur lebar
data_nama = "Jaki"
data_string = f"""
nama          = {data_nama:>5}
umur          = {data_umur:>5}
tinggi        = {data_tingi:>5}
ukuran sepatu = {data_ukuran_sepatu:>5}
"""
print(5*"="+"DATA STRING"+5*"=" )
print(data_string)
