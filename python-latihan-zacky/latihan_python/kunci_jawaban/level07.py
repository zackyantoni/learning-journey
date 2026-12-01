# KUNCI JAWABAN LEVEL 7 — buka hanya kalau tes sudah lolos atau sudah mentok > 1 hari.


def kuadrat_genap(n):
    return [x * x for x in range(1, n + 1) if x % 2 == 0]


def siswa_lulus(nilai, batas=75):
    return sorted(nama for nama, daftar in nilai.items() if sum(daftar) / len(daftar) >= batas)


def urutkan_siswa(daftar, terbalik=False):
    return sorted(daftar, key=lambda s: (s["nilai"], s["nama"]), reverse=terbalik)


def frekuensi_huruf(teks):
    hasil = {}
    for h in teks.lower():
        if h.isalpha():
            hasil[h] = hasil.get(h, 0) + 1
    return hasil


def kelompokkan(kata_list):
    hasil = {}
    for kata in kata_list:
        hasil.setdefault(kata[0].lower(), []).append(kata)
    return hasil


def gabung_stok(a, b):
    hasil = dict(a)
    for barang, jumlah in b.items():
        hasil[barang] = hasil.get(barang, 0) + jumlah
    return hasil
