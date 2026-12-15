# Fungsi bantu untuk memformat titik desimal menjadi koma (sesuai format Tabel IV)
def fmt(nilai, desimal):
    return f"{nilai:.{desimal}f}".replace(".", ",")

# =========================================================================
# 1. INPUT PARAMETER TETAP, VARIASI TEMPERATUR, DAN DATA FLUIDA
# =========================================================================
g  = 9.81   # Percepatan gravitasi (m/s^2)
h  = 2.5    # Ketinggian fluida pada Tabel IV (m)
T0 = 20     # Temperatur acuan (°C)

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
# 2. RINCIAN PERHITUNGAN TIAP VARIASI (P(T), Delta P, dan Delta P %)
# =========================================================================
print("=" * 82)
print(f"RINCIAN PERHITUNGAN TEKANAN P (kPa) PADA h = {fmt(h, 1)} m & PENURUNAN TEKANAN")
print("Rumus: P(T) = [rho(T) * g * h] / 1000  |  Delta P = P(80 °C) - P(20 °C)")
print("=" * 82)

for rho0, beta in data_fluida:
    daftar_P = {}
    rincian_suhu = []
    
    for T in variasi_T:
        rho_T = rho0 / (1.0 + beta * (T - T0))
        P_kpa = (rho_T * g * h) / 1000.0
        daftar_P[T] = round(P_kpa, 2)
        rincian_suhu.append(f"T={T}°C -> {fmt(daftar_P[T], 2)}")
        
    delta_P = daftar_P[80] - daftar_P[20]
    delta_P_persen = (delta_P / daftar_P[20]) * 100.0
    
    print(f"rho0={rho0} | " + " | ".join(rincian_suhu) +
          f" || dP={fmt(delta_P, 2)} kPa ({fmt(delta_P_persen, 1)}%)")

print()

# =========================================================================
# 3. MENAMPILKAN OUTPUT MATRIKS TABEL IV DI TERMINAL
# =========================================================================
print("=" * 82)
print(f"{'TABEL IV: TEKANAN P (kPa) PADA h = 2,5 m UNTUK VARIASI TEMPERATUR':^82}")
print("=" * 82)

# Header kolom
header_suhu = "".join(f"{f'{T} °C':^10}" for T in variasi_T)
print(f"{'rho0':^8} |{header_suhu}| {'Delta P (kPa)':^15} | {'Delta P (%)':^13}")
print("-" * 82)

# Isi baris matriks perhitungan
for rho0, beta in data_fluida:
    daftar_P = {}
    sel_tekanan = ""
    
    for T in variasi_T:
        rho_T = rho0 / (1.0 + beta * (T - T0))
        P_bulat = round((rho_T * g * h) / 1000.0, 2)
        daftar_P[T] = P_bulat
        sel_tekanan += f"{fmt(P_bulat, 2):^10}"
        
    delta_P = daftar_P[80] - daftar_P[20]
    delta_P_persen = (delta_P / daftar_P[20]) * 100.0
    
    print(f"{rho0:^8} |{sel_tekanan}| {fmt(delta_P, 2):^15} | {fmt(delta_P_persen, 1):^13}")

print("-" * 82)
print(f"{'Delta P = P(80 °C) - P(20 °C).':^82}")
print("=" * 82)