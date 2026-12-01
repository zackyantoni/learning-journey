import inspect
from level08 import hitung_panggilan, ulangi, fibonacci, prima_sampai, CatatWaktu


def test_hitung_panggilan():
    @hitung_panggilan
    def sapa(nama):
        return "Halo " + nama

    assert sapa.jumlah == 0
    assert sapa("A") == "Halo A"
    sapa("B")
    assert sapa.jumlah == 2


def test_hitung_panggilan_jaga_nama():
    @hitung_panggilan
    def sapa(nama):
        return nama

    assert sapa.__name__ == "sapa"


def test_hitung_panggilan_terpisah_tiap_fungsi():
    @hitung_panggilan
    def a():
        pass

    @hitung_panggilan
    def b():
        pass

    a(); a(); b()
    assert a.jumlah == 2
    assert b.jumlah == 1


def test_ulangi():
    @ulangi(3)
    def lempar():
        return "dadu"

    assert lempar() == ["dadu", "dadu", "dadu"]


def test_ulangi_dengan_argumen():
    @ulangi(2)
    def tambah(a, b=1):
        return a + b

    assert tambah(5, b=2) == [7, 7]


def test_fibonacci_generator():
    assert inspect.isgeneratorfunction(fibonacci), "fibonacci wajib memakai yield"
    assert list(fibonacci(7)) == [0, 1, 1, 2, 3, 5, 8]
    assert list(fibonacci(0)) == []
    assert list(fibonacci(1)) == [0]


def test_prima_generator():
    assert inspect.isgeneratorfunction(prima_sampai), "prima_sampai wajib memakai yield"
    assert list(prima_sampai(20)) == [2, 3, 5, 7, 11, 13, 17, 19]
    assert list(prima_sampai(1)) == []
    assert list(prima_sampai(2)) == [2]


def test_catat_waktu():
    with CatatWaktu() as t:
        sum(range(100000))
    assert isinstance(t.durasi, float)
    assert t.durasi >= 0
