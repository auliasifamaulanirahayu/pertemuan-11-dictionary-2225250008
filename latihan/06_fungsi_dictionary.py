# Input  : dictionary mahasiswa dan NIM yang dicari
# Proses : fungsi cari() memakai get() dengan nilai default
# Output : data mahasiswa, atau pesan jika NIM tidak ada
def cari(data, nim):
    return data.get(nim, "Data tidak ditemukan")

mahasiswa = {
    "A001": {"nama": "Ayu", "nilai": 85},
    "A002": {"nama": "Budi", "nilai": 78}
}
print(cari(mahasiswa, "A002"))
print(cari(mahasiswa, "A003"))
