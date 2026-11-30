import os

os.system("cls" if os.name == "nt" else "clear")


# # try:
# #     angka = int(input("Masukkan angka: "))
# #     print("Angka kamu:", angka)

# # except ValueError:
# #     print("Input harus berupa angka!")


# try:
#     umur = int(input("masukan umur: "))

#     if umur > 0:
#         print("umur kamu", umur)

#     else:
#         print("umur tidak valid")


# except ValueError:
#     print("input tidak valid")

try:
    angka = int(input("masukan angka pertama: "))
    angka2 = int (input("masukan angka kedua: " ))

    def hasil(a, b):
       try: 
            if b == 0:
                raise ZeroDivisionError("angka gak boleh nol")
            return a / b
       except ZeroDivisionError:
           return"ganti angka 0"

    hasil_akhir = hasil(angka, angka2)

    print("hasil pemabagian : ", hasil_akhir)

except ValueError:
    print ("input salah")