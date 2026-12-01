# SOAL LATIHAN PYTHON — Level 3 sampai 10 + Proyek Akhir

Cara pakai: kerjakan berurutan. Setiap level ditulis di `levelXX/levelXX.py`,
lalu dicek dengan `python -m pytest levelXX -v`. Petunjuk dibuka satu per satu hanya kalau mentok.

---

## LEVEL 3 — File dan Error Handling

**Tujuan:** program tidak boleh crash karena input salah atau file yang tidak ada.

### 3.1 `ke_angka(teks)`
Ubah teks menjadi bilangan bulat. Kalau gagal, kembalikan `None` (jangan error).
```
ke_angka("12")    → 12
ke_angka(" 7 ")   → 7
ke_angka("abc")   → None
ke_angka("")      → None
```

### 3.2 `bagi_aman(a, b)`
Kembalikan `a / b`. Kalau `b` nol, kembalikan `None`.
```
bagi_aman(10, 4) → 2.5
bagi_aman(5, 0)  → None
```

### 3.3 Exception buatan sendiri: `NilaiTidakValid`
Buat class `NilaiTidakValid` (turunan `Exception`), lalu fungsi `validasi_nilai(n)`:
- kalau `n` di antara 0 sampai 100 (termasuk 0 dan 100), kembalikan `n`
- kalau di luar itu, `raise NilaiTidakValid(...)`

### 3.4 Catatan harian di file
- `tulis_catatan(path, teks)` → **menambahkan** satu baris `teks` ke akhir file (bukan menimpa).
- `baca_catatan(path)` → kembalikan list baris **tanpa** `"\n"`. Kalau file belum ada, kembalikan `[]`.
```
tulis_catatan("c.txt", "belajar python")
tulis_catatan("c.txt", "kerjakan level 3")
baca_catatan("c.txt")      → ["belajar python", "kerjakan level 3"]
baca_catatan("gaada.txt")  → []
```

### 3.5 `hitung_kata(path)`
Hitung berapa kali tiap kata muncul di file. Semua kata dijadikan huruf kecil.
Kalau file tidak ada, kembalikan `{}`.
```
isi file: "Saya suka Python\npython itu seru"
hitung_kata(...) → {"saya": 1, "suka": 1, "python": 2, "itu": 1, "seru": 1}
```

### 3.6 Simpan data nilai ke JSON (upgrade Level 1!)
- `simpan_nilai(path, data)` → simpan dictionary seperti `{"Budi": [80, 90]}` ke file JSON.
- `muat_nilai(path)` → baca kembali jadi dictionary. File tidak ada → `{}`.

<details><summary>Petunjuk 1</summary>

`try: ... except ValueError: ...` untuk `int()` yang gagal. `except ZeroDivisionError` untuk pembagian nol.
File yang tidak ada memunculkan `FileNotFoundError`.
</details>

<details><summary>Petunjuk 2</summary>

Mode file: `"r"` baca, `"w"` tulis (menimpa), `"a"` tambah di akhir. Selalu pakai `with open(...) as f:`.
`.strip()` membuang spasi dan `"\n"` di ujung teks. `.split()` memecah teks jadi kata.
</details>

<details><summary>Petunjuk 3</summary>

JSON: `import json`, lalu `json.dump(data, f)` untuk menyimpan dan `json.load(f)` untuk membaca.
Exception buatan: `class NilaiTidakValid(Exception): pass`, lalu `raise NilaiTidakValid("pesan")`.
</details>

**Program bonus (tidak dites):** gabungkan program nilai Level 1 dengan `simpan_nilai` dan `muat_nilai`,
sehingga data siswa tidak hilang saat program ditutup.

---

## LEVEL 4 — Class dan Encapsulation

**Tujuan:** membuat class yang datanya terlindungi dan hanya bisa diubah lewat method.

Buat class `RekeningBank(nama, saldo_awal=0)`:

