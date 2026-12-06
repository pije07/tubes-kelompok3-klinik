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
# BAGIAN 1: PENYIMPANAN BERKAS (BACA & TULIS DATA)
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
# BAGIAN 2: LOGIKA PENGOLAHAN & PERHITUNGAN (TANPA input() DAN print())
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


# ==============================================================================
# BAGIAN 3: VALIDASI MASUKAN & ANTARMUKA PENGGUNA (CLI)
# ==============================================================================
def input_angka_valid(pesan: str, minimal: int = 1) -> int:
    """Meminta bilangan bulat dari pengguna sampai masukannya valid.

    Args:
        pesan (str): Teks prompt yang ditampilkan kepada pengguna.
        minimal (int): Batas nilai minimum yang diperbolehkan.

    Returns:
        int: Bilangan bulat valid yang tidak kurang dari batas minimum.
    """
    while True:
        try:
            angka = int(input(pesan))
            if angka < minimal:
                print(f"[Galat] Nilai tidak boleh kurang dari {minimal}.")
                continue
            return angka
        except ValueError:
            print("[Galat] Masukan harus berupa bilangan bulat!")


def input_teks_valid(pesan: str) -> str:
    """Meminta teks sampai tidak kosong dan tidak memuat karakter pemisah.

    Args:
        pesan (str): Teks prompt yang ditampilkan kepada pengguna.

    Returns:
        str: Teks valid yang sudah dibersihkan spasi di tepinya.
    """
    while True:
        teks = input(pesan).strip()
        if not teks:
            print("[Galat] Masukan tidak boleh kosong.")
        elif PEMISAH in teks:
            print(f"[Galat] Masukan tidak boleh memuat karakter '{PEMISAH}'.")
        else:
            return teks


def input_pilihan_valid(pesan: str, pilihan: list) -> str:
    """Meminta pengguna memilih salah satu nilai dari daftar pilihan.

    Args:
        pesan (str): Teks prompt yang ditampilkan kepada pengguna.
        pilihan (list): Daftar nilai yang diperbolehkan.

    Returns:
        str: Nilai pilihan yang valid, dengan penulisan huruf sesuai daftar.
    """
    while True:
        teks = input(pesan).strip()
        for nilai in pilihan:
            if teks.lower() == nilai.lower():
                return nilai
        print(f"[Galat] Pilihan harus salah satu dari: {', '.join(pilihan)}.")


def tampilkan_tabel(daftar_data: list) -> None:
    """Menampilkan seluruh data pasien dalam format tabel rata kolom.

    Args:
        daftar_data (list): Kumpulan data pasien yang akan ditampilkan.

    Returns:
        None
    """
    print("\n" + "=" * 75)
    print(f"{'NO. RM':<8} | {'NAMA PASIEN':<20} | {'POLI':<6} | {'TANGGAL':<10} | "
          f"{'BIAYA':>10} | STATUS")
    print("=" * 75)
    if not daftar_data:
        print(f"{'Belum ada data tersimpan.':^75}")
    else:
        for p in daftar_data:
            print(f"{p['no_rm']:<8} | {p['nama']:<20} | {p['poli']:<6} | "
                  f"{p['tanggal']:<10} | {p['biaya']:>10,} | {p['status']}")
    print("=" * 75)


def tambah_pasien(data: list) -> None:
    """Alur menu 2: meminta data pasien, memvalidasi, menambah ke list, menyimpan.

    Args:
        data (list): Daftar pasien yang akan ditambah.

    Returns:
        None
    """
    print("\n--- TAMBAH PASIEN ---")
    while True:
        no_rm = input_teks_valid("No. RM          : ")
        if cari_indeks_by_rm(data, no_rm) != -1:
            print("[Galat] No. RM sudah terdaftar. Gunakan nomor lain.")
        else:
            break
    nama = input_teks_valid("Nama pasien     : ")
    keluhan = input_teks_valid("Keluhan         : ")
    poli = input_pilihan_valid("Poli (Umum/Gigi/Anak): ", DAFTAR_POLI)
    biaya = input_angka_valid("Biaya tindakan  : ", 1)
    status = input_pilihan_valid("Status (Lunas/Belum): ", DAFTAR_STATUS)
    data.append({
        "no_rm": no_rm, "nama": nama, "keluhan": keluhan, "poli": poli,
        "tanggal": date.today().isoformat(), "biaya": biaya, "status": status,
    })
    simpan_data(NAMA_FILE, data)
    print(f"[Sukses] Pasien {nama} ({no_rm}) berhasil ditambahkan.")


def cari_pasien(data: list) -> None:
    """Alur menu 3: meminta No. RM lalu menampilkan data pasien yang ditemukan.

    Args:
        data (list): Daftar pasien yang dicari.

    Returns:
        None
    """
    print("\n--- CARI PASIEN ---")
    rm = input_teks_valid("No. RM yang dicari: ")
    indeks = cari_indeks_by_rm(data, rm)
    if indeks == -1:
        print(f"[Info] Pasien dengan No. RM {rm} tidak ditemukan.")
    else:
        p = data[indeks]
        print(f"No. RM   : {p['no_rm']}\nNama     : {p['nama']}\n"
              f"Keluhan  : {p['keluhan']}\nPoli     : {p['poli']}\n"
              f"Tanggal  : {p['tanggal']}\nBiaya    : Rp{p['biaya']:,}\n"
              f"Status   : {p['status']}")


