# Input  : dictionary tiga pasangan key-value
# Proses : telusuri dengan items()
# Output : satu baris "key: value" untuk tiap pasangan
data = {"nama": "Ayu", "nilai": 85, "kelas": "A"}
for key, value in data.items():
    print(f"{key}: {value}")
