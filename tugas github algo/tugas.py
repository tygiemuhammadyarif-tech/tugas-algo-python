# Meminta input dari pengguna
x = int(input("Masukkan jumlah hari (x): "))

# Proses perhitungan
tahun = x // 365
sisa_hari = x % 365
bulan = sisa_hari // 30
hari = sisa_hari % 30

# Menampilkan keluaran
print(f"Keluaran: ({tahun} tahun, {bulan} bulan, {hari} hari)")