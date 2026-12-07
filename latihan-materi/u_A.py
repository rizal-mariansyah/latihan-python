import os

os.system("cls" if os.name == "nt" else "clear")

siswa = [
    ("Andi", 80),
    ("Budi", 75),
    ("Citra", 90),
    ("Dina", 65),
    ("Eko", 85)
]


nama,nilai = siswa[2]

print(nama)
print(nilai)

