# LEVEL 3 — File dan Error Handling
# Baca soal lengkapnya di SOAL.md, lalu isi tiap fungsi di bawah.
# Cek jawaban: python -m pytest level03 -v

import json


def ke_angka(teks):
    try:
        return int(teks)
    except ValueError:
        return None


def bagi_aman(a, b):
    try:
        return (a/b)
    except ZeroDivisionError:
        return None


class NilaiTidakValid(Exception):
    pass


def validasi_nilai(n):
    if 0 <= n <= 100:
        return n
    raise NilaiTidakValid(f"Nilai {n} harus di antara rentang 0 sampai 100")


def tulis_catatan(path, teks):
    with open(path, "a", encoding="utf-8") as file:
        file.write(teks + "\n")


def baca_catatan(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            return file.read().splitlines()
    except FileNotFoundError:
        return []


def hitung_kata(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            kata_kata = file.read().lower().split()
            jumlah = {}
            for kata in kata_kata:
                if kata in jumlah:
                    jumlah[kata] += 1
                else:
                    jumlah[kata] = 1
        return jumlah

    except FileNotFoundError:
        return {}


def simpan_nilai(path, data):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file)


def muat_nilai(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}


print(ke_angka(10))
print(bagi_aman(1, 0))
print(validasi_nilai(100))
print(tulis_catatan("c.txt", "belajar python"))
print(tulis_catatan("c.txt", "kerjakan level 3"))
print(baca_catatan("c.txt"))
print(baca_catatan("gada.txt"))
tulis_catatan("jumlah_kata.txt", "saya suka python\npython itu seru")
print(hitung_kata("jumlah_kata.txt"))
simpan_nilai("nilai.json", {"budi": [80, 90]})
print(muat_nilai("nilai.json"))
