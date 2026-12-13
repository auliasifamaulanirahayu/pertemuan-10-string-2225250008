# Pertemuan 10 - String dan Pengolahan Teks

Nama  : Aulia Sifa Maulani Rahayu
NIM   : 2225250008
Kelas : 3A

## Tujuan
Mengolah dan menormalisasi data teks dengan string Python.

## Struktur Program
- `latihan/01_dasar_string.py` : len, upper, lower.
- `latihan/02_indeks_slicing.py` : indeks, slicing, membalik string.
- `latihan/03_method_string.py` : strip, title, upper.
- `latihan/04_bersihkan_teks.py` : merapikan spasi berlebih.
- `latihan/05_split_join.py` : split dan join.
- `latihan/06_pencarian_kata.py` : in, count, find.
- `tugas/normalisasi_data_mahasiswa.py` : program Tugas 4.
- `tugas/uji_test_case.py` : menjalankan test case wajib.

## Cara Menjalankan
```
python3 tugas/normalisasi_data_mahasiswa.py
python3 tugas/uji_test_case.py
```
(Di Windows gunakan `python`.)

## Algoritma
1. Baca nama dan kode kelas sebagai string.
2. Nama: `split()` lalu `" ".join(...)` untuk membuang spasi berlebih, kemudian `title()`.
3. Pecah nama menjadi kata; inisial = huruf pertama setiap kata.
4. Kode kelas: `strip()`, `upper()`, `split()`, lalu `"-".join(...)`.
5. Jumlah kata = banyak elemen hasil `split()` pada nama bersih.
6. Tampilkan hasil. 

## Contoh Masukan

```
Nama: "  aulia   sifa maulani  rahayu "
Kode kelas: "pmat   a 2025"
```

## Contoh Keluaran

```
Nama bersih : Aulia Sifa Maulani Rahayu
Kode kelas : PMAT-A-2025
Jumlah kata : 4
Inisial : ASMR
```

## Test Case
| Input nama | Input kode | Hasil diharapkan | Hasil aktual | Status |
|---|---|---|---|---|
| ` aan hendrayana` | `pmat a 2026` | Aan Hendrayana / PMAT-A-2026 / AH | sama | Lulus |
| `fATHIYYAH mUTHMAINNAH` | `kelas b` | Fathiyyah Muthmainnah / KELAS-B / FM | sama | Lulus |
| `BUDI` | `pmtk 01` | Budi / PMTK-01 / B | sama | Lulus |
| ` siti nur aisyah ` | `kelas c` | Siti Nur Aisyah / KELAS-C / SNA | sama | Lulus |

## Refleksi
Masalah teks yang saya temukan: spasi berlebih di tengah nama yang tidak hilang kalau hanya memakai strip(), lalu menyelesaikannya dengan split() dan "". join(). 

## Sumber dan Bantuan
Dokumentasi Python 3 (str), bahan ajar Pertemuan 10, dan bantuan AI (Claude)
untuk menyusun draf kode; kode sudah saya jalankan dan pelajari.