| Bagian | Aturan |
|---|---|
| `nama` | attribute biasa (public) |
| `saldo` | **property hanya-baca**: bisa dibaca `r.saldo`, tapi `r.saldo = 999` harus error |
| `saldo_awal` negatif | `raise ValueError` |
| `setor(jumlah)` | tambah saldo, kembalikan saldo baru. `jumlah <= 0` → `ValueError` |
| `tarik(jumlah)` | kurangi saldo, kembalikan saldo baru. `jumlah <= 0` atau melebihi saldo → `ValueError` |
| `transfer(tujuan, jumlah)` | tarik dari rekening ini, setor ke rekening `tujuan` |
| `riwayat` | property, list tuple seperti `[("setor", 50000), ("tarik", 20000)]`. Harus berupa **salinan**: kalau list hasilnya diubah dari luar, riwayat asli tidak ikut berubah |
| `jumlah_rekening` | **class variable**, bertambah 1 setiap rekening baru dibuat |

Simpan saldo di attribute private `self.__saldo`.

```
budi = RekeningBank("Budi", 100000)
budi.setor(50000)        → 150000
budi.tarik(30000)        → 120000
budi.saldo               → 120000
budi.riwayat             → [("setor", 50000), ("tarik", 30000)]
budi.saldo = 1           → AttributeError
budi.tarik(999999)       → ValueError
```

<details><summary>Petunjuk 1</summary>

Property hanya-baca = pakai `@property` **tanpa** membuat `@saldo.setter`. Python otomatis
memunculkan `AttributeError` kalau ada yang mencoba mengisi nilainya.
</details>

<details><summary>Petunjuk 2</summary>

Class variable ditulis di dalam class tapi di luar method, lalu diubah lewat nama class:
`RekeningBank.jumlah_rekening += 1` di dalam `__init__`.
</details>

<details><summary>Petunjuk 3</summary>

Salinan list: `return list(self.__riwayat)` atau `return self.__riwayat.copy()`.
`transfer` cukup memanggil method yang sudah ada: `self.tarik(jumlah)` lalu `tujuan.setor(jumlah)`.
</details>

---

## LEVEL 5 — Inheritance

**Tujuan:** membuat class turunan yang memakai ulang dan mengubah perilaku class induk.

**Langkah 0:** salin class `RekeningBank` dari Level 4 ke `level05.py`.

### 5.1 `Tabungan(nama, saldo_awal=0, bunga=2.0)`
- Turunan `RekeningBank`. Pakai `super().__init__(...)`.
- `tambah_bunga()` → saldo bertambah `saldo * bunga / 100`, dicatat di riwayat sebagai `("bunga", jumlah)`, kembalikan saldo baru.
- **Override** `tarik`: maksimal **3 kali** penarikan. Penarikan ke-4 → `ValueError`.

### 5.2 `Giro(nama, saldo_awal=0, batas_minus=500000)`
- Turunan `RekeningBank`.
- **Override** `tarik`: saldo boleh minus sampai `-batas_minus`. Lebih dari itu → `ValueError`.
  `jumlah <= 0` tetap `ValueError`.

### 5.3 `total_saldo(daftar_rekening)`
Fungsi biasa (bukan method) yang menjumlahkan saldo semua rekening di list, apa pun jenisnya.

```
g = Giro("Sari", 100000, batas_minus=200000)
g.tarik(250000)   → -150000
g.tarik(100000)   → ValueError (akan jadi -250000, melewati batas)
```

**Masalah yang akan kamu temui (sengaja):** `Giro` perlu mengubah saldo secara langsung,
tapi `self.__saldo` di class induk tidak bisa diakses dari class turunan.
Coba dulu, baca errornya, lalu cari tahu kenapa. Petunjuk 3 menjelaskan solusinya.

**Pertanyaan (tidak dites, jawab di komentar):** jalankan `print(Giro.__mro__)`. Jelaskan urutannya dengan kata-katamu.

<details><summary>Petunjuk 1</summary>

Override = tulis ulang method dengan nama yang sama di class turunan. Untuk memakai versi induk,
panggil `super().tarik(jumlah)`.
</details>

<details><summary>Petunjuk 2</summary>

`Tabungan` cukup punya penghitung penarikan sendiri (misal `self._jumlah_tarik`). Cek penghitungnya
dulu, baru panggil `super().tarik(jumlah)`.
</details>

<details><summary>Petunjuk 3</summary>

