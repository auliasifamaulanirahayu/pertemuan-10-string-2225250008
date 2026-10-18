# Tugas 4 - Normalisasi Data Mahasiswa
# Input  : nama lengkap dan kode kelas (format tidak konsisten)
# Proses : bersihkan spasi, ubah kapitalisasi, pecah kata, bentuk inisial
# Output : nama bersih, kode kelas, jumlah kata, inisial

def normalisasi_nama(nama):
    """Hapus spasi berlebih (awal, akhir, tengah) lalu ubah ke Title Case."""
    return " ".join(nama.strip().split()).title()


def buat_inisial(nama):
    """Gabungkan huruf pertama setiap kata pada nama."""
    kata = normalisasi_nama(nama).split()
    return "".join(k[0] for k in kata)


def normalisasi_kode(kode):
    """Huruf besar; spasi (satu atau lebih) diganti tanda hubung."""
    kata = kode.strip().upper().split()
    return "-".join(kata)


def hitung_kata(nama):
    """Jumlah kata pada nama lengkap."""
    return len(normalisasi_nama(nama).split())


if __name__ == "__main__":
    nama = input("Nama: ")
    kode = input("Kode kelas: ")

    print(f"Nama bersih : {normalisasi_nama(nama)}")
    print(f"Kode kelas : {normalisasi_kode(kode)}")
    print(f"Jumlah kata : {hitung_kata(nama)}")
    print(f"Inisial : {buat_inisial(nama)}")
