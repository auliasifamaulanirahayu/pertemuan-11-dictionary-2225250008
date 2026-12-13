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

## Tujuan Program

Mengelola data mahasiswa dengan dictionary: mencari, menambah, mengubah, dan menghapus data berdasarkan NIM, lalu menampilkan rekap dan rata-rata nilai.

## Algoritma

1. Buat dictionary `data_mahasiswa` dengan 5 pasangan key-value. Key adalah NIM, value adalah dictionary berisi nama, kelas, dan nilai.
2. **Cari**: gunakan `data.get(nim)`. Jika hasilnya `None`, tampilkan pesan data tidak ditemukan.
3. **Tambah**: jika NIM belum ada, simpan dengan `data[nim] = {...}`. Jika sudah ada, jangan menimpa.
4. **Ubah**: jika NIM ada, ganti `data[nim]["nilai"]` dengan nilai baru.
5. **Hapus**: jika NIM ada, hapus dengan `data.pop(nim)`.
6. Tampilkan seluruh isi dengan perulangan `for nim, info in data.items()`.
7. Hitung rata-rata nilai dengan menjumlahkan `data.values()` lalu membagi dengan `len(data)`.

## Contoh Masukan

Data awal: A001 Ayu (85), A002 Budi (78), A003 Citra (92), A004 Deni (74), A005 Eka (88).
Aksi: cari A003 dan A999, tambah A006 (Fajar, kelas B, 80), ubah nilai A002 menjadi 82, hapus A004.

## Contoh Keluaran

```
--- Pencarian ---
A003: {'nama': 'Citra', 'kelas': 'B', 'nilai': 92}
Data tidak ditemukan untuk NIM A999
--- Tambah mahasiswa A006 ---
--- Ubah nilai A002 menjadi 82 ---
--- Hapus mahasiswa A004 ---
A004 berhasil dihapus
--- Rekap ---
A001 {'nama': 'Ayu', 'kelas': 'A', 'nilai': 85}
A002 {'nama': 'Budi', 'kelas': 'A', 'nilai': 82}
A003 {'nama': 'Citra', 'kelas': 'B', 'nilai': 92}
A005 {'nama': 'Eka', 'kelas': 'A', 'nilai': 88}
A006 {'nama': 'Fajar', 'kelas': 'B', 'nilai': 80}
Rata-rata = 85.40
```

## Test Case
| Kasus | Input/aksi | Hasil diharapkan | Hasil aktual | Status |
|---|---|---|---|---|
| Pencarian tersedia | A003 | Data Citra ditampilkan | sama | Lulus |
| Pencarian tidak tersedia | A999 | Pesan "Data tidak ditemukan" | sama | Lulus |
| Pembaruan nilai | A002 menjadi 82 | Nilai A002 = 82 | sama | Lulus |
| Penambahan data | A006 | Key A006 tersedia | sama | Lulus |
| Rekap | items() | Semua NIM dan data tampil | sama | Lulus |

## Refleksi
Kesalahan akses key yang saya temukan: saat pakai get() dan bukan data[nim] 

## Sumber dan Bantuan
Dokumentasi Python 3 (dictionary), bahan ajar Pertemuan 11.
