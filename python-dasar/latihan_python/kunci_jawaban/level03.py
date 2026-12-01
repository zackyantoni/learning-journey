# KUNCI JAWABAN LEVEL 3 — buka hanya kalau tes sudah lolos atau sudah mentok > 1 hari.
import json


def ke_angka(teks):
    try:
        return int(teks)
    except ValueError:
        return None


def bagi_aman(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None


class NilaiTidakValid(Exception):
    pass


def validasi_nilai(n):
    if 0 <= n <= 100:
        return n
    raise NilaiTidakValid(f"Nilai {n} harus di antara 0 dan 100")


def tulis_catatan(path, teks):
    with open(path, "a", encoding="utf-8") as f:
        f.write(teks + "\n")


def baca_catatan(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return [baris.rstrip("\n") for baris in f]
    except FileNotFoundError:
        return []


def hitung_kata(path):
    hasil = {}
    try:
        with open(path, "r", encoding="utf-8") as f:
            for kata in f.read().lower().split():
                hasil[kata] = hasil.get(kata, 0) + 1
    except FileNotFoundError:
        pass
    return hasil


def simpan_nilai(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def muat_nilai(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}
