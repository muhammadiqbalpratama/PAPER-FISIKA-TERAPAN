import math

# Fungsi bantu untuk memformat titik desimal menjadi koma (sesuai format Tabel V)
def fmt(nilai, desimal):
    return f"{nilai:.{desimal}f}".replace(".", ",")

# =========================================================================
# 1. INPUT PARAMETER TETAP & VARIASI DATA
# =========================================================================
D1 = 2.0        # Diameter tangki (m)
D2 = 0.25       # Diameter pipa outlet (m)
v2 = 2.0        # Kecepatan aliran di pipa (m/s)
g  = 9.81       # Percepatan gravitasi (m/s^2)
T0 = 20         # Temperatur acuan (°C)

# Hitung kecepatan permukaan v1 dari persamaan kontinuitas
A1 = 0.25 * math.pi * (D1 ** 2)
A2 = 0.25 * math.pi * (D2 ** 2)
v1 = (A2 * v2) / A1

variasi_h = [0.5, 1.0, 1.5, 2.0, 2.5]  # Variasi ketinggian (m)

# Pasangan massa jenis awal rho0 (kg/m^3) dan koefisien muai volume beta (1/°C)
data_fluida = [
    (800, 9.50e-4),
    (850, 8.00e-4),
    (900, 7.50e-4),
    (950, 6.50e-4),
    (998, 2.07e-4),
]

# =========================================================================
# 2. RINCIAN PERHITUNGAN TEKANAN DINAMIS & PORSI TEKANAN STATIS
# =========================================================================
print("=" * 72)
print("RINCIAN PERHITUNGAN P_din (kPa) DAN PORSI P_stat / P (%)")
print("Rumus: P_din = (0,5 * rho(T) * v2^2) / 1000  |  P_stat/P = (P2_stat / P_tot) * 100%")
print("=" * 72)

for rho0, beta in data_fluida:
    rho_20 = rho0 / (1.0 + beta * (20 - T0))
    rho_80 = rho0 / (1.0 + beta * (80 - T0))
    
    P_din_20 = (0.5 * rho_20 * (v2 ** 2)) / 1000.0
    P_din_80 = (0.5 * rho_80 * (v2 ** 2)) / 1000.0
    
    # Hitung rasio porsi statis untuk tiap ketinggian h (bernilai sama pada semua suhu)
    rincian_h = []
    for h in variasi_h:
        P_hidro = (rho_20 * g * h) / 1000.0
        P_din1  = (0.5 * rho_20 * (v1 ** 2)) / 1000.0
        P_total = P_hidro + P_din1
        P2_stat = P_total - P_din_20
        persen_stat = (P2_stat / P_total) * 100.0
        rincian_h.append(f"h={fmt(h, 1)}m->{fmt(persen_stat, 1)}%")
        
    print(f"rho0={rho0} | P_din(20°C)={fmt(P_din_20, 2)}, P_din(80°C)={fmt(P_din_80, 2)} || "
          + " | ".join(rincian_h))

print()

# =========================================================================
# 3. MENAMPILKAN OUTPUT MATRIKS TABEL V DI TERMINAL
# =========================================================================
print("=" * 72)
print(f"{'TABEL V: TEKANAN DINAMIS P_din DAN PORSI TEKANAN STATIS P_stat / P':^72}")
print("=" * 72)

# Header dua tingkat sesuai format Tabel V
print(f"{'':^8} | {'P_din (kPa)':^18} | {'P_stat / P (%) pada h (m)':^40}")
header_h = "".join(f"{fmt(h, 1):^8}" for h in variasi_h)
print(f"{'rho0':^8} | {'20 °C':^9}{'80 °C':^9} | {header_h}")
print("-" * 72)

# Isi baris matriks perhitungan
for rho0, beta in data_fluida:
    rho_20 = rho0 / (1.0 + beta * (20 - T0))
    rho_80 = rho0 / (1.0 + beta * (80 - T0))
    
    P_din_20 = (0.5 * rho_20 * (v2 ** 2)) / 1000.0
    P_din_80 = (0.5 * rho_80 * (v2 ** 2)) / 1000.0
    
    sel_porsi = ""
    for h in variasi_h:
        P_hidro = (rho_20 * g * h) / 1000.0
        P_din1  = (0.5 * rho_20 * (v1 ** 2)) / 1000.0
        P_total = P_hidro + P_din1
        P2_stat = P_total - P_din_20
        persen_stat = (P2_stat / P_total) * 100.0
        sel_porsi += f"{fmt(persen_stat, 1):^8}"
        
    print(f"{rho0:^8} | {fmt(P_din_20, 2):^9}{fmt(P_din_80, 2):^9} | {sel_porsi}")

print("=" * 72)