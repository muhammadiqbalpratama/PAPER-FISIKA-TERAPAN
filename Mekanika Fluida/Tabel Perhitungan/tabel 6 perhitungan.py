# Fungsi bantu untuk memformat titik desimal menjadi koma (sesuai format Tabel VI)
def fmt(nilai, desimal):
    return f"{nilai:.{desimal}f}".replace(".", ",")

# =========================================================================
# 1. INPUT PARAMETER KALIBRASI, TEMPERATUR UJI, DAN VARIASI DATA
# =========================================================================
T0    = 20  # Temperatur kalibrasi sensor (°C)
T_uji = 80  # Temperatur operasi fluida (°C)

variasi_h = [0.5, 1.0, 1.5, 2.0, 2.5]  # Variasi ketinggian sebenarnya (m)

# Pasangan massa jenis awal rho0 (kg/m^3) dan koefisien muai volume beta (1/°C)
data_fluida = [
    (800, 9.50e-4),
    (850, 8.00e-4),
    (900, 7.50e-4),
    (950, 6.50e-4),
    (998, 2.07e-4),
]

# =========================================================================
# 2. RINCIAN PERHITUNGAN GALAT LEVEL e_h (mm) DAN GALAT RELATIF e_h/h (%)
# =========================================================================
print("=" * 78)
print("RINCIAN PERHITUNGAN GALAT LEVEL TERBACA e_h (mm) PADA T = 80 °C")
print("Rumus: h_baca = [rho(80)/rho0] * h  |  e_h (mm) = (h_baca - h) * 1000")
print("=" * 78)

for rho0, beta in data_fluida:
    # Massa jenis pada 80 °C (dibulatkan 2 desimal sesuai Tabel III)
    rho_80 = round(rho0 / (1.0 + beta * (T_uji - T0)), 2)
    galat_relatif = ((rho_80 / rho0) - 1.0) * 100.0
    
    rincian_h = []
    for h in variasi_h:
        h_terbaca = (rho_80 / rho0) * h
        e_h_mm = (h_terbaca - h) * 1000.0
        rincian_h.append(f"h={fmt(h, 1)}m->{fmt(e_h_mm, 1)}mm")
        
    print(f"rho0={rho0} | " + " | ".join(rincian_h) + f" || e_h/h={fmt(galat_relatif, 2)}%")

print()

# =========================================================================
# 3. MENAMPILKAN OUTPUT MATRIKS TABEL VI DI TERMINAL
# =========================================================================
print("=" * 78)
print(f"{'TABEL VI: GALAT LEVEL TERBACA e_h (mm) PADA 80 °C (KALIBRASI 20 °C)':^78}")
print("=" * 78)

# Header kolom
header_h = "".join(f"{f'{fmt(h, 1)} m':^10}" for h in variasi_h)
print(f"{'rho0':^8} |{header_h}| {'e_h/h (%)':^13}")
print("-" * 78)

# Isi baris matriks perhitungan
for rho0, beta in data_fluida:
    rho_80 = round(rho0 / (1.0 + beta * (T_uji - T0)), 2)
    galat_relatif = ((rho_80 / rho0) - 1.0) * 100.0
    
    sel_galat = ""
    for h in variasi_h:
        h_terbaca = (rho_80 / rho0) * h
        e_h_mm = (h_terbaca - h) * 1000.0
        sel_galat += f"{fmt(e_h_mm, 1):^10}"
        
    print(f"{rho0:^8} |{sel_galat}| {fmt(galat_relatif, 2):^13}")

print("=" * 78)