Ingat name mangling: `self.__saldo` di dalam class `RekeningBank` disimpan sebagai `_RekeningBank__saldo`.
Kalau ditulis di dalam `Giro`, Python mencarinya sebagai `_Giro__saldo` (beda nama!).
Solusi umum: ubah jadi **protected** `self._saldo` (satu underscore) di class induk, supaya class turunan
boleh memakainya. Ini alasan nyata kenapa ada konvensi protected.
</details>

---

## LEVEL 6 — Magic Method

### 6.1 Poles `RekeningBank` (salin dari Level 5 ke `level06.py`)

| Method | Hasil |
|---|---|
| `__str__` | `print(budi)` → `Rekening Budi | Saldo: Rp150.000` (pakai titik pemisah ribuan) |
| `__repr__` | `repr(budi)` → `RekeningBank('Budi', 150000)` |
| `__eq__` | dua rekening sama kalau `nama` dan `saldo` sama |
| `__lt__` | dibandingkan berdasarkan saldo, sehingga `sorted(daftar_rekening)` urut dari saldo terkecil |
| `__len__` | `len(budi)` → jumlah transaksi di riwayat |

### 6.2 Class `Pecahan(pembilang, penyebut)`
- Penyebut 0 → `ValueError`.
- Otomatis disederhanakan: `Pecahan(2, 4)` disimpan sebagai 1/2.
- `str(Pecahan(1, 2))` → `"1/2"`
- `Pecahan(1, 2) + Pecahan(1, 3)` → `Pecahan(5, 6)`
- `Pecahan(2, 3) * Pecahan(3, 4)` → `Pecahan(1, 2)`
- `Pecahan(1, 2) == Pecahan(2, 4)` → `True`

<details><summary>Petunjuk 1</summary>

Format ribuan: `f"{150000:,}"` menghasilkan `"150,000"`. Tinggal ganti koma jadi titik dengan `.replace(",", ".")`.
</details>

<details><summary>Petunjuk 2</summary>

`__eq__(self, other)` dan `__lt__(self, other)` mengembalikan `True`/`False`.
`__add__(self, other)` harus mengembalikan **Pecahan baru**, bukan mengubah `self`.
</details>

<details><summary>Petunjuk 3</summary>

Menyederhanakan pecahan: bagi pembilang dan penyebut dengan FPB-nya. `import math` lalu `math.gcd(a, b)`.
Rumus: a/b + c/d = (a·d + c·b) / (b·d), dan a/b × c/d = (a·c) / (b·d).
</details>

---

## LEVEL 7 — Comprehension, Lambda, dan Built-in

Aturan: usahakan tiap fungsi selesai dalam 1–3 baris.

| Fungsi | Contoh |
|---|---|
| `kuadrat_genap(n)` | kuadrat bilangan genap dari 1 sampai n. `kuadrat_genap(6)` → `[4, 16, 36]` |
| `siswa_lulus(nilai, batas=75)` | nama siswa yang rata-ratanya ≥ batas, urut abjad. `nilai` bentuknya seperti Level 1: `{"Budi": [80, 90]}` |
| `urutkan_siswa(daftar, terbalik=False)` | `daftar` = list dict `{"nama": ..., "nilai": ...}`. Urutkan berdasarkan nilai, kalau nilai sama berdasarkan nama |
| `frekuensi_huruf(teks)` | hitung tiap huruf (huruf kecil semua, abaikan spasi/angka/tanda baca). `"Aa b!"` → `{"a": 2, "b": 1}` |
| `kelompokkan(kata_list)` | kelompokkan kata berdasarkan huruf pertamanya (huruf kecil). `["apel", "Anggur", "jeruk"]` → `{"a": ["apel", "Anggur"], "j": ["jeruk"]}` |
| `gabung_stok(a, b)` | gabungkan dua dict stok, jumlahkan kalau barangnya sama. Dict asli tidak boleh berubah |

<details><summary>Petunjuk 1</summary>

List comprehension: `[x * x for x in range(1, n + 1) if x % 2 == 0]`.
Dict comprehension: `{k: v for k, v in data.items() if ...}`.
</details>

<details><summary>Petunjuk 2</summary>

`sorted(daftar, key=lambda s: (s["nilai"], s["nama"]), reverse=terbalik)`. Kunci berupa tuple
artinya "urutkan pakai yang pertama, kalau sama pakai yang kedua".
</details>

<details><summary>Petunjuk 3</summary>

