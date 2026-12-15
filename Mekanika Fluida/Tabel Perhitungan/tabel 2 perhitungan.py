# Fungsi bantu untuk memformat titik desimal menjadi koma (sesuai format Tabel II)
def fmt(nilai, desimal):
    return f"{nilai:.{desimal}f}".replace(".", ",")

# =========================================================================
# 1. INPUT PARAMETER ACUAN & VARIASI DATA
# =========================================================================
g  = 9.81                                 # Percepatan gravitasi (m/s^2)
T0 = 20                                   # Temperatur acuan (°C)

variasi_rho0 = [800, 850, 900, 950, 998]  # Kolom: Massa jenis awal (kg/m^3)
variasi_h    = [0.5, 1.0, 1.5, 2.0, 2.5]  # Baris: Ketinggian fluida (m)

# =========================================================================
# 2. RINCIAN PERHITUNGAN TIAP VARIASI (P = rho0 * g * h / 1000)
# =========================================================================
print("=" * 68)
print(f"RINCIAN PERHITUNGAN TEKANAN PADA T = {T0} °C (rho = rho0)")
print("Rumus: P (kPa) = (rho0 * g * h) / 1000")
print("=" * 68)

for h in variasi_h:
    rincian_baris = []
    for rho0 in variasi_rho0:
        P_kpa = (rho0 * g * h) / 1000.0
        rincian_baris.append(f"rho={rho0} -> {fmt(P_kpa, 2)} kPa")
    print(f"h = {fmt(h, 1)} m | " + " | ".join(rincian_baris))

print()

# =========================================================================
# 3. MENAMPILKAN OUTPUT MATRIKS TABEL II DI TERMINAL
# =========================================================================
print("=" * 68)
print(f"{'TABEL II: TEKANAN P (kPa) PADA T = 20 °C UNTUK VARIASI rho0 DAN h':^68}")
print("=" * 68)

# Header kolom (h dan variasi rho0)
header_kolom = f"{'h (m)':^10} |" + "".join(f"{rho0:^11}" for rho0 in variasi_rho0)
print(header_kolom)
print("-" * 68)

# Isi baris matriks perhitungan
for h in variasi_h:
    sel_nilai = ""
    for rho0 in variasi_rho0:
        P_kpa = (rho0 * g * h) / 1000.0
        sel_nilai += f"{fmt(P_kpa, 2):^11}"
    print(f"{fmt(h, 1):^10} |{sel_nilai}")

print("-" * 68)
print(f"{'Kolom menunjukkan rho0 (kg/m^3).':^68}")
print("=" * 68)