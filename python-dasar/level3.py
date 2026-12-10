def tes_angka(teks):
    try:
        return int(teks)
    except ValueError:
        return None


print(tes_angka("sadasd"))
