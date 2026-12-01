# KUNCI JAWABAN PROYEK — buka hanya kalau tes sudah lolos atau sudah mentok > 1 hari.
# main.py (menu terminal) sengaja tidak diberi kunci: itu bagianmu sepenuhnya.
import json


class Buku:
    def __init__(self, isbn, judul, penulis, tahun, tersedia=True):
        self.isbn = isbn
        self.judul = judul
        self.penulis = penulis
        self.tahun = tahun
        self.tersedia = tersedia

    def __str__(self):
        status = "tersedia" if self.tersedia else "dipinjam"
        return f"[{self.isbn}] {self.judul} - {self.penulis} ({self.tahun}) - {status}"

    def ke_dict(self):
        return {"isbn": self.isbn, "judul": self.judul, "penulis": self.penulis,
                "tahun": self.tahun, "tersedia": self.tersedia}


class Anggota:
    MAKS_PINJAM = 3

    def __init__(self, id_anggota, nama, pinjaman=None):
        self.id_anggota = id_anggota
        self.nama = nama
        self.pinjaman = list(pinjaman) if pinjaman else []

    def ke_dict(self):
        return {"id_anggota": self.id_anggota, "nama": self.nama, "pinjaman": self.pinjaman}


class Perpustakaan:
    def __init__(self):
        self._buku = {}       # isbn -> Buku
        self._anggota = {}    # id -> Anggota

    def tambah_buku(self, buku):
        if buku.isbn in self._buku:
            raise ValueError(f"ISBN {buku.isbn} sudah terdaftar")
        self._buku[buku.isbn] = buku

    def tambah_anggota(self, anggota):
        if anggota.id_anggota in self._anggota:
            raise ValueError(f"ID {anggota.id_anggota} sudah terdaftar")
        self._anggota[anggota.id_anggota] = anggota

    def cari_buku(self, kata):
        kata = kata.lower()
        return [b for b in self._buku.values()
                if kata in b.judul.lower() or kata in b.penulis.lower()]

    def pinjam(self, id_anggota, isbn):
        anggota = self._anggota[id_anggota]   # KeyError kalau tidak ada
        buku = self._buku[isbn]
        if not buku.tersedia:
            raise ValueError("Buku sedang dipinjam")
        if len(anggota.pinjaman) >= Anggota.MAKS_PINJAM:
            raise ValueError("Anggota sudah meminjam 3 buku")
        buku.tersedia = False
        anggota.pinjaman.append(isbn)

    def kembalikan(self, id_anggota, isbn):
        anggota = self._anggota[id_anggota]
        if isbn not in anggota.pinjaman:
            raise ValueError("Anggota tidak meminjam buku ini")
        anggota.pinjaman.remove(isbn)
        self._buku[isbn].tersedia = True

    def buku_tersedia(self):
        return [b for b in self._buku.values() if b.tersedia]

    def simpan(self, path):
        data = {"buku": [b.ke_dict() for b in self._buku.values()],
                "anggota": [a.ke_dict() for a in self._anggota.values()]}
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    @classmethod
    def muat(cls, path):
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        perpus = cls()
        for b in data["buku"]:
            perpus.tambah_buku(Buku(**b))
        for a in data["anggota"]:
            perpus.tambah_anggota(Anggota(**a))
        return perpus
