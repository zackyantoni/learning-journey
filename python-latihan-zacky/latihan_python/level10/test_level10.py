import builtins
import time
import pytest
import level10
from level10 import (cari_linear, cari_biner, bubble_sort, selection_sort,
                     faktorial, pangkat, fibonacci_memo)


@pytest.fixture
def larang_sorted(monkeypatch):
    def dilarang(*a, **k):
        raise AssertionError("sorted() tidak boleh dipakai di level ini")
    monkeypatch.setattr(builtins, "sorted", dilarang)


def test_cari_linear():
    data = [5, 3, 8, 3]
    assert cari_linear(data, 3) == 1
    assert cari_linear(data, 8) == 2
    assert cari_linear(data, 9) == -1
    assert cari_linear([], 1) == -1


def test_cari_biner():
    data = [1, 3, 5, 7, 9, 11]
    for i, x in enumerate(data):
        assert cari_biner(data, x) == i
    assert cari_biner(data, 4) == -1
    assert cari_biner([], 4) == -1


def test_cari_biner_benar_benar_biner():
    data = list(range(0, 2_000_000, 2))
    langkah = 0

    class Hitung(list):
        def __getitem__(self, i):
            nonlocal langkah
            langkah += 1
            return super().__getitem__(i)

    d = Hitung(data)
    assert cari_biner(d, 1_999_998) == len(data) - 1
    assert langkah < 100, "terlalu banyak langkah, belum binary search"


@pytest.mark.parametrize("fungsi", [bubble_sort, selection_sort])
def test_sort(fungsi, larang_sorted):
    data = [5, 2, 9, 1, 5, 6]
    hasil = fungsi(data)
    assert hasil == [1, 2, 5, 5, 6, 9]
    assert data == [5, 2, 9, 1, 5, 6], "list asli tidak boleh berubah"
    assert fungsi([]) == []
    assert fungsi([1]) == [1]


def test_faktorial():
    assert faktorial(0) == 1
    assert faktorial(5) == 120
    with pytest.raises(ValueError):
        faktorial(-1)


def test_pangkat():
    assert pangkat(2, 10) == 1024
    assert pangkat(5, 0) == 1
    assert pangkat(3, 3) == 27


def test_fibonacci_memo_cepat():
    assert fibonacci_memo(0) == 0
    assert fibonacci_memo(1) == 1
    assert fibonacci_memo(10) == 55
    mulai = time.perf_counter()
    assert fibonacci_memo(80) == 23416728348467685
    assert time.perf_counter() - mulai < 1, "terlalu lambat, memo belum bekerja"