`huruf.isalpha()` mengecek apakah karakter adalah huruf. `dict.get(k, 0)` mengambil nilai, atau 0 kalau
belum ada. `dict(a)` membuat salinan dict.
</details>

---

## LEVEL 8 — Decorator, Generator, Context Manager

### 8.1 Decorator `hitung_panggilan`
Setiap kali fungsi yang dihias dipanggil, penghitung `.jumlah` bertambah. Nama fungsi asli harus tetap terjaga.
```
@hitung_panggilan
def sapa(nama):
    return "Halo " + nama

sapa("A"); sapa("B")
sapa.jumlah      → 2
sapa.__name__    → "sapa"
```

### 8.2 Decorator dengan parameter `ulangi(n)`
Fungsi dijalankan `n` kali, hasilnya dikembalikan sebagai list.
```
@ulangi(3)
def lempar():
    return "dadu"

lempar() → ["dadu", "dadu", "dadu"]
```

### 8.3 Generator `fibonacci(n)` dan `prima_sampai(batas)`
- `list(fibonacci(7))` → `[0, 1, 1, 2, 3, 5, 8]`
- `list(prima_sampai(20))` → `[2, 3, 5, 7, 11, 13, 17, 19]`
Wajib pakai `yield`, bukan membuat list lalu `return`.

### 8.4 Context manager `CatatWaktu`
```
with CatatWaktu() as t:
    sum(range(1000000))
print(t.durasi)   → lama eksekusi dalam detik (float)
```

<details><summary>Petunjuk 1</summary>

Decorator = fungsi yang menerima fungsi dan mengembalikan fungsi baru (`wrapper`).
`from functools import wraps` lalu `@wraps(func)` di atas `wrapper` menjaga `__name__`.
Penghitung bisa disimpan sebagai attribute: `wrapper.jumlah = 0`.
</details>

<details><summary>Petunjuk 2</summary>

Decorator berparameter = tiga lapis fungsi: `ulangi(n)` → `decorator(func)` → `wrapper(*args, **kwargs)`.
</details>

<details><summary>Petunjuk 3</summary>

Context manager = class dengan `__enter__` (return `self`) dan `__exit__(self, exc_type, exc, tb)`.
Pakai `import time` dan `time.perf_counter()` di keduanya, lalu hitung selisihnya.
</details>

---

## LEVEL 9 — Stack, Queue, Linked List

**Aturan:** jangan pakai `collections.deque`. Bangun sendiri.

### 9.1 `Stack`
`push(x)`, `pop()`, `peek()`, `is_empty()`, `len(stack)`. `pop`/`peek` saat kosong → `IndexError`.

### 9.2 `Queue`
`enqueue(x)`, `dequeue()`, `is_empty()`, `len(queue)`. `dequeue` saat kosong → `IndexError`.

### 9.3 `cek_kurung(teks)`
Pakai `Stack` buatanmu. Kembalikan `True` kalau semua kurung `()`, `[]`, `{}` berpasangan dengan benar.
```
cek_kurung("(a + b) * [c]")  → True
cek_kurung("{[()]}")          → True
cek_kurung("(]")              → False
cek_kurung("((")              → False
```

### 9.4 `LinkedList`
Buat class `Node` (punya `nilai` dan `berikut`) dan `LinkedList` dengan:
`tambah_depan(x)`, `tambah_belakang(x)`, `cari(x)` → bool, `hapus(x)` → bool (hapus kemunculan pertama),
`ke_list()` → list Python, `len(ll)`.

<details><summary>Petunjuk 1</summary>

Stack paling mudah dibangun di atas list: `append` untuk push dan `pop()` untuk pop (ambil dari belakang).
</details>

<details><summary>Petunjuk 2</summary>

Cek kurung: kurung buka → push. Kurung tutup → stack harus tidak kosong dan `pop()` harus pasangannya.
Di akhir, stack harus kosong. Simpan pasangan di dict: `{")": "(", "]": "[", "}": "{"}`.
</details>

<details><summary>Petunjuk 3</summary>

Linked list: simpan `self.kepala` (node pertama). Untuk berjalan:
`node = self.kepala` lalu `while node is not None: ... node = node.berikut`.
Menghapus = membuat node sebelumnya menunjuk ke `node.berikut`. Hati-hati kalau yang dihapus adalah kepala.
</details>

