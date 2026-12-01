# KUNCI JAWABAN LEVEL 10 — buka hanya kalau tes sudah lolos atau sudah mentok > 1 hari.


def cari_linear(data, target):
    for i in range(len(data)):
        if data[i] == target:
            return i
    return -1


def cari_biner(data, target):
    kiri, kanan = 0, len(data) - 1
    while kiri <= kanan:
        tengah = (kiri + kanan) // 2
        if data[tengah] == target:
            return tengah
        if data[tengah] < target:
            kiri = tengah + 1
        else:
            kanan = tengah - 1
    return -1


def bubble_sort(data):
    hasil = list(data)
    n = len(hasil)
    for i in range(n):
        ada_tukar = False
        for j in range(n - 1 - i):
            if hasil[j] > hasil[j + 1]:
                hasil[j], hasil[j + 1] = hasil[j + 1], hasil[j]
                ada_tukar = True
        if not ada_tukar:
            break
    return hasil


def selection_sort(data):
    hasil = list(data)
    for i in range(len(hasil)):
        terkecil = i
        for j in range(i + 1, len(hasil)):
            if hasil[j] < hasil[terkecil]:
                terkecil = j
        hasil[i], hasil[terkecil] = hasil[terkecil], hasil[i]
    return hasil


def faktorial(n):
    if n < 0:
        raise ValueError("n tidak boleh negatif")
    if n == 0:
        return 1
    return n * faktorial(n - 1)


def pangkat(a, b):
    if b == 0:
        return 1
    return a * pangkat(a, b - 1)


def fibonacci_memo(n, memo=None):
    if memo is None:
        memo = {}
    if n < 2:
        return n
    if n not in memo:
        memo[n] = fibonacci_memo(n - 1, memo) + fibonacci_memo(n - 2, memo)
    return memo[n]
