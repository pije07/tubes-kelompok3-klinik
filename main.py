"""
Tugas Besar Pemrograman Dasar - Prodi D3 Teknik Informatika Polindra
Studi Kasus : Jadwal dan Tagihan Pasien Klinik
Kelompok    : 3
Anggota     : 1. Fhijay - 2603039
              2. Sony Bagaskara - 2603056
              3.
              4.
"""

from datetime import date
from turtle import done

NAMA_FILE = "data_aplikasi.txt"
PEMISAH = "|"
DAFTAR_POLI = ["Umum", "Gigi", "Anak"]
DAFTAR_STATUS = ["Lunas", "Belum"]


# ==============================================================================
# PENYIMPANAN BERKAS (BACA & TULIS DATA)
# ==============================================================================
def muat_data(nama_file: str) -> list:
    """Membaca data pasien dari berkas teks ke dalam list of dictionary.

    Berkas dibuang kosong bila belum ada. Baris kosong diabaikan dan baris
    yang formatnya salah dilewati dengan peringatan.

    Args:
        nama_file (str): Nama atau jalur berkas teks sumber data.

    returns:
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
                        "Biaya": int(bagian[5]),
                        "status": bagian[6],
                    }
                    daftar_data.append(item)
                except (ValueError, IndexError):
                    print(f"[peringatan] Baris {nomor} dilewati: format tidak valid.")
    except FileNotFoundError:
        with open(nama_file, mode="w", encoding="utf-8"):
            pass
    return daftar_data


def simpan_data(nama_file: str, daftar_data: list) -> None:
    """Menyimpan seluruh data pasien ke dalam berkas teks.

    Args:
        nama_file (str): Nama atau jalur berkas tujuan.
        daftar data (list): Kumpulan data pasien yang akan disimpan.

        returns:
            None
    """
    with open(nama_file, mode="w", encoding="utf-8") as file:
        for p in daftar_data:
            baris = PEMISAH.join(["no_rm"], p["nama"], p ["keluhan"], p["poli"],
                                 p["tanggal"], str(p["biaya"]), p["status"])
            file.write(baris + "\n")
