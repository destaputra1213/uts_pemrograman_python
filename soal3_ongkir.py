# ongkir.py
# Fungsi untuk menghitung ongkir layanan "RapidSend"

tarif_dasar = {
    "Jakarta": 10000,
    "Bandung": 12000,
    "Surabaya": 15000
}

def hitung_ongkir(berat_kg, kota, asuransi=False):
    """Hitung ongkir RapidSend: tarif dasar per kota + 2000/kg, +3000 jika asuransi True."""
    # validasi kota ada di daftar tarif
    if kota not in tarif_dasar:
        raise ValueError(f"Kota tidak dikenali. Pilih salah satu: {', '.join(tarif_dasar.keys())}")
    # validasi berat harus lebih dari 0
    if berat_kg <= 0:
        raise ValueError("Berat harus lebih besar dari 0 kg.")
    # ambil tarif dasar kota
    dasar = tarif_dasar[kota]
    # biaya berdasarkan berat (2000 per kg)
    biaya_berat = 2000 * berat_kg
    # jumlah awal ongkir
    ongkir = dasar + biaya_berat
    # tambah biaya asuransi jika diminta
    if asuransi:
        ongkir += 3000
    # kembalikan nilai dibulatkan ke rupiah terdekat (integer)
    return int(round(ongkir))

# -------- contoh pemanggilan --------
# contoh 1: tanpa asuransi
print("Contoh 1:", hitung_ongkir(3, "Jakarta"))          # 10000 + 2000*3 = 14000

# contoh 2: berat desimal + asuransi
print("Contoh 2:", hitung_ongkir(2, "Bandung", True))  # 12000 + 2000*2 + 3000 = 18000
