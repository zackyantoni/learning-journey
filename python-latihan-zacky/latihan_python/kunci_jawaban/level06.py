# KUNCI JAWABAN LEVEL 6 — buka hanya kalau tes sudah lolos atau sudah mentok > 1 hari.
import math


class RekeningBank:
    jumlah_rekening = 0

    def __init__(self, nama, saldo_awal=0):
        if saldo_awal < 0:
            raise ValueError("Saldo awal tidak boleh negatif")
        self.nama = nama
        self._saldo = saldo_awal
        self._riwayat = []
        RekeningBank.jumlah_rekening += 1

    @property
    def saldo(self):
        return self._saldo

    @property
    def riwayat(self):
        return list(self._riwayat)

    def setor(self, jumlah):
        if jumlah <= 0:
            raise ValueError("Jumlah setor harus lebih dari 0")
        self._saldo += jumlah
        self._riwayat.append(("setor", jumlah))
        return self._saldo

    def tarik(self, jumlah):
        if jumlah <= 0:
            raise ValueError("Jumlah tarik harus lebih dari 0")
        if jumlah > self._saldo:
            raise ValueError("Saldo tidak cukup")
        self._saldo -= jumlah
        self._riwayat.append(("tarik", jumlah))
        return self._saldo

    def __str__(self):
        rupiah = f"{int(self._saldo):,}".replace(",", ".")
        return f"Rekening {self.nama} | Saldo: Rp{rupiah}"

    def __repr__(self):
        return f"RekeningBank({self.nama!r}, {self._saldo})"

    def __eq__(self, other):
        return self.nama == other.nama and self._saldo == other._saldo

    def __lt__(self, other):
        return self._saldo < other._saldo

    def __len__(self):
        return len(self._riwayat)


class Pecahan:
    def __init__(self, pembilang, penyebut):
        if penyebut == 0:
            raise ValueError("Penyebut tidak boleh 0")
        fpb = math.gcd(pembilang, penyebut)
        self.pembilang = pembilang // fpb
        self.penyebut = penyebut // fpb

    def __str__(self):
        return f"{self.pembilang}/{self.penyebut}"

    def __repr__(self):
        return f"Pecahan({self.pembilang}, {self.penyebut})"

    def __eq__(self, other):
        return self.pembilang == other.pembilang and self.penyebut == other.penyebut

    def __add__(self, other):
        return Pecahan(self.pembilang * other.penyebut + other.pembilang * self.penyebut,
                       self.penyebut * other.penyebut)

    def __mul__(self, other):
        return Pecahan(self.pembilang * other.pembilang, self.penyebut * other.penyebut)
