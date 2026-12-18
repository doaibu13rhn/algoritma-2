"""Program utama: Aplikasi Pengelolaan Data Mahasiswa (menu & interaksi pengguna)."""
import validator
from pengelola import PengelolaMahasiswa

GARIS = "=" * 78


def tampilkan_menu():
    print(f"\n{GARIS}")
    print("      APLIKASI PENGELOLAAN DATA MAHASISWA")
    print(GARIS)
    print(" 1. Tambah Data Mahasiswa")
    print(" 2. Tampilkan Seluruh Data")
    print(" 3. Cari Data Mahasiswa berdasarkan NIM (Binary Search)")
    print(" 4. Urutkan Data Mahasiswa berdasarkan Nama (Merge Sort)")
    print(" 5. Edit Data Mahasiswa")
    print(" 6. Hapus Data Mahasiswa")
    print(" 7. Simpan Data ke File")
    print(" 8. Keluar")
    print(GARIS)


def tampilkan_tabel(daftar):
    """Cetak daftar mahasiswa dalam bentuk tabel rapi."""
    if not daftar:
        print("Data mahasiswa masih kosong.")
        return
    print("-" * 78)
    print(f"{'No':<4}{'NIM':<14}{'Nama':<25}{'Program Studi':<20}{'Smt':<5}{'IPK':<5}")
    print("-" * 78)
    for nomor, m in enumerate(daftar, start=1):
        print(f"{nomor:<4}{m.nim:<14}{m.nama[:23]:<25}{m.program_studi[:18]:<20}"
              f"{m.semester:<5}{m.ipk:<5.2f}")
    print("-" * 78)
    print(f"Total: {len(daftar)} mahasiswa")


def minta_input(label, fungsi_validasi, boleh_kosong=False):
    """Ulangi permintaan input sampai valid (exception handling dengan try-except)."""
    while True:
        nilai = input(f"{label}: ").strip()
        if boleh_kosong and nilai == "":
            return None
        try:
            return fungsi_validasi(nilai)
        except ValueError as error:
            print(f"  [!] {error} Silakan coba lagi.")


def menu_tambah(pengelola):
    print("\n--- TAMBAH DATA MAHASISWA ---")
    while True:
        nim = minta_input("NIM (12 digit)", validator.validasi_nim)
        if pengelola.cari_nim(nim) is None:
            break
        print("  [!] NIM sudah terdaftar. Gunakan NIM lain.")
    nama = minta_input("Nama", validator.validasi_nama)
    prodi = minta_input("Program Studi", validator.validasi_prodi)
    semester = minta_input("Semester (1-14)", validator.validasi_semester)
    ipk = minta_input("IPK (0.00-4.00)", validator.validasi_ipk)
    try:
        pengelola.tambah(nim, nama, prodi, semester, ipk)
        print("Data berhasil ditambahkan. (Jangan lupa simpan lewat menu 7)")
    except ValueError as error:
        print(f"[ERROR] {error}")


def menu_tampilkan(pengelola):
    print("\n--- SELURUH DATA MAHASISWA ---")
    tampilkan_tabel(pengelola.semua_data())


def menu_cari(pengelola):
    print("\n--- CARI MAHASISWA BERDASARKAN NIM ---")
    nim = minta_input("Masukkan NIM", validator.validasi_nim)
    hasil = pengelola.cari_nim(nim)
    if hasil is None:
        print(f"Mahasiswa dengan NIM {nim} tidak ditemukan.")
    else:
        print("Data ditemukan:")
        tampilkan_tabel([hasil])


def menu_urutkan(pengelola):
    print("\n--- URUTKAN DATA BERDASARKAN NAMA (MERGE SORT) ---")
    print("1. A - Z (menaik)")
    print("2. Z - A (menurun)")
    pilihan = input("Pilih urutan [1/2]: ").strip()
    if pilihan not in ("1", "2"):
        print("Pilihan tidak valid.")
        return
    pengelola.urutkan_nama(menurun=(pilihan == "2"))
    print("Data berhasil diurutkan:")
    tampilkan_tabel(pengelola.semua_data())


def menu_edit(pengelola):
    print("\n--- EDIT DATA MAHASISWA ---")
    nim = minta_input("Masukkan NIM yang akan diedit", validator.validasi_nim)
    mahasiswa = pengelola.cari_nim(nim)
    if mahasiswa is None:
        print(f"Mahasiswa dengan NIM {nim} tidak ditemukan.")
        return
    print("Data saat ini:")
    tampilkan_tabel([mahasiswa])
    print("(Kosongkan input dan tekan Enter jika tidak ingin mengubah)")
    nama = minta_input("Nama baru", validator.validasi_nama, boleh_kosong=True)
    prodi = minta_input("Program Studi baru", validator.validasi_prodi, boleh_kosong=True)
    semester = minta_input("Semester baru", validator.validasi_semester, boleh_kosong=True)
    ipk = minta_input("IPK baru", validator.validasi_ipk, boleh_kosong=True)
    try:
        pengelola.edit(nim, nama, prodi, semester, ipk)
        print("Data berhasil diubah. (Jangan lupa simpan lewat menu 7)")
    except ValueError as error:
        print(f"[ERROR] {error}")


def menu_hapus(pengelola):
    print("\n--- HAPUS DATA MAHASISWA ---")
    nim = minta_input("Masukkan NIM yang akan dihapus", validator.validasi_nim)
    mahasiswa = pengelola.cari_nim(nim)
    if mahasiswa is None:
        print(f"Mahasiswa dengan NIM {nim} tidak ditemukan.")
        return
    tampilkan_tabel([mahasiswa])
    konfirmasi = input("Yakin ingin menghapus? [y/n]: ").strip().lower()
    if konfirmasi == "y":
        pengelola.hapus(nim)
        print("Data berhasil dihapus. (Jangan lupa simpan lewat menu 7)")
    else:
        print("Penghapusan dibatalkan.")


def menu_simpan(pengelola):
    if pengelola.simpan():
        print("Data berhasil disimpan ke file.")


def menu_keluar(pengelola):
    """Mengembalikan True jika program boleh ditutup."""
    if pengelola.ada_perubahan:
        jawab = input("Ada perubahan yang belum disimpan. Simpan dulu? [y/n]: ").strip().lower()
        if jawab == "y":
            pengelola.simpan()
            print("Data berhasil disimpan.")
    print("Terima kasih. Program selesai.")
    return True


def main():
    pengelola = PengelolaMahasiswa()
    if pengelola.data_rusak:
        print(f"[PERINGATAN] {pengelola.data_rusak} data di file tidak valid dan dilewati.")
    print(f"{pengelola.jumlah_data()} data mahasiswa dimuat dari file.")

    aksi = {
        "1": menu_tambah,
        "2": menu_tampilkan,
        "3": menu_cari,
        "4": menu_urutkan,
        "5": menu_edit,
        "6": menu_hapus,
        "7": menu_simpan,
    }

    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu [1-8]: ").strip()
        if pilihan == "8":
            if menu_keluar(pengelola):
                break
        elif pilihan in aksi:
            aksi[pilihan](pengelola)
        else:
            print("Pilihan tidak valid. Masukkan angka 1-8.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram dihentikan.")