# Data nama
nama = "NUR INDRIANI"

# Ubah jadi array dan urutkan
data =['N','U','R','I','N','D','R','I','A','N','I']
data.sort()
print("Data setelah diurutkan:", data)

# Nilai yang dicari
cari = 'A'

# Binary Search
kiri = 0
kanan = len(data) - 1
ditemukan = False 
while kiri <= kanan:
    tengah = (kiri + kanan) // 2

    if data[tengah] == cari:
        ditemukan = True
        print("Huruf A ditemukan di index ke-", tengah)
        break
    elif data[tengah] < cari:
        kiri = tengah + 1
    else:
        kanan = tengah - 1

if not ditemukan:
    print("Huruf A tidak ditemukan")