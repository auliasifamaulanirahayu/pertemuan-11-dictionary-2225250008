# Input  : dictionary bersarang (NIM -> data mahasiswa)
# Proses : akses bertingkat: key NIM, lalu key atribut
# Output : nama A001 dan nilai A002
mahasiswa = {
    "A001": {"nama": "Ayu", "nilai": 85},
    "A002": {"nama": "Budi", "nilai": 78}
}
print(mahasiswa["A001"]["nama"])
print(mahasiswa["A002"]["nilai"])
