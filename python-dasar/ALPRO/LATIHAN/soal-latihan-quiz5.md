# Latihan Quiz 5 – Fungsi & Prosedur (ALPRO)

Disusun dari pola Quiz 4, Tugas 4 (retribusi air), latihan ongkir ekspedisi, dan studi kasus agen mie instan.
Kerjakan dulu sendiri. Kunci jawaban ada di file terpisah.

## Prediksi studi kasus Quiz 5

Quiz 4 sudah membahas **satu fungsi + satu prosedur** dengan rumus sederhana dan satu syarat (umur ke hari, kebutuhan air, suhu server, waktu unduh, nilai SIM). Materi kelas sesudahnya (Tugas 4, ongkir, agen mie) menambah **perulangan**. Jadi kemungkinan besar Quiz 5 menggabungkan fungsi dengan perulangan dan percabangan:

1. **Tarif bertingkat per kode** (paling mungkin). Contohnya PDAM, ekspedisi, parkir, rental, atau listrik: kode pelanggan × batas pemakaian, `hitung_biaya()` mengembalikan total, `tampilkan_...()` mencetak struk, ditambah loop "lanjut? (y/n)" dan validasi input.
2. **Kasir multi-item**. Contohnya agen mie: fungsi yang mengembalikan 2 nilai, total yang dijumlahkan di dalam loop, diskon jika jumlah lebih dari X, dan bonus bertingkat.
3. **Fungsi dengan loop di dalamnya**. Contohnya deret, jumlah bilangan genap atau prima, faktorial.
4. Konteks yang disukai dosen: kehidupan sehari-hari (kesehatan, SIM, belanja) dan IT/jaringan (server, unduhan, kuota).

Tetap pakai format soal dosen: nama fungsi/prosedur dan tipe parameternya biasanya sudah ditentukan (misalnya `Fungsi hitungX(Real a)` dan `Prosedur tampilkanY(String nama, ...)`). Ingat bedanya: **fungsi mengembalikan nilai (return)**, sedangkan **prosedur mencetak dan tidak mengembalikan nilai**, dan prosedur memanggil fungsinya.

---

## Soal 1 – Mudah (gaya Quiz 4)
Aplikasi kesehatan menghitung Indeks Massa Tubuh (BMI).
1. Buat **Fungsi** `hitungBMI(Real berat, Real tinggiCm)` yang mengembalikan BMI dengan rumus `BMI = berat / (tinggi dalam meter)²`.
2. Buat **Prosedur** `tampilkanStatusBMI(String nama, Real berat, Real tinggiCm)` yang memanggil `hitungBMI`, lalu mencetak nama, BMI (2 angka desimal), dan status:
   - BMI < 18.5 → "Kurus"
   - BMI < 25 → "Normal"
   - BMI < 30 → "Gemuk"
   - selain itu → "Obesitas"

## Soal 2 – Mudah (gaya Quiz 4)
Menghitung biaya listrik sebuah alat elektronik.
1. Buat **Fungsi** `hitungKWh(Integer watt, Integer jam, Integer hari)` yang mengembalikan `kWh = (watt × jam × hari) / 1000`.
2. Buat **Prosedur** `tampilkanTagihan(String namaAlat, Integer watt, Integer jam, Integer hari)` yang memanggil fungsi tadi, menghitung biaya (tarif Rp 1.500 per kWh), lalu mencetak nama alat, kWh, biaya, dan kategori: kWh ≤ 50 → "Hemat", selain itu → "Boros".

## Soal 3 – Sedang (gaya Tugas 4 / ongkir)
Warnet menyewakan komputer dengan 3 kode paket. Tarif per jam tergantung lama sewa:

| Kode | ≤ 2 jam | 3–5 jam | > 5 jam |
|---|---|---|---|
| R (Reguler) | 5.000 | 4.000 | 3.000 |
| V (VIP) | 8.000 | 7.000 | 6.000 |
| P (Premium/Gaming) | 15.000 | 12.000 | 10.000 |

1. Buat **Fungsi** `hitungBiaya(String kode, Integer jam)` yang mengembalikan total bayar (jam × tarif).
2. Buat **Prosedur** `tampilkanStruk(String kode, Integer jam, Integer total)` yang mencetak kode, lama sewa, tarif per jam, dan total.         
3. Program diulang untuk banyak pelanggan sampai operator mengetik "n". Kode harus divalidasi (hanya R/V/P) dan jam harus lebih dari 0.
4. Setelah selesai, tampilkan **jumlah pelanggan** dan **pendapatan total**.

## Soal 4 – Sedang (fungsi berisi perulangan)
1. Buat **Fungsi** `cekPrima(Integer n)` yang mengembalikan True jika n bilangan prima, dan False jika bukan.
2. Buat **Fungsi** `jumlahPrima(Integer batas)` yang memanggil `cekPrima` dan mengembalikan jumlah semua bilangan prima dari 1 sampai batas.
3. Buat **Prosedur** `tampilkanDeretPrima(Integer batas)` yang mencetak deret bilangan prima 1 sampai batas, lalu jumlahnya.

Contoh: batas 20 → `2 3 5 7 11 13 17 19`, Jumlah: 77

## Soal 5 – Sulit (gaya agen mie instan)
Agen pulsa menjual paket data dari 3 operator:

| Operator | Paket 10GB | Paket 25GB |
|---|---|---|
| Telkomsel | 50.000 | 100.000 |
| XL | 45.000 | 90.000 |
| Indosat | 40.000 | 85.000 |

- Input: nama pembeli, operator, jumlah paket 10GB, dan jumlah paket 25GB.
- Pembeli boleh membeli lebih dari 1 operator (ulangi selama menjawab "y").
- Diskon 10% jika total paket lebih dari 10.
- Bonus "Voucher 5GB" jika total bayar lebih dari 500.000, atau "Stiker" jika lebih dari 250.000.

Buat minimal fungsi `hargaPaket(operator)` yang mengembalikan 2 harga, `hitungSubtotal(...)`, `hitungDiskon(totalHarga, totalPaket)`, dan prosedur `cekBonus(totalBayar)`. Validasi input operator dan jawaban y/n.

## Soal 6 – Tantangan (jaga-jaga kalau list/array ikut masuk)
1. Input jumlah mahasiswa, lalu nama dan nilai masing-masing. Simpan ke dalam list.
2. Buat **Fungsi** `hitungRataRata(daftarNilai)` dan `cariTertinggi(daftarNilai)` tanpa memakai `sum()` atau `max()`, cukup dengan perulangan.
3. Buat **Fungsi** `nilaiHuruf(nilai)`: ≥85 A, ≥70 B, ≥55 C, selain itu D.
4. Buat **Prosedur** `tampilkanRekap(daftarNama, daftarNilai)` yang mencetak setiap mahasiswa beserta nilai huruf, rata-rata kelas, dan nilai tertinggi.

---
**Tips saat quiz:** tulis fungsinya dulu, baru program utama. Perhatikan kapan memakai `return` dan kapan memakai `print`. Pastikan setiap cabang `if` mengisi variabel yang sama (misalnya `tarif`) supaya tidak muncul error "variable not defined". Jangan lupa baris "minta input lagi" di dalam loop validasi.
