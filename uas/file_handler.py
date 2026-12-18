"""Modul file_handler: membaca dan menyimpan data mahasiswa ke file (File I/O)."""
import json
import os

from mahasiswa import Mahasiswa

FOLDER_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
FILE_DATA = os.path.join(FOLDER_DATA, "mahasiswa.json")


def muat_data(path_file=FILE_DATA):
    """Baca data dari file. Mengembalikan (daftar_mahasiswa, jumlah_data_rusak)."""
    daftar = []
    data_rusak = 0
    try:
        with open(path_file, "r", encoding="utf-8") as file:
            isi = json.load(file)
    except FileNotFoundError:
        return daftar, data_rusak  # file belum ada -> mulai dari data kosong
    except json.JSONDecodeError:
        print("[PERINGATAN] File data rusak, program dimulai dengan data kosong.")
        return daftar, data_rusak

    for item in isi:
        try:
            daftar.append(Mahasiswa.from_dict(item))
        except (ValueError, KeyError, TypeError):
            data_rusak += 1  # lewati record yang tidak valid
    return daftar, data_rusak


def simpan_data(daftar, path_file=FILE_DATA):
    """Simpan seluruh data mahasiswa ke file. Mengembalikan True jika berhasil."""
    try:
        os.makedirs(os.path.dirname(path_file), exist_ok=True)
        with open(path_file, "w", encoding="utf-8") as file:
            json.dump([m.to_dict() for m in daftar], file, indent=4, ensure_ascii=False)
        return True
    except OSError as error:
        print(f"[ERROR] Gagal menyimpan file: {error}")
        return False