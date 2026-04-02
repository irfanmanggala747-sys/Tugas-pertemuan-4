# input jumlah hari
total_hari = int(input("Masukkan jumlah hari: "))

# hitung tahun
tahun = total_hari // 365
sisa_hari = total_hari % 365

# hitung bulan
bulan = sisa_hari // 30
hari = sisa_hari % 30

# output
print("Hasil konversi:")
print("Tahun :", tahun)
print("Bulan :", bulan)
print("Hari  :", hari)