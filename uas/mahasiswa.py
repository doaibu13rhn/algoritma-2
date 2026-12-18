"""Modul mahasiswa: class Mahasiswa dengan enkapsulasi (atribut private + getter/setter)."""
import validator


class Mahasiswa:
    """Merepresentasikan satu data mahasiswa."""

    def __init__(self, nim, nama, program_studi, semester, ipk):
        # Memakai setter agar setiap nilai langsung tervalidasi
        self.nim = nim
        self.nama = nama
        self.program_studi = program_studi
        self.semester = semester
        self.ipk = ipk

    # ---------- NIM ----------
    @property
    def nim(self):
        return self.__nim

    @nim.setter
    def nim(self, nilai):
        self.__nim = validator.validasi_nim(nilai)

    # ---------- Nama ----------
    @property
    def nama(self):
        return self.__nama

    @nama.setter
    def nama(self, nilai):
        self.__nama = validator.validasi_nama(nilai)

    # ---------- Program Studi ----------
    @property
    def program_studi(self):
        return self.__program_studi

    @program_studi.setter
    def program_studi(self, nilai):
        self.__program_studi = validator.validasi_prodi(nilai)

    # ---------- Semester ----------
    @property
    def semester(self):
        return self.__semester

    @semester.setter
    def semester(self, nilai):
        self.__semester = validator.validasi_semester(nilai)

    # ---------- IPK ----------
    @property
    def ipk(self):
        return self.__ipk

    @ipk.setter
    def ipk(self, nilai):
        self.__ipk = validator.validasi_ipk(nilai)

    # ---------- Konversi dari/ke dictionary (untuk file JSON) ----------
    def to_dict(self):
        return {
            "nim": self.nim,
            "nama": self.nama,
            "program_studi": self.program_studi,
            "semester": self.semester,
            "ipk": self.ipk,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["nim"],
            data["nama"],
            data["program_studi"],
            data["semester"],
            data["ipk"],
        )

    def __str__(self):
        return (f"{self.nim} | {self.nama} | {self.program_studi} | "
                f"Semester {self.semester} | IPK {self.ipk:.2f}")