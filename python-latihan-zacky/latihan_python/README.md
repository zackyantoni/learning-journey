# Latihan Python Zacky — Level 3 sampai 10 + Proyek Akhir

Paket ini lanjutan Level 1 (struktur data) dan Level 2 (function) yang sudah kamu selesaikan.
Setiap level punya **tes otomatis**, jadi kamu bisa tahu sendiri jawabanmu benar atau belum,
tanpa perlu bertanya ke siapa pun.

## Isi folder

```
latihan_python/
├── README.md            ← file ini
├── SOAL.md              ← semua soal + petunjuk bertingkat
├── level03/  level03.py + test_level03.py   File & error handling
├── level04/  level04.py + test_level04.py   Class & encapsulation
├── level05/  level05.py + test_level05.py   Inheritance
├── level06/  level06.py + test_level06.py   Magic method
├── level07/  level07.py + test_level07.py   Comprehension, lambda, built-in
├── level08/  level08.py + test_level08.py   Decorator, generator, context manager
├── level09/  level09.py + test_level09.py   Stack, queue, linked list
├── level10/  level10.py + test_level10.py   Searching, sorting, rekursi
├── proyek/   perpustakaan.py + test_perpustakaan.py   Proyek akhir
└── kunci_jawaban/       ← JANGAN dibuka sebelum waktunya (baca aturan di bawah)
```

## Persiapan (sekali saja)

1. Buka folder `latihan_python` di VS Code (**File → Open Folder**).
2. Buka terminal di VS Code (**Ctrl + `**), lalu ketik:

   ```
   pip install pytest
   ```

   `pip install pytest` → memasang alat untuk menjalankan tes otomatis.

## Cara mengerjakan satu level

1. Baca soal level itu di `SOAL.md`.
2. Tulis jawabanmu di file `levelXX.py` (contoh: `level03/level03.py`).
   Kerangka fungsi/class sudah disiapkan, kamu tinggal mengisi isinya.
3. Jalankan tesnya di terminal:

   ```
   python -m pytest level03 -v
   ```

   - `python -m pytest` → menjalankan tes
   - `level03` → hanya tes di folder itu
   - `-v` → tampilkan hasil tiap tes satu per satu

4. Baca hasilnya:
   - `PASSED` (hijau) → bagian itu sudah benar
   - `FAILED` (merah) → baca pesan errornya. Biasanya tertulis **hasil yang diharapkan** dan **hasil dari kodemu**.
5. Ulangi sampai semua `PASSED`, baru lanjut ke level berikutnya.

Tips: mau tes satu soal saja? Tambahkan `-k` dan nama tesnya, contoh:
`python -m pytest level03 -v -k ke_angka`

## Aturan main (biar beneran jago)

1. **Tulis sendiri.** Jangan copy-paste dari internet atau AI.
2. **Mentok?** Buka petunjuk di `SOAL.md` satu per satu. Petunjuk 1 dulu, baru 2, baru 3.
3. **Tulis alurnya dulu pakai kata-kata** (seperti Flowgorithm) sebelum menulis kode.
4. **Kunci jawaban** baru boleh dibuka kalau:
   - semua tes level itu sudah `PASSED` (untuk membandingkan caramu dengan cara lain), atau
   - kamu sudah mentok lebih dari 1 hari walaupun sudah membuka semua petunjuk.
5. Setelah membuka kunci, **tutup lagi lalu tulis ulang dari nol** tanpa melihat.

## Progres

- [x] Level 1 — Struktur data
- [x] Level 2 — Function
- [ ] Level 3 — File & error handling
- [ ] Level 4 — Class & encapsulation
- [ ] Level 5 — Inheritance
- [ ] Level 6 — Magic method
- [ ] Level 7 — Comprehension, lambda, built-in
- [ ] Level 8 — Decorator, generator, context manager
- [ ] Level 9 — Stack, queue, linked list
- [ ] Level 10 — Searching, sorting, rekursi
- [ ] Proyek akhir — Sistem perpustakaan (upload ke GitHub!)
