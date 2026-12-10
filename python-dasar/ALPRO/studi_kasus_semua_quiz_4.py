def konversi(umur_tahun):
    umur_hari = umur_tahun * 365
    return umur_hari


def sapa(nama, umur_tahun):
    hasil = konversi(umur_tahun)
    print(f"\nHallo {nama}, Anda sudah hidup sekitar {hasil} hari.\n")


def hitung_air(bb):
    butuh_air = bb * 30
    return butuh_air


def saran_air(nama, bb):
    hasil = hitung_air(bb)
    print(f"Hallo {nama}, Target Minum Anda hari ini adalah {hasil} ml.\n")


def konversi_fahrenheit(c):
    f = (c*1.8) + 32
    return f


def cek_status(nama_rak, c):
    f = konversi_fahrenheit(c)
    if f > 80.0:
        kategori = "PERINGATAN: (Suhu Ruang Server Terlalu Panas!)"
    elif f <= 80.0:
        kategori = "AMAN (Suhu Ruang Server Normal)"
    else:
        pass
    print(f"Nama Rak Server: {nama_rak}")
    print(f"Suhu dalam fahrenheit: {f} f")
    print(f"Status: {kategori}\n")


def waktu_unduh(mb, mbps):
    waktu = (mb*8)/mbps
    return waktu


def analisis_unduh(nama_file, mb, mbps):
    waktu = waktu_unduh(mb, mbps)
    if waktu <= 60:
        kategori = ("Unduhan Cepat (Kurang dari 1 menit)")
    else:
        kategori = ("Unduhan Memakan Waktu Lebih dari 1 menit")
    print(f"Nama file: {nama_file}")
    print(f"Ukuran File: {mb}, Kecepatan Unduh: {mbps}")
    print(f"Estimasi Waktu: {waktu:.2f} detik")
    print(f"Status: {kategori}\n")


def hitung_nilai_ujian(benar):
    nilai = (benar/30) * 100
    return nilai


def cek_lulus_sim(nama, benar):
    nilai = hitung_nilai_ujian(benar)
    if nilai >= 70:
        kategori = "LULUS"
    else:
        kategori = "TIDAK LULUS )Silahkan Mengulang"
    print(f"Nama Peserta: {nama}")
    print(f"Jumlah Jawaban benar dari 30 soal: {benar}")
    print(f"Nilai Ujian: {nilai}")
    print(f"Status: {kategori}")


print("=" * 50)
nama = input("Masukkan Nama: ")
umur_tahun = int(input("Masukkan Umur: "))
bb = int(input("Masukkan berat badan: "))
nama_rak = input("Nama Rak server: ")
c = float(input("Suhu dalam Celcius: "))
nama_file = input("Nama File: ")
mb = float(input("Ukuran File (Mb): "))
mbps = float(input("Kecepatan Internet (Mbps): "))
benar = int(input("Jumlah Jawaban yang benar  dari (30) soal: "))

print("=" * 50)
sapa(nama, umur_tahun)
saran_air(nama, bb)
cek_status(nama_rak, c)
analisis_unduh(nama_file, mb, mbps)
cek_lulus_sim(nama, benar)
