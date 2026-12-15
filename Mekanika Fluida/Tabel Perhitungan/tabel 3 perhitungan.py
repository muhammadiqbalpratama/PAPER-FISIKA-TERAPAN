# Fungsi bantu untuk memformat titik desimal menjadi koma (sesuai format Tabel III)
def fmt(nilai, desimal):
    return f"{nilai:.{desimal}f}".replace(".", ",")

# =========================================================================
# 1. INPUT PARAMETER ACUAN, VARIASI TEMPERATUR, DAN KOEFISIEN MUAI (BETA)
# =========================================================================
T0 = 20  # Temperatur acuan (°C)
variasi_T = [20, 40, 60, 80]  # Variasi temperatur (°C)

# Pasangan massa jenis awal rho0 (kg/m^3) dan koefisien muai volume beta (1/°C)
data_fluida = [
    (800, 9.50e-4),
    (850, 8.00e-4),
    (900, 7.50e-4),
    (950, 6.50e-4),
    (998, 2.07e-4),
]

# =========================================================================
# 2. RINCIAN PERHITUNGAN TIAP VARIASI (rho(T) = rho0 / (1 + beta*(T - T0)))
# =========================================================================
print("=" * 74)
print("RINCIAN PERHITUNGAN MASSA JENIS TERHADAP TEMPERATUR rho(T)")
print("Rumus: rho(T) = rho0 / [1 + beta * (T - T0)]")
print("=" * 74)

for rho0, beta in data_fluida:
    beta_tampil = fmt(beta * 1e4, 2)  # Konversi ke satuan 10^-4 /°C
    hasil_suhu = []
    for T in variasi_T:
        rho_T = rho0 / (1.0 + beta * (T - T0))
        hasil_suhu.append(f"T={T}°C -> {fmt(rho_T, 2)}")
    print(f"rho0={rho0} (beta={beta_tampil}e-4) | " + " | ".join(hasil_suhu))

print()

# =========================================================================
# 3. MENAMPILKAN OUTPUT MATRIKS TABEL III DI TERMINAL
# =========================================================================
print("=" * 74)
print(f"{'TABEL III: MASSA JENIS rho(T) (kg/m^3) DAN KOEFISIEN MUAI VOLUME beta':^74}")
print("=" * 74)

# Header kolom
header_suhu = "".join(f"{f'{T} °C':^11}" for T in variasi_T)
print(f"{'rho0':^8} |{header_suhu}| {'beta (10^-4/°C)':^17}")
print("-" * 74)

# Isi baris matriks perhitungan
for rho0, beta in data_fluida:
    sel_rho = ""
    for T in variasi_T:
        rho_T = rho0 / (1.0 + beta * (T - T0))
        sel_rho += f"{fmt(rho_T, 2):^11}"
    beta_kolom = fmt(beta * 1e4, 2)
    print(f"{rho0:^8} |{sel_rho}| {beta_kolom:^17}")

print("=" * 74)