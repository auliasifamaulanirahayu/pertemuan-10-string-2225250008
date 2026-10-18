# Input  : teks dengan spasi berlebih di awal, akhir, dan tengah
# Proses : strip, ganti dua spasi menjadi satu sampai tidak ada lagi, capitalize
# Output : teks bersih
teks = "   belajar   python  untuk   pendidikan   "
teks = teks.strip()
while "  " in teks:
    teks = teks.replace("  ", " ")
print(teks.capitalize())
