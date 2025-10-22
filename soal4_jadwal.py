# jadwal.py
# Program menampilkan jadwal mata kuliah per hari menggunakan dictionary berisi list

# 1. Data jadwal: kunci = nama hari, nilai = list mata kuliah
jadwal = {
    "Senin": ["Matematika", "Pemrograman Dasar", "Bahasa Inggris"],
    "Selasa": ["Algoritma", "Basis Data"],
    "Rabu": ["Sistem Operasi", "Jaringan Komputer"],
    "Kamis": ["Struktur Data", "Interaksi Manusia-Komputer"],
    "Jumat": ["Kewarganegaraan", "Praktikum Pemrograman"],
}

def jadwal_hari(hari):
    """
    Kembalikan daftar mata kuliah untuk hari yang diminta.
    Jika hari tidak ada di data, kembalikan pesan bahwa tidak ada jadwal.
    """
    # normalisasi input supaya tidak sensitif terhadap kapital (mis. "senin" atau "Senin")
    hari_normal = hari.capitalize()

    # cek apakah hari ada di dictionary jadwal
    if hari_normal in jadwal:
        # ambil list mata kuliah untuk hari itu
        mata_kuliah = jadwal[hari_normal]

        # menampilkan hasil dengan nomor urut agar mudah dibaca
        print(f"Jadwal untuk {hari_normal}:")
        for i, mk in enumerate(mata_kuliah, start=1):
            print(f" {i}. {mk}")
        return mata_kuliah
    else:
        # jika hari tidak ada, tampilkan pesan informatif
        print(f"Tidak ada jadwal untuk hari '{hari}'. Silakan cek penulisan hari.")
        return []

# ----- contoh pemanggilan -----
# Contoh 1: hari ada di data
jadwal_hari("Selasa")

# Contoh 2: input dengan huruf kecil juga bekerja karena kita melakukan normalisasi
jadwal_hari("jumat")

# Contoh 3: hari tidak ada
jadwal_hari("sabtu")
