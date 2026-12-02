import os
from datetime import date, datetime

os.system("cls" if os.name == "nt" else "clear")



sekarang2 = datetime.now()
sekarang = date.today()

format = sekarang2.strftime("%H-%M-%S")
format2 = sekarang.strftime("%d-%m-%Y")
hari_ini = sekarang.strftime("%A")


print("tanggal hari ini: ",sekarang)
print ("jam sekarang: ", format)
print ("format tanggal: ", format2)
print ("nama hari ini: ", hari_ini)

