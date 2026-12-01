import pytest
from level05 import RekeningBank, Tabungan, Giro, total_saldo


def test_tabungan_turunan_rekening():
    t = Tabungan("Budi", 100000)
    assert isinstance(t, RekeningBank)
    assert t.nama == "Budi"
    assert t.saldo == 100000


def test_tabungan_bunga_default():
    t = Tabungan("Budi", 100000)
    assert t.tambah_bunga() == pytest.approx(102000)


def test_tabungan_bunga_dicatat():
    t = Tabungan("Budi", 100000, bunga=5)
    t.tambah_bunga()
    assert t.saldo == pytest.approx(105000)
    assert t.riwayat[-1][0] == "bunga"
    assert t.riwayat[-1][1] == pytest.approx(5000)


def test_tabungan_maksimal_tiga_penarikan():
    t = Tabungan("Budi", 100000)
    t.tarik(1000)
    t.tarik(1000)
    t.tarik(1000)
    with pytest.raises(ValueError):
        t.tarik(1000)
    assert t.saldo == 97000


def test_tabungan_tetap_tidak_boleh_melebihi_saldo():
    t = Tabungan("Budi", 5000)
    with pytest.raises(ValueError):
        t.tarik(6000)


def test_giro_boleh_minus():
    g = Giro("Sari", 100000, batas_minus=200000)
    assert isinstance(g, RekeningBank)
    assert g.tarik(250000) == -150000
    assert g.saldo == -150000


def test_giro_tidak_boleh_melewati_batas():
    g = Giro("Sari", 100000, batas_minus=200000)
    g.tarik(250000)
    with pytest.raises(ValueError):
        g.tarik(100000)
    assert g.saldo == -150000


def test_giro_batas_default():
    g = Giro("Sari")
    assert g.tarik(500000) == -500000
    with pytest.raises(ValueError):
        g.tarik(1)


def test_giro_jumlah_tidak_valid():
    g = Giro("Sari", 100000)
    with pytest.raises(ValueError):
        g.tarik(0)


def test_giro_tarik_tercatat():
    g = Giro("Sari", 100000)
    g.tarik(150000)
    assert g.riwayat == [("tarik", 150000)]


def test_total_saldo_campuran():
    daftar = [RekeningBank("A", 100000), Tabungan("B", 50000), Giro("C", 0)]
    daftar[2].tarik(20000)
    assert total_saldo(daftar) == 130000


def test_total_saldo_kosong():
    assert total_saldo([]) == 0
