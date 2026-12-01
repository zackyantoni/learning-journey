import time

t_start = time.time()
import package.matematika

hasil_tambah = package.matematika.tambah(1,2,3,4,5)
print(f"hasil tambah dari package adalah = {hasil_tambah}")
t_end = time.time()

print(f"wakut eksekusi adalah = {t_end - t_start}")

