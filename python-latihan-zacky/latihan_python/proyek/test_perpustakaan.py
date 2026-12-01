import pytest
from perpustakaan import Buku, Anggota, Perpustakaan


@pytest.fixture
def perpus():
    p = Perpustakaan()
    p.tambah_buku(Buku("111", "Laskar Pelangi", "Andrea Hirata", 2005))
    p.tambah_buku(Buku("222", "Bumi Manusia", "Pramoedya", 1980))
    p.tambah_buku(Buku("333", "Belajar Python", "Budi", 2024))
    p.tambah_buku(Buku("444", "Python Lanjut", "Sari", 2025))
    p.tambah_anggota(Anggota("A1", "Zacky"))
    p.tambah_anggota(Anggota("A2", "Dimas"))
    return p


def test_buku_dan_anggota_baru():
    b = Buku("111", "Laskar Pelangi", "Andrea Hirata", 2005)
    assert (b.isbn, b.judul, b.penulis, b.tahun, b.tersedia) == ("111", "Laskar Pelangi", "Andrea Hirata", 2005, True)
    a = Anggota("A1", "Zacky")
    assert (a.id_anggota, a.nama, a.pinjaman) == ("A1", "Zacky", [])


def test_isbn_dan_id_duplikat(perpus):
    with pytest.raises(ValueError):
        perpus.tambah_buku(Buku("111", "Lain", "X", 2000))
    with pytest.raises(ValueError):
        perpus.tambah_anggota(Anggota("A1", "Lain"))


def test_cari_buku(perpus):
    judul = sorted(b.judul for b in perpus.cari_buku("python"))
    assert judul == ["Belajar Python", "Python Lanjut"]
    assert [b.isbn for b in perpus.cari_buku("andrea")] == ["111"]
    assert perpus.cari_buku("tidak ada") == []


def test_pinjam_dan_kembalikan(perpus):
    perpus.pinjam("A1", "111")
    assert "111" not in [b.isbn for b in perpus.buku_tersedia()]
    perpus.kembalikan("A1", "111")
    assert "111" in [b.isbn for b in perpus.buku_tersedia()]


def test_pinjam_buku_sedang_dipinjam(perpus):
    perpus.pinjam("A1", "111")
    with pytest.raises(ValueError):
        perpus.pinjam("A2", "111")


def test_pinjam_tidak_ditemukan(perpus):
    with pytest.raises(KeyError):
        perpus.pinjam("ZZ", "111")
    with pytest.raises(KeyError):
        perpus.pinjam("A1", "999")


def test_maksimal_tiga_buku(perpus):
    perpus.pinjam("A1", "111")
    perpus.pinjam("A1", "222")
    perpus.pinjam("A1", "333")
    with pytest.raises(ValueError):
        perpus.pinjam("A1", "444")
    assert "444" in [b.isbn for b in perpus.buku_tersedia()]


def test_kembalikan_yang_tidak_dipinjam(perpus):
    with pytest.raises(ValueError):
        perpus.kembalikan("A1", "111")
    perpus.pinjam("A2", "111")
    with pytest.raises(ValueError):
        perpus.kembalikan("A1", "111")


def test_simpan_dan_muat(perpus, tmp_path):
    path = tmp_path / "data.json"
    perpus.pinjam("A1", "222")
    perpus.simpan(path)

    baru = Perpustakaan.muat(path)
    assert isinstance(baru, Perpustakaan)
    assert sorted(b.isbn for b in baru.buku_tersedia()) == ["111", "333", "444"]
    with pytest.raises(ValueError):
        baru.pinjam("A2", "222")
    baru.kembalikan("A1", "222")
    assert len(baru.buku_tersedia()) == 4
