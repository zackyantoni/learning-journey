# KUNCI JAWABAN LEVEL 4 — buka hanya kalau tes sudah lolos atau sudah mentok > 1 hari.


class RekeningBank:
    jumlah_rekening = 0

    def __init__(self, nama, saldo_awal=0):
        if saldo_awal < 0:
            raise ValueError("Saldo awal tidak boleh negatif")
        self.nama = nama
        self.__saldo = saldo_awal
        self.__riwayat = []
        RekeningBank.jumlah_rekening += 1

    @property
    def saldo(self):
        return self.__saldo

    @property
    def riwayat(self):
        return list(self.__riwayat)

    def setor(self, jumlah):
        if jumlah <= 0:
            raise ValueError("Jumlah setor harus lebih dari 0")
        self.__saldo += jumlah
        self.__riwayat.append(("setor", jumlah))
        return self.__saldo

    def tarik(self, jumlah):
        if jumlah <= 0:
            raise ValueError("Jumlah tarik harus lebih dari 0")
        if jumlah > self.__saldo:
            raise ValueError("Saldo tidak cukup")
        self.__saldo -= jumlah
        self.__riwayat.append(("tarik", jumlah))
        return self.__saldo

    def transfer(self, tujuan, jumlah):
        self.tarik(jumlah)      # kalau gagal, error muncul di sini dan setor tidak dijalankan
        tujuan.setor(jumlah)
