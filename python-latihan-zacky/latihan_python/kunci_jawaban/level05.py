# KUNCI JAWABAN LEVEL 5 — buka hanya kalau tes sudah lolos atau sudah mentok > 1 hari.
# Perhatikan: __saldo diganti jadi _saldo (protected) supaya class turunan boleh memakainya.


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

    def transfer(self, tujuan, jumlah):
        self.tarik(jumlah)
        tujuan.setor(jumlah)


class Tabungan(RekeningBank):
    MAKS_TARIK = 3

    def __init__(self, nama, saldo_awal=0, bunga=2.0):
        super().__init__(nama, saldo_awal)
        self.bunga = bunga
        self._jumlah_tarik = 0

    def tambah_bunga(self):
        jumlah = self._saldo * self.bunga / 100
        self._saldo += jumlah
        self._riwayat.append(("bunga", jumlah))
        return self._saldo

    def tarik(self, jumlah):
        if self._jumlah_tarik >= self.MAKS_TARIK:
            raise ValueError("Batas penarikan tabungan sudah habis")
        hasil = super().tarik(jumlah)
        self._jumlah_tarik += 1      # dihitung hanya kalau penarikan berhasil
        return hasil


class Giro(RekeningBank):
    def __init__(self, nama, saldo_awal=0, batas_minus=500000):
        super().__init__(nama, saldo_awal)
        self.batas_minus = batas_minus

    def tarik(self, jumlah):
        if jumlah <= 0:
            raise ValueError("Jumlah tarik harus lebih dari 0")
        if self._saldo - jumlah < -self.batas_minus:
            raise ValueError("Melewati batas minus giro")
        self._saldo -= jumlah
        self._riwayat.append(("tarik", jumlah))
        return self._saldo


def total_saldo(daftar_rekening):
    return sum(r.saldo for r in daftar_rekening)

# Giro.__mro__ → (Giro, RekeningBank, object)
# Saat method dipanggil, Python mencari dulu di Giro, lalu RekeningBank, lalu object.
