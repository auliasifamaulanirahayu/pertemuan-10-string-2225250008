# Menjalankan test case wajib Tugas 4
from normalisasi_data_mahasiswa import normalisasi_nama, normalisasi_kode, buat_inisial

kasus = [
    ("  aan hendrayana", "pmat a 2026",  "Aan Hendrayana",        "PMAT-A-2026", "AH"),
    ("fATHIYYAH mUTHMAINNAH", "kelas b", "Fathiyyah Muthmainnah", "KELAS-B",     "FM"),
    ("BUDI", "pmtk 01",                  "Budi",                   "PMTK-01",     "B"),
    ("  siti nur aisyah ", "kelas c",    "Siti Nur Aisyah",        "KELAS-C",     "SNA"),
]

for nama, kode, h_nama, h_kode, h_ini in kasus:
    aktual = (normalisasi_nama(nama), normalisasi_kode(kode), buat_inisial(nama))
    harapan = (h_nama, h_kode, h_ini)
    status = "LULUS" if aktual == harapan else "GAGAL"
    print(f"{status} | {aktual[0]} | {aktual[1]} | {aktual[2]}")
