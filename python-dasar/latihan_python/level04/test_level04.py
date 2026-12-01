import pytest
from level04 import RekeningBank


def test_buat_rekening():
    r = RekeningBank("Budi", 100000)
    assert r.nama == "Budi"
    assert r.saldo == 100000


def test_saldo_awal_default_nol():
    assert RekeningBank("Sari").saldo == 0


def test_saldo_awal_negatif_ditolak():
    with pytest.raises(ValueError):
        RekeningBank("Budi", -1)


def test_setor():
    r = RekeningBank("Budi", 100000)
    assert r.setor(50000) == 150000
    assert r.saldo == 150000


def test_setor_tidak_valid():
    r = RekeningBank("Budi", 100000)
    with pytest.raises(ValueError):
        r.setor(0)
    with pytest.raises(ValueError):
        r.setor(-5000)
    assert r.saldo == 100000


def test_tarik():
    r = RekeningBank("Budi", 100000)
    assert r.tarik(30000) == 70000


def test_tarik_melebihi_saldo():
    r = RekeningBank("Budi", 100000)
    with pytest.raises(ValueError):
        r.tarik(100001)
    assert r.saldo == 100000


def test_tarik_tidak_valid():
    r = RekeningBank("Budi", 100000)
    with pytest.raises(ValueError):
        r.tarik(0)


def test_saldo_tidak_bisa_diubah_langsung():
    r = RekeningBank("Budi", 100000)
    with pytest.raises(AttributeError):
        r.saldo = 999999999
    assert r.saldo == 100000


def test_riwayat():
    r = RekeningBank("Budi", 100000)
    r.setor(50000)
    r.tarik(30000)
    assert r.riwayat == [("setor", 50000), ("tarik", 30000)]


def test_riwayat_adalah_salinan():
    r = RekeningBank("Budi", 100000)
    r.setor(50000)
    salinan = r.riwayat
    salinan.append(("palsu", 1))
    assert r.riwayat == [("setor", 50000)]


def test_transfer():
    budi = RekeningBank("Budi", 100000)
    sari = RekeningBank("Sari", 0)
    budi.transfer(sari, 40000)
    assert budi.saldo == 60000
    assert sari.saldo == 40000


def test_transfer_gagal_tidak_mengubah_apa_pun():
    budi = RekeningBank("Budi", 10000)
    sari = RekeningBank("Sari", 0)
    with pytest.raises(ValueError):
        budi.transfer(sari, 50000)
    assert budi.saldo == 10000
    assert sari.saldo == 0


def test_jumlah_rekening_class_variable():
    sebelum = RekeningBank.jumlah_rekening
    RekeningBank("A")
    RekeningBank("B")
    assert RekeningBank.jumlah_rekening == sebelum + 2
