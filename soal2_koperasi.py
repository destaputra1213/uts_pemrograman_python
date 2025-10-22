# Program: Menentukan Kategori Setoran Koperasi

# 1. Meminta input 3 setoran dari pengguna
setoran1 = int(input("Masukkan setoran pertama: "))
setoran2 = int(input("Masukkan setoran kedua: "))
setoran3 = int(input("Masukkan setoran ketiga: "))

# 4. Mengecek apakah ada input yang tidak valid (<= 0)
if setoran1 <= 0 or setoran2 <= 0 or setoran3 <= 0:
    print("Input tidak valid. Semua setoran harus lebih dari 0.")
else:
    # 2. Menjumlahkan semua setoran
    total = setoran1 + setoran2 + setoran3
    print(f"Total setoran: Rp {total:.0f}")

    # 3. Menentukan kategori berdasarkan total
    if total < 300000:
        print("Kategori: Rendah")
    elif total < 600000:
        print("Kategori: Sedang")
    else:
        print("Kategori: Tinggi")
