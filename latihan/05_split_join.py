# Input  : kalimat
# Proses : split menjadi list kata, join dengan tanda hubung
# Output : list kata dan hasil gabungan
kalimat = "data teks perlu dibersihkan"
kata = kalimat.split()
print(kata)
print("-".join(kata))
