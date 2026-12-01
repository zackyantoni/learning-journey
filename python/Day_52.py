# module matematika dengan import

# ini bisa langsung tanpa harus ngetik Day_52MM 
from Day_52MM import tambah,kali,pangkat
# ini bisa di ubah aliasnya
from Day_52MM import tambah as tambahh
from Day_52MM import kali as kalii
from Day_52MM import pangkat as pangkatt

import Day_52MM as matematika # bisa di ubah juga nama nya



hasil_tambah = tambahh(1,2,3,4,5)
print(f"hasil tambah = {hasil_tambah}")

hasil_kali = kalii(1,2,3,4,5)
print(f"hasil kali = {hasil_kali}")

pangkat_3 = pangkatt(3)
print(f"hasil pangkat3 = {pangkat_3(3)}")

