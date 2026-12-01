for i in range(3):
    for j in range(3):
        print([i], [j])

matriks_3x3 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

for i in range(3):  # i adalah indeks baris (0, 1, 2)
    for j in range(3):  # j adalah indeks kolom (0, 1, 2)
        # Kita cetak posisi indeksnya DAN nilai isinya di tempat itu
        print(
            f"Indeks [{i}][{j}] isinya adalah angka: {matriks_3x3[i][j]}"
        )
