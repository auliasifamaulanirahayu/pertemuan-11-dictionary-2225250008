# Pertemuan 11 - Dictionary/Map

Nama  : Aulia Sifa Maulani Rahayu
NIM   : 2225250008
Kelas : 3A

## Tujuan
Memodelkan data pendidikan menggunakan dictionary dan pasangan key-value.

## Struktur Data
- Key utama: NIM mahasiswa (string unik, misalnya `"A001"`).
- Value: dictionary berisi `nama` (str), `kelas` (str), dan `nilai` (int).

```python
data_mahasiswa = {
    "A001": {"nama": "Ayu", "kelas": "A", "nilai": 85},
}
```

## Struktur Program
- `latihan/01_dasar_dictionary.py` : membuat dictionary dan akses key.
- `latihan/02_akses_get.py` : akses aman dengan `get()`.
- `latihan/03_manipulasi_dictionary.py` : tambah, ubah, hapus (`pop`).
- `latihan/04_iterasi_dictionary.py` : iterasi dengan `items()`.
- `latihan/05_dictionary_bersarang.py` : dictionary bersarang.
- `latihan/06_fungsi_dictionary.py` : fungsi pencarian.
- `praktik/data_mahasiswa.py` : sistem data mahasiswa (fungsi cari, tambah, ubah, rata-rata, rekap).
- `praktik/uji_test_case.py` : menjalankan test case wajib.

## Cara Menjalankan
```
python3 praktik/data_mahasiswa.py
python3 praktik/uji_test_case.py
```
(Di Windows gunakan `python`.)

## Test Case
| Kasus | Input/aksi | Hasil diharapkan | Hasil aktual | Status |
|---|---|---|---|---|
| Pencarian tersedia | A003 | Data Citra ditampilkan | sama | Lulus |
| Pencarian tidak tersedia | A999 | Pesan "Data tidak ditemukan" | sama | Lulus |
| Pembaruan nilai | A002 menjadi 82 | Nilai A002 = 82 | sama | Lulus |
| Penambahan data | A006 | Key A006 tersedia | sama | Lulus |
| Rekap | items() | Semua NIM dan data tampil | sama | Lulus |

## Refleksi
Kesalahan akses key yang saya temukan: Tidak Ada

## Sumber dan Bantuan
Dokumentasi Python 3 (dictionary), bahan ajar Pertemuan 11.
