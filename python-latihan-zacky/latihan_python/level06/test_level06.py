import pytest
from level06 import RekeningBank, Pecahan


def test_str():
    r = RekeningBank("Budi", 150000)
    assert str(r) == "Rekening Budi | Saldo: Rp150.000"


def test_str_jutaan():
    r = RekeningBank("Sari", 2500000)
    assert str(r) == "Rekening Sari | Saldo: Rp2.500.000"


def test_repr():
    r = RekeningBank("Budi", 150000)
    assert repr(r) == "RekeningBank('Budi', 150000)"


def test_eq():
    assert RekeningBank("Budi", 1000) == RekeningBank("Budi", 1000)
    assert RekeningBank("Budi", 1000) != RekeningBank("Budi", 2000)
    assert RekeningBank("Budi", 1000) != RekeningBank("Sari", 1000)


def test_lt_dan_sorted():
    a = RekeningBank("A", 300)
    b = RekeningBank("B", 100)
    c = RekeningBank("C", 200)
    assert b < a
    assert [r.nama for r in sorted([a, b, c])] == ["B", "C", "A"]


def test_len():
    r = RekeningBank("Budi", 100000)
    assert len(r) == 0
    r.setor(1000)
    r.tarik(500)
    assert len(r) == 2


def test_pecahan_str_dan_sederhana():
    assert str(Pecahan(1, 2)) == "1/2"
    assert str(Pecahan(2, 4)) == "1/2"
    assert str(Pecahan(6, 3)) == "2/1"


def test_pecahan_penyebut_nol():
    with pytest.raises(ValueError):
        Pecahan(1, 0)


def test_pecahan_eq():
    assert Pecahan(1, 2) == Pecahan(2, 4)
    assert Pecahan(1, 2) != Pecahan(1, 3)


def test_pecahan_tambah():
    hasil = Pecahan(1, 2) + Pecahan(1, 3)
    assert hasil == Pecahan(5, 6)
    assert str(hasil) == "5/6"


def test_pecahan_kali():
    assert Pecahan(2, 3) * Pecahan(3, 4) == Pecahan(1, 2)


def test_pecahan_tidak_mengubah_aslinya():
    a = Pecahan(1, 2)
    b = Pecahan(1, 3)
    a + b
    assert str(a) == "1/2"
    assert str(b) == "1/3"
