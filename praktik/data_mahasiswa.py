# Latihan 2 - Sistem Data Mahasiswa
# Struktur : dictionary dengan NIM sebagai key; value berupa dictionary
#            {"nama": ..., "kelas": ..., "nilai": ...}
# Proses   : cari, tambah, ubah nilai, rekap dengan items(), rata-rata kelas

def cari_mahasiswa(data, nim):
    """Mengembalikan data mahasiswa, atau None jika NIM tidak ada."""
    return data.get(nim)


def tampilkan_mahasiswa(data, nim):
    """Menampilkan data satu mahasiswa; pesan jelas jika tidak ditemukan."""
    hasil = cari_mahasiswa(data, nim)
    if hasil is not None:
        print(f"{nim}: {hasil}")
    else:
        print(f"Data tidak ditemukan untuk NIM {nim}")


def tambah_mahasiswa(data, nim, nama, kelas, nilai):
    """Menambah mahasiswa baru. False jika NIM sudah ada (tidak menimpa)."""
    if nim in data:
        return False
    data[nim] = {"nama": nama, "kelas": kelas, "nilai": nilai}
    return True


def ubah_nilai(data, nim, nilai_baru):
    """Mengubah nilai mahasiswa. False jika NIM tidak ada."""
    if nim in data:
        data[nim]["nilai"] = nilai_baru
        return True
    return False

def hapus_mahasiswa(data, nim):
    """Menghapus mahasiswa berdasarkan NIM. False jika NIM tidak ada."""
    if nim in data:
        data.pop(nim)
        return True
    return False

def rata_rata_nilai(data):
    """Rata-rata nilai seluruh mahasiswa; 0 jika dictionary kosong."""
    if len(data) == 0:
        return 0
    total = 0
    for info in data.values():
        total += info["nilai"]
    return total / len(data)


def tampilkan_rekap(data):
    for nim, info in data.items():
        print(nim, info)


if __name__ == "__main__":
    data_mahasiswa = {
        "A001": {"nama": "Ayu", "kelas": "A", "nilai": 85},
        "A002": {"nama": "Budi", "kelas": "A", "nilai": 78},
        "A003": {"nama": "Citra", "kelas": "B", "nilai": 92},
        "A004": {"nama": "Deni", "kelas": "B", "nilai": 74},
        "A005": {"nama": "Eka", "kelas": "A", "nilai": 88}
    }

    print("--- Pencarian ---")
    tampilkan_mahasiswa(data_mahasiswa, "A003")   # ada
    tampilkan_mahasiswa(data_mahasiswa, "A999")   # tidak ada

    print("--- Tambah mahasiswa A006 ---")
    tambah_mahasiswa(data_mahasiswa, "A006", "Fajar", "B", 80)

    print("--- Ubah nilai A002 menjadi 82 ---")
    ubah_nilai(data_mahasiswa, "A002", 82)
    print("--- Hapus mahasiswa A004 ---")
    if hapus_mahasiswa(data_mahasiswa, "A004"):
        print("A004 berhasil dihapus")
    else:
        print("NIM A004 tidak ditemukan")
    print("--- Rekap ---")
    tampilkan_rekap(data_mahasiswa)

    print(f"Rata-rata = {rata_rata_nilai(data_mahasiswa):.2f}")
