# Menjalankan test case wajib Latihan 2
from data_mahasiswa import (cari_mahasiswa, tambah_mahasiswa, ubah_nilai,
                            rata_rata_nilai)

def data_awal():
    return {
        "A001": {"nama": "Ayu", "kelas": "A", "nilai": 85},
        "A002": {"nama": "Budi", "kelas": "A", "nilai": 78},
        "A003": {"nama": "Citra", "kelas": "B", "nilai": 92},
        "A004": {"nama": "Deni", "kelas": "B", "nilai": 74},
        "A005": {"nama": "Eka", "kelas": "A", "nilai": 88},
    }

def cek(nama, kondisi):
    print(f"{'LULUS' if kondisi else 'GAGAL'} | {nama}")

d = data_awal()
cek("Pencarian A003 -> data Citra", cari_mahasiswa(d, "A003")["nama"] == "Citra")
cek("Pencarian A999 -> None (tanpa KeyError)", cari_mahasiswa(d, "A999") is None)

ubah_nilai(d, "A002", 82)
cek("Pembaruan A002 menjadi 82", d["A002"]["nilai"] == 82)
cek("Ubah nilai NIM tidak ada -> False", ubah_nilai(d, "A999", 50) is False)

tambah_mahasiswa(d, "A006", "Fajar", "B", 80)
cek("Penambahan A006 -> key tersedia", "A006" in d)
cek("Tambah NIM yang sudah ada -> False", tambah_mahasiswa(d, "A006", "X", "A", 1) is False)

cek("Rekap items(): 6 NIM", len([nim for nim, info in d.items()]) == 6)
cek("Rata-rata awal = 83.40", f"{rata_rata_nilai(data_awal()):.2f}" == "83.40")
cek("Rata-rata setelah ubah+tambah = 83.50", f"{rata_rata_nilai(d):.2f}" == "83.50")
cek("Rata-rata dictionary kosong = 0", rata_rata_nilai({}) == 0)
