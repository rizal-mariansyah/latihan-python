import os

os.system("cls" if os.name == "nt" else "clear")


siswa = {
    "Andi": 80,
    "Budi": 65,
    "Citra": 90,
    "Dina": 70,
    "Eko": 85
}


lulus = [x for x,y in siswa.items() if y>= 75]

status = {x:"lulus"  if y >= 75 else "tidak lulus" for x,y in siswa.items()}


for nama,keterangan in status.items():
    print(nama, ":", keterangan)

print("jumlah data siswa: ", len(siswa))
print("jumlah nilai siswa: ", sum(siswa.values()))

rata_rata = sum(siswa.values()) / len(siswa)
print("rata-rata nilai: ", rata_rata)
print("Jumlah siswa lulus: ", len(lulus),"\n")



penjualan = {
    "Buku": 15000,
    "Pensil": 3000,
    "Pulpen": 5000,
    "Penghapus": 2000,
    "Penggaris": 7000,
    "Tas": 85000,
    "Spidol": 10000
}

harga = [x for x,y in penjualan.items() if y >= 7000]
print(harga)

produk = {x:"mahal" if y >= 10000 else "murah" for x,y in penjualan.items()}

for nama,kategori in produk.items():
        
        print(nama,":", kategori)

produk_min = {a:b  for a,b in penjualan.items() if b > 10000}

for nama,keterangan in produk_min.items():
      print(nama, ":", keterangan) 

for nama,keterangan in produk_min.items():
      print(nama, ":", keterangan) 

for nama,keterangan in produk_min.items():
      print(nama, ":", keterangan) 


print("jumlah produk: ", len(penjualan))
print("rata-rata", sum(penjualan.values()) / len(penjualan))
print("total harga: ", sum(penjualan.values()))

tertingi = max(penjualan.items(), key= lambda x: x[1])
terendah = min(penjualan.items(), key= lambda x: x[1])
print("harga tertinggi: ", tertingi)
print("harga terendah : ", terendah)

for nama,harga in produk_min.items():
      print(nama, ":", harga) 