def ubah_pasien(data: list) -> None:
    """Alur menu 4: mengubah poli, biaya, atau status bayar pasien lalu menyimpan.

    Args:
        data (list): Daftar pasien yang akan diubah.

    Returns:
        None
    """
    print("\n--- UBAH DATA PASIEN ---")
    rm = input_teks_valid("No. RM yang diubah: ")
    indeks = cari_indeks_by_rm(data, rm)
    if indeks == -1:
        print(f"[Info] Pasien dengan No. RM {rm} tidak ditemukan.")
        return
    p = data[indeks]
    print(f"Pasien: {p['nama']} | Poli {p['poli']} | Rp{p['biaya']:,} | {p['status']}")
    print("Data yang diubah: 1. Poli  2. Biaya  3. Status bayar")
    pilihan = input_pilihan_valid("Pilih (1/2/3): ", ["1", "2", "3"])
    if pilihan == "1":
        p["poli"] = input_pilihan_valid("Poli baru (Umum/Gigi/Anak): ", DAFTAR_POLI)
    elif pilihan == "2":
        p["biaya"] = input_angka_valid("Biaya baru: ", 1)
    else:
        p["status"] = input_pilihan_valid("Status baru (Lunas/Belum): ", DAFTAR_STATUS)
    simpan_data(NAMA_FILE, data)
    print(f"[Sukses] Data {p['no_rm']} berhasil diubah.")


def hapus_pasien(data: list) -> None:
    """Alur menu 5: meminta konfirmasi y/n lalu menghapus pasien dan menyimpan.

    Args:
        data (list): Daftar pasien yang akan dihapus datanya.

    Returns:
        None
    """
    print("\n--- HAPUS PASIEN ---")
    rm = input_teks_valid("No. RM yang dihapus: ")
    indeks = cari_indeks_by_rm(data, rm)
    if indeks == -1:
        print(f"[Info] Pasien dengan No. RM {rm} tidak ditemukan.")
        return
    p = data[indeks]
    konfirmasi = input_pilihan_valid(
        f"Hapus {p['nama']} ({p['no_rm']})? (y/n): ", ["y", "n"])
    if konfirmasi == "y":
        data.pop(indeks)
        simpan_data(NAMA_FILE, data)
        print(f"[Sukses] Data {p['no_rm']} berhasil dihapus.")
    else:
        print("[Info] Penghapusan dibatalkan.")


def tampilkan_laporan(data: list) -> None:
    """Alur menu 6: submenu tiga laporan klinik.

    Args:
        data (list): Daftar pasien yang direkap.

    Returns:
        None
    """
    print("\n--- LAPORAN KLINIK ---")
    print("1. Jumlah pasien per poli")
    print("2. Pendapatan harian")
    print("3. Rekap tagihan belum lunas")
    pilihan = input_pilihan_valid("Pilih laporan (1/2/3): ", ["1", "2", "3"])
    if pilihan == "1":
        hasil = hitung_pasien_per_poli(data)
        total = sum(hasil.values())
        print(f"\n{'POLI':<10} | {'PASIEN':>6} | {'PERSEN':>7}")
        print("-" * 30)
        for poli, jumlah in hasil.items():
            persen = jumlah / total * 100 if total else 0
            print(f"{poli:<10} | {jumlah:>6} | {persen:>6.1f}%")
        print("-" * 30)
        print(f"{'TOTAL':<10} | {total:>6} |")
    elif pilihan == "2":
        hasil = hitung_pendapatan_harian(data)
        if not hasil:
            print("[Info] Belum ada pendapatan (belum ada pasien berstatus Lunas).")
            return
        print(f"\n{'TANGGAL':<12} | {'PENDAPATAN':>12}")
        print("-" * 27)
        for tanggal, jumlah in hasil.items():
            print(f"{tanggal:<12} | Rp{jumlah:>10,}")
        print("-" * 27)
        print(f"{'TOTAL':<12} | Rp{sum(hasil.values()):>10,}")
    else:
        belum = ambil_belum_lunas(data)
        if not belum:
            print("[Info] Tidak ada tagihan belum lunas.")
            return
        print(f"\n{'NO. RM':<8} | {'NAMA PASIEN':<20} | {'TANGGAL':<10} | {'TAGIHAN':>10}")
        print("-" * 58)
        for p in belum:
            print(f"{p['no_rm']:<8} | {p['nama']:<20} | {p['tanggal']:<10} | "
                  f"{p['biaya']:>10,}")
        print("-" * 58)
        print(f"Total tunggakan: Rp{hitung_total_tunggakan(belum):,} "
              f"({len(belum)} pasien)")


def main() -> None:
    """Fungsi utama untuk menjalankan siklus menu aplikasi konsol.

    Returns:
        None
    """
    data = muat_data(NAMA_FILE)
    try:
        while True:
            print("\n--- MENU UTAMA KLINIK ---")
            print("1. Tampilkan Semua Pasien")
            print("2. Tambah Pasien")
            print("3. Cari Pasien")
            print("4. Ubah Data Pasien")
            print("5. Hapus Pasien")
            print("6. Laporan Klinik")
            print("0. Keluar")
            pilihan = input("Pilih menu (0-6): ").strip()

            if pilihan == "1":
                tampilkan_tabel(data)
            elif pilihan == "2":
                tambah_pasien(data)
            elif pilihan == "3":
                cari_pasien(data)
            elif pilihan == "4":
                ubah_pasien(data)
            elif pilihan == "5":
                hapus_pasien(data)
            elif pilihan == "6":
                tampilkan_laporan(data)
            elif pilihan == "0":
                simpan_data(NAMA_FILE, data)
                print("Data berhasil disimpan. Program selesai.")
                break
            else:
                print("[Galat] Pilihan menu tidak tersedia. Silakan coba lagi.")
    except (EOFError, KeyboardInterrupt):
        simpan_data(NAMA_FILE, data)
        print("\n[Info] Masukan dihentikan. Data disimpan, program selesai.")


if __name__ == "__main__":
    main()
