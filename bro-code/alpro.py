LINE = "=" * 45


def baca_angka(prompt, awal, akhir, tipe=float):
    """Minta input sampai valid (angka dan berada di rentang awal..akhir)."""
    while True:
        try:
            nilai = tipe(input(prompt))
        except ValueError:                      # input bukan angka
            print("Input harus berupa angka!")
            continue
        if awal <= nilai <= akhir:
            return nilai
        print(f"Pilihan/nilai tidak valid! Masukkan angka {awal} sampai {akhir}.")


lanjut = "Y"
while lanjut in ("Y", "y"):
    terpilih = 0                                # 0 = belum ada keputusan

    print(LINE)
    print("PROGRAM PENJURUSAN SISWA SMA")
    print(LINE)
    print("SYARAT NILAI MINIMAL :")
    print("   IPA    : Matematika 80, Biologi 78, Fisika 78, Kimia 78")
    print("   IPS    : Matematika 80, Geografi 78, Ekonomi 80, Sosiologi 78")
    print("   Bahasa : Matematika 75, B. Indonesia 80, B. Inggris 78, B. Lain 75")
    print(LINE)

    # ---------- input data siswa ----------
    nama = input("Nama siswa : ")
    print("Pilih minat jurusan :")
    print("   1. IPA")
    print("   2. IPS")
    print("   3. Bahasa")
    minat = baca_angka("Nomor minat : ", 1, 3, int)

    if minat == 1:
        nama_minat = "IPA"
    elif minat == 2:
        nama_minat = "IPS"
    else:
        nama_minat = "Bahasa"

    print("Masukkan 10 nilai siswa (0 - 100) :")
    mtk   = baca_angka("   Matematika   : ", 0, 100)
    bio   = baca_angka("   Biologi      : ", 0, 100)
    fis   = baca_angka("   Fisika       : ", 0, 100)
    kim   = baca_angka("   Kimia        : ", 0, 100)
    geo   = baca_angka("   Geografi     : ", 0, 100)
    eko   = baca_angka("   Ekonomi      : ", 0, 100)
    sos   = baca_angka("   Sosiologi    : ", 0, 100)
    bind  = baca_angka("   B. Indonesia : ", 0, 100)
    bing  = baca_angka("   B. Inggris   : ", 0, 100)
    blain = baca_angka("   B. Lain      : ", 0, 100)

    # ---------- cek syarat tiap jurusan ----------
    if mtk >= 80 and bio >= 78 and fis >= 78 and kim >= 78:
        ok_ipa, st_ipa = 1, "Terpenuhi"
    else:
        ok_ipa, st_ipa = 0, "Tidak terpenuhi"

    if mtk >= 80 and geo >= 78 and eko >= 80 and sos >= 78:
        ok_ips, st_ips = 1, "Terpenuhi"
    else:
        ok_ips, st_ips = 0, "Tidak terpenuhi"

    if mtk >= 75 and bind >= 80 and bing >= 78 and blain >= 75:
        ok_bhs, st_bhs = 1, "Terpenuhi"
    else:
        ok_bhs, st_bhs = 0, "Tidak terpenuhi"

    # ---------- seleksi: prioritas minat dulu ----------
    if minat == 1 and ok_ipa == 1:
        hasil, saran, terpilih = "DITERIMA di jurusan IPA (sesuai minat)", "IPA", 1
    if minat == 2 and ok_ips == 1:
        hasil, saran, terpilih = "DITERIMA di jurusan IPS (sesuai minat)", "IPS", 1
    if minat == 3 and ok_bhs == 1:
        hasil, saran, terpilih = "DITERIMA di jurusan Bahasa (sesuai minat)", "Bahasa", 1

    # ---------- minat tidak terpenuhi: cari jurusan lain ----------
    if terpilih == 0 and minat == 1 and ok_ips == 1:
        hasil, saran, terpilih = "Syarat IPA tidak terpenuhi, tetapi nilai memenuhi syarat IPS", "IPS", 1
    if terpilih == 0 and minat == 1 and ok_bhs == 1:
        hasil, saran, terpilih = "Syarat IPA tidak terpenuhi, tetapi nilai memenuhi syarat Bahasa", "Bahasa", 1
    if terpilih == 0 and minat == 2 and ok_ipa == 1:
        hasil, saran, terpilih = "Syarat IPS tidak terpenuhi, tetapi nilai memenuhi syarat IPA", "IPA", 1
    if terpilih == 0 and minat == 2 and ok_bhs == 1:
        hasil, saran, terpilih = "Syarat IPS tidak terpenuhi, tetapi nilai memenuhi syarat Bahasa", "Bahasa", 1
    if terpilih == 0 and minat == 3 and ok_ipa == 1:
        hasil, saran, terpilih = "Syarat Bahasa tidak terpenuhi, tetapi nilai memenuhi syarat IPA", "IPA", 1
    if terpilih == 0 and minat == 3 and ok_ips == 1:
        hasil, saran, terpilih = "Syarat Bahasa tidak terpenuhi, tetapi nilai memenuhi syarat IPS", "IPS", 1

    # ---------- tidak ada yang cocok ----------
    if terpilih == 0:
        hasil = "TIDAK DITERIMA, nilai belum memenuhi syarat jurusan mana pun"
        saran = "Belum ada jurusan yang sesuai"
        terpilih = 1

    # ---------- tampilkan hasil ----------
    print()
    print(LINE)
    print("HASIL PENJURUSAN")
    print(LINE)
    print("Nama Siswa     :", nama)
    print("Minat          :", nama_minat)
    print("Syarat IPA     :", st_ipa)
    print("Syarat IPS     :", st_ips)
    print("Syarat Bahasa  :", st_bhs)
    print("Keputusan      :", hasil)
    print("Disarankan ke  :", saran)
    print(LINE)
    print()

    # ---------- ulang? ----------
    lanjut = input("Input data siswa lagi? (Y/N) : ")
    while lanjut not in ("Y", "y", "N", "n"):
        print("Pilihan tidak valid! Ketik Y atau N.")
        lanjut = input("Input data siswa lagi? (Y/N) : ")
    print()

print("Terima kasih, program selesai.")
