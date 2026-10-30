# Input  : dictionary {"nama": "Ayu", "nilai": 85}
# Proses : tambah key kelas, ubah nilai, hapus key kelas dengan pop
# Output : isi dictionary setelah tambah/ubah dan setelah hapus
data = {"nama": "Ayu", "nilai": 85}
data["kelas"] = "A"      # tambah pasangan baru
data["nilai"] = 90       # ubah value dari key yang ada
print(data)
data.pop("kelas")        # hapus pasangan berdasarkan key
print(data)