---

## LEVEL 10 — Searching, Sorting, Rekursi

**Aturan:** jangan pakai `sorted()`, `.sort()`, `.index()`, atau `in` untuk mencari. Tesnya akan mendeteksi `sorted()`.

| Fungsi | Keterangan |
|---|---|
| `cari_linear(data, target)` | index pertama `target`, atau `-1` |
| `cari_biner(data, target)` | `data` sudah urut. Index `target`, atau `-1`. Wajib binary search |
| `bubble_sort(data)` | kembalikan list **baru** yang urut. List asli tidak berubah |
| `selection_sort(data)` | sama, dengan algoritma selection sort |
| `faktorial(n)` | rekursif. `n < 0` → `ValueError` |
| `pangkat(a, b)` | rekursif, `b ≥ 0`. `pangkat(2, 10)` → `1024` |
| `fibonacci_memo(n)` | rekursif dengan memo (dict). `fibonacci_memo(80)` harus selesai seketika |

<details><summary>Petunjuk 1</summary>

Binary search: simpan `kiri` dan `kanan`. Ambil `tengah = (kiri + kanan) // 2`, bandingkan,
lalu buang separuh yang tidak mungkin berisi target. Ulangi selama `kiri <= kanan`.
</details>

<details><summary>Petunjuk 2</summary>

Bubble sort: ulangi melewati list, tukar dua elemen bersebelahan kalau urutannya salah.
Selection sort: untuk tiap posisi i, cari elemen terkecil di sisa list lalu tukar ke posisi i.
Salin dulu: `hasil = list(data)`.
</details>

<details><summary>Petunjuk 3</summary>

Rekursi selalu butuh **kasus dasar** (kapan berhenti) dan **langkah rekursif** (memanggil diri sendiri
dengan masalah yang lebih kecil). Memo: `def fibonacci_memo(n, memo=None)`, buat dict kalau `None`,
cek dict sebelum menghitung, simpan hasil sebelum `return`.
</details>

---

## PROYEK AKHIR — Sistem Perpustakaan

Gabungan semua level. Tulis di `proyek/perpustakaan.py`.

### Class yang dites

**`Buku(isbn, judul, penulis, tahun)`** — attribute dengan nama yang sama, plus `tersedia` (awalnya `True`).

**`Anggota(id_anggota, nama)`** — attribute dengan nama yang sama, plus `pinjaman` (list ISBN, awalnya kosong).
Maksimal meminjam **3 buku**.

**`Perpustakaan()`**

| Method | Aturan |
|---|---|
| `tambah_buku(buku)` | ISBN sudah ada → `ValueError` |
| `tambah_anggota(anggota)` | ID sudah ada → `ValueError` |
| `cari_buku(kata)` | list Buku yang judul **atau** penulisnya mengandung `kata` (tidak peduli huruf besar/kecil) |
| `pinjam(id_anggota, isbn)` | anggota/buku tidak ada → `KeyError`. Buku sedang dipinjam atau anggota sudah 3 buku → `ValueError` |
| `kembalikan(id_anggota, isbn)` | anggota tidak meminjam buku itu → `ValueError` |
| `buku_tersedia()` | list Buku yang `tersedia` |
| `simpan(path)` | simpan semua buku dan anggota (termasuk status pinjaman) ke JSON |
| `Perpustakaan.muat(path)` | **classmethod**, membaca JSON dan mengembalikan objek Perpustakaan baru |

### Bagian yang tidak dites (tapi wajib, ini yang jadi portofolio)
Buat `proyek/main.py` berisi menu di terminal:
```
=== PERPUSTAKAAN ===
1. Tambah buku      4. Pinjam buku
2. Tambah anggota   5. Kembalikan buku
3. Cari buku        6. Lihat buku tersedia
0. Simpan & keluar
```
- Data dimuat dari `data.json` saat program dibuka dan disimpan saat keluar.
- Semua input salah ditangani dengan `try-except`, program **tidak boleh crash**.

### Setelah selesai
1. Buat repository baru di GitHub bernama `sistem-perpustakaan-python`.
2. Upload folder `proyek` beserta `README.md` yang menjelaskan fitur dan cara menjalankannya.
3. Tulis link repository-nya di CV kamu.
