import pytest
from level03 import (ke_angka, bagi_aman, NilaiTidakValid, validasi_nilai,
                     tulis_catatan, baca_catatan, hitung_kata, simpan_nilai, muat_nilai)


def test_ke_angka_valid():
    assert ke_angka("12") == 12
    assert ke_angka(" 7 ") == 7
    assert ke_angka("-3") == -3


def test_ke_angka_tidak_valid():
    assert ke_angka("5") == 5
    assert ke_angka("abc") is None
    assert ke_angka("") is None
    assert ke_angka("1.5") is None


def test_bagi_aman():
    assert bagi_aman(10, 4) == 2.5
    assert bagi_aman(5, 0) is None


def test_nilai_tidak_valid_adalah_exception():
    assert issubclass(NilaiTidakValid, Exception)


def test_validasi_nilai_dalam_batas():
    assert validasi_nilai(0) == 0
    assert validasi_nilai(85) == 85
    assert validasi_nilai(100) == 100


def test_validasi_nilai_luar_batas():
    with pytest.raises(NilaiTidakValid):
        validasi_nilai(101)
    with pytest.raises(NilaiTidakValid):
        validasi_nilai(-1)


def test_catatan_ditambah_bukan_ditimpa(tmp_path):
    path = tmp_path / "catatan.txt"
    tulis_catatan(path, "belajar python")
    tulis_catatan(path, "kerjakan level 3")
    assert baca_catatan(path) == ["belajar python", "kerjakan level 3"]


def test_baca_catatan_file_tidak_ada(tmp_path):
    assert baca_catatan(tmp_path / "gaada.txt") == []


def test_hitung_kata(tmp_path):
    path = tmp_path / "teks.txt"
    path.write_text("Saya suka Python\npython itu seru", encoding="utf-8")
    assert hitung_kata(path) == {"saya": 1, "suka": 1, "python": 2, "itu": 1, "seru": 1}


def test_hitung_kata_file_tidak_ada(tmp_path):
    assert hitung_kata(tmp_path / "gaada.txt") == {}


def test_simpan_dan_muat_nilai(tmp_path):
    path = tmp_path / "nilai.json"
    data = {"Budi": [80, 90], "Sari": [75]}
    simpan_nilai(path, data)
    assert muat_nilai(path) == data


def test_muat_nilai_file_tidak_ada(tmp_path):
    assert muat_nilai(tmp_path / "gaada.json") == {}
