from level07 import (kuadrat_genap, siswa_lulus, urutkan_siswa,
                     frekuensi_huruf, kelompokkan, gabung_stok)


def test_kuadrat_genap():
    assert kuadrat_genap(6) == [4, 16, 36]
    assert kuadrat_genap(1) == []
    assert kuadrat_genap(2) == [4]


def test_siswa_lulus():
    nilai = {"Sari": [80, 90], "Budi": [70, 72], "Andi": [75, 75]}
    assert siswa_lulus(nilai) == ["Andi", "Sari"]
    assert siswa_lulus(nilai, batas=85) == ["Sari"]
    assert siswa_lulus({}) == []


def test_urutkan_siswa():
    daftar = [{"nama": "Budi", "nilai": 80},
              {"nama": "Andi", "nilai": 90},
              {"nama": "Cici", "nilai": 80}]
    hasil = urutkan_siswa(daftar)
    assert [s["nama"] for s in hasil] == ["Budi", "Cici", "Andi"]


def test_urutkan_siswa_terbalik():
    daftar = [{"nama": "Budi", "nilai": 80}, {"nama": "Andi", "nilai": 90}]
    assert [s["nama"] for s in urutkan_siswa(daftar, terbalik=True)] == ["Andi", "Budi"]


def test_frekuensi_huruf():
    assert frekuensi_huruf("Aa b!") == {"a": 2, "b": 1}
    assert frekuensi_huruf("123 !!") == {}


def test_kelompokkan():
    hasil = kelompokkan(["apel", "Anggur", "jeruk"])
    assert hasil == {"a": ["apel", "Anggur"], "j": ["jeruk"]}


def test_gabung_stok():
    a = {"apel": 3, "jeruk": 2}
    b = {"apel": 5, "mangga": 1}
    assert gabung_stok(a, b) == {"apel": 8, "jeruk": 2, "mangga": 1}


def test_gabung_stok_tidak_mengubah_asli():
    a = {"apel": 3}
    b = {"apel": 5}
    assert gabung_stok(a, b) == {"apel": 8}
    assert a == {"apel": 3}
    assert b == {"apel": 5}
