"""Modul algoritma: Binary Search dan Merge Sort (diimplementasikan manual)."""


def merge_sort(daftar, kunci, menurun=False):
    """Urutkan list dengan Merge Sort. Mengembalikan list baru.

    kunci   : fungsi yang mengambil nilai pembanding dari sebuah elemen
    menurun : True untuk urutan Z-A / besar-ke-kecil
    """
    if len(daftar) <= 1:
        return daftar[:]

    tengah = len(daftar) // 2
    kiri = merge_sort(daftar[:tengah], kunci, menurun)
    kanan = merge_sort(daftar[tengah:], kunci, menurun)
    return _gabung(kiri, kanan, kunci, menurun)


def _gabung(kiri, kanan, kunci, menurun):
    """Gabungkan dua list yang sudah terurut menjadi satu list terurut."""
    hasil = []
    i = j = 0
    while i < len(kiri) and j < len(kanan):
        nilai_kiri, nilai_kanan = kunci(kiri[i]), kunci(kanan[j])
        ambil_kiri = nilai_kiri >= nilai_kanan if menurun else nilai_kiri <= nilai_kanan
        if ambil_kiri:
            hasil.append(kiri[i])
            i += 1
        else:
            hasil.append(kanan[j])
            j += 1
    hasil.extend(kiri[i:])
    hasil.extend(kanan[j:])
    return hasil


def binary_search_nim(daftar_terurut_nim, nim_dicari):
    """Cari NIM dengan Binary Search.

    Syarat: daftar sudah terurut naik berdasarkan NIM.
    Mengembalikan indeks data, atau -1 jika tidak ditemukan.
    """
    kiri, kanan = 0, len(daftar_terurut_nim) - 1
    while kiri <= kanan:
        tengah = (kiri + kanan) // 2
        nim_tengah = daftar_terurut_nim[tengah].nim
        if nim_tengah == nim_dicari:
            return tengah
        if nim_tengah < nim_dicari:
            kiri = tengah + 1
        else:
            kanan = tengah - 1
    return -1