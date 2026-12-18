"""Modul validator: validasi input memakai Regular Expression (Regex)."""
import re

# NIM: hanya angka, tepat 12 digit
POLA_NIM = re.compile(r"^\d{12}$")
# Nama / Prodi: hanya huruf dan spasi (spasi tidak boleh di awal/akhir atau ganda)
POLA_HURUF_SPASI = re.compile(r"^[A-Za-z]+(?: [A-Za-z]+)*$")

SEMESTER_MIN, SEMESTER_MAX = 1, 14
IPK_MIN, IPK_MAX = 0.0, 4.0


def validasi_nim(nim):
    """Pastikan NIM berupa 12 digit angka. Mengembalikan NIM yang sudah dirapikan."""
    nim = str(nim).strip()
    if not POLA_NIM.match(nim):
        raise ValueError("NIM harus berupa angka sebanyak 12 digit.")
    return nim


def validasi_nama(nama):
    """Pastikan nama hanya berisi huruf dan spasi."""
    nama = " ".join(str(nama).split())  # rapikan spasi berlebih
    if not POLA_HURUF_SPASI.match(nama):
        raise ValueError("Nama hanya boleh berisi huruf dan spasi.")
    return nama


def validasi_prodi(prodi):
    """Pastikan program studi hanya berisi huruf dan spasi."""
    prodi = " ".join(str(prodi).split())
    if not POLA_HURUF_SPASI.match(prodi):
        raise ValueError("Program studi hanya boleh berisi huruf dan spasi.")
    return prodi


def validasi_semester(semester):
    """Pastikan semester berupa bilangan bulat dalam rentang yang wajar."""
    try:
        semester = int(semester)
    except (ValueError, TypeError):
        raise ValueError("Semester harus berupa angka bulat.")
    if not SEMESTER_MIN <= semester <= SEMESTER_MAX:
        raise ValueError(f"Semester harus antara {SEMESTER_MIN} sampai {SEMESTER_MAX}.")
    return semester


def validasi_ipk(ipk):
    """Pastikan IPK berupa angka desimal 0.00 - 4.00 (koma boleh dipakai)."""
    try:
        ipk = float(str(ipk).replace(",", "."))
    except (ValueError, TypeError):
        raise ValueError("IPK harus berupa angka (contoh: 3.75).")
    if not IPK_MIN <= ipk <= IPK_MAX:
        raise ValueError(f"IPK harus antara {IPK_MIN:.2f} sampai {IPK_MAX:.2f}.")
    return round(ipk, 2)