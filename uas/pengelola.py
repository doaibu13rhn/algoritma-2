"""Modul pengelola: logika bisnis pengelolaan data mahasiswa (CRUD, cari, urut)."""
import algoritma
import file_handler
from mahasiswa import Mahasiswa


class PengelolaMahasiswa:
    """Mengelola kumpulan objek Mahasiswa."""

    def __init__(self):
        self.__daftar, self.data_rusak = file_handler.muat_data()
        self.__ada_perubahan = False

    @property
    def ada_perubahan(self):
        """True jika ada perubahan yang belum disimpan ke file."""
        return self.__ada_perubahan

    def semua_data(self):
        return list(self.__daftar)

    def jumlah_data(self):
        return len(self.__daftar)

    def cari_nim(self, nim):
        """Cari mahasiswa berdasarkan NIM dengan Binary Search. Mengembalikan objek / None."""
        # Binary Search butuh data terurut -> urutkan salinan berdasarkan NIM
        terurut = algoritma.merge_sort(self.__daftar, kunci=lambda m: m.nim)
        indeks = algoritma.binary_search_nim(terurut, nim)
        return terurut[indeks] if indeks != -1 else None

    def tambah(self, nim, nama, program_studi, semester, ipk):
        """Tambah data baru. Melempar ValueError jika data tidak valid atau NIM duplikat."""
        mahasiswa_baru = Mahasiswa(nim, nama, program_studi, semester, ipk)
        if self.cari_nim(mahasiswa_baru.nim) is not None:
            raise ValueError(f"NIM {mahasiswa_baru.nim} sudah terdaftar.")
        self.__daftar.append(mahasiswa_baru)
        self.__ada_perubahan = True
        return mahasiswa_baru

    def urutkan_nama(self, menurun=False):
        """Urutkan data berdasarkan nama memakai Merge Sort (tidak peka huruf besar/kecil)."""
        self.__daftar = algoritma.merge_sort(
            self.__daftar, kunci=lambda m: m.nama.lower(), menurun=menurun
        )
        self.__ada_perubahan = True

    def edit(self, nim, nama=None, program_studi=None, semester=None, ipk=None):
        """Ubah data mahasiswa. Nilai None berarti tidak diubah."""
        mahasiswa = self.cari_nim(nim)
        if mahasiswa is None:
            return False
        # Simpan nilai lama agar bisa dikembalikan bila ada input yang tidak valid
        lama = mahasiswa.to_dict()
        try:
            if nama is not None:
                mahasiswa.nama = nama
            if program_studi is not None:
                mahasiswa.program_studi = program_studi
            if semester is not None:
                mahasiswa.semester = semester
            if ipk is not None:
                mahasiswa.ipk = ipk
        except ValueError:
            mahasiswa.nama = lama["nama"]
            mahasiswa.program_studi = lama["program_studi"]
            mahasiswa.semester = lama["semester"]
            mahasiswa.ipk = lama["ipk"]
            raise
        self.__ada_perubahan = True
        return True

    def hapus(self, nim):
        mahasiswa = self.cari_nim(nim)
        if mahasiswa is None:
            return False
        self.__daftar.remove(mahasiswa)
        self.__ada_perubahan = True
        return True

    def simpan(self):
        berhasil = file_handler.simpan_data(self.__daftar)
        if berhasil:
            self.__ada_perubahan = False
        return berhasil