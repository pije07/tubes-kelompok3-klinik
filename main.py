"""
Tugas Besar Pemrograman Dasar - Prodi D3 Teknik Informatika Polindra
Studi Kasus : Jadwal dan Tagihan Pasien Klinik
Kelompok    : 3
Anggota     : 1. Fhijay - 2603039
              2. Bintang Prayoga - 2603034
              3. Sony Bagaskara - 2603056
              4. Tito Afdhal Ichlasul Amal - 2603057
"""

from datetime import date

NAMA_FILE = "data_aplikasi.txt"
PEMISAH = "|"
DAFTAR_POLI = ["Umum", "Gigi", "Anak"]
DAFTAR_STATUS = ["Lunas", "Belum"]


# ==============================================================================
# PENYIMPANAN BERKAS (BACA & TULIS DATA)
# ==============================================================================
def muat_data(nama_file: str) -> list:
    """Membaca data pasien dari berkas teks ke dalam list of dictionary.

    Berkas dibuat kosong bila belum ada. Baris kosong diabaikan dan baris
    yang formatnya salah dilewati dengan peringatan.

    Args:
        nama_file (str): Nama atau jalur berkas teks sumber data.

    Returns:
        list: Kumpulan data pasien dalam bentuk list berisi dictionary.
    """
    daftar_data = []
    try:
        with open(nama_file, mode="r", encoding="utf-8") as file:
            for nomor, baris in enumerate(file, start=1):
                baris = baris.strip()
                if not baris:
                    continue
                try:
                    bagian = baris.split(PEMISAH)
                    item = {
                        "no_rm": bagian[0],
                        "nama": bagian[1],
                        "keluhan": bagian[2],
                        "poli": bagian[3],
                        "tanggal": bagian[4],
                        "biaya": int(bagian[5]),
                        "status": bagian[6],
                    }
                    daftar_data.append(item)
                except (ValueError, IndexError):
                    print(f"[Peringatan] Baris {nomor} dilewati: format tidak valid.")
    except FileNotFoundError:
        with open(nama_file, mode="w", encoding="utf-8"):
            pass
    return daftar_data


def simpan_data(nama_file: str, daftar_data: list) -> None:
    """Menyimpan seluruh data pasien ke dalam berkas teks.

    Args:
        nama_file (str): Nama atau jalur berkas tujuan.
        daftar_data (list): Kumpulan data pasien yang akan disimpan.

    Returns:
        None
    """
    with open(nama_file, mode="w", encoding="utf-8") as file:
        for p in daftar_data:
            baris = PEMISAH.join([p["no_rm"], p["nama"], p["keluhan"], p["poli"],
                                  p["tanggal"], str(p["biaya"]), p["status"]])
            file.write(baris + "\n")


# ==============================================================================
# LOGIKA PENGOLAHAN & PERHITUNGAN (TANPA input() DAN print())
# ==============================================================================
def cari_indeks_by_rm(daftar_data: list, rm_cari: str) -> int:
    """Mencari posisi pasien berdasarkan No. RM (huruf besar/kecil diabaikan).

    Args:
        daftar_data (list): Kumpulan data pasien yang dicari.
        rm_cari (str): No. RM yang ingin ditemukan.

    Returns:
        int: Indeks pasien jika ditemukan, atau -1 jika tidak ditemukan.
    """
    for indeks, item in enumerate(daftar_data):
        if item["no_rm"].lower() == rm_cari.lower():
            return indeks
    return -1


def hitung_pasien_per_poli(daftar_data: list) -> dict:
    """Menghitung jumlah pasien pada setiap poli.

    Args:
        daftar_data (list): Kumpulan data pasien.

    Returns:
        dict: Kunci nama poli, nilai jumlah pasien (semua poli selalu ada).
    """
    hasil = {poli: 0 for poli in DAFTAR_POLI}
    for item in daftar_data:
        hasil[item["poli"]] = hasil.get(item["poli"], 0) + 1
    return hasil


def hitung_pendapatan_harian(daftar_data: list) -> dict:
    """Menghitung total biaya pasien berstatus Lunas pada tiap tanggal.

    Args:
        daftar_data (list): Kumpulan data pasien.

    Returns:
        dict: Kunci tanggal (TTTT-BB-HH), nilai total pendapatan, urut tanggal.
    """
    hasil = {}
    for item in daftar_data:
        if item["status"] == "Lunas":
            hasil[item["tanggal"]] = hasil.get(item["tanggal"], 0) + item["biaya"]
    return dict(sorted(hasil.items()))


def ambil_belum_lunas(daftar_data: list) -> list:
    """Mengambil daftar pasien yang berstatus Belum.

    Args:
        daftar_data (list): Kumpulan data pasien.

    Returns:
        list: Daftar dictionary pasien dengan status Belum.
    """
    return [item for item in daftar_data if item["status"] == "Belum"]


def hitung_total_tunggakan(daftar_belum_lunas: list) -> int:
    """Menjumlahkan biaya seluruh tagihan yang belum lunas.

    Args:
        daftar_belum_lunas (list): Daftar pasien berstatus Belum.

    Returns:
        int: Total biaya tunggakan dalam rupiah.
    """
    return sum(item["biaya"] for item in daftar_belum_lunas)