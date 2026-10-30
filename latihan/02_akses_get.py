# Input  : dictionary dengan key nama dan nilai
# Proses : akses aman dengan get() (key "kelas" tidak ada)
# Output : value, atau nilai default jika key tidak ada
data = {"nama": "Ayu", "nilai": 85}
print(data.get("nama"))
print(data.get("kelas", "Belum ada"))
