import math

# Fungsi bantu untuk memformat titik desimal menjadi koma (sesuai format Tabel I)
def fmt(nilai, desimal):
    return f"{nilai:.{desimal}f}".replace(".", ",")

# 1. INPUT PARAMETER TETAP (GEOMETRI & KONDISI ACUAN)

D1 = 2.0        # Diameter tangki (m)
D2 = 0.25       # Diameter pipa outlet (m)
v2 = 2.0        # Kecepatan aliran di pipa (m/s)
g  = 9.81       # Percepatan gravitasi (m/s^2)
T0 = 20         # Temperatur acuan (°C)

# 2. PERHITUNGAN LUAS PENAMPANG, DEBIT (Q), DAN KECEPATAN PERMUKAAN (v1)

A1 = 0.25 * math.pi * (D1 ** 2)   # Luas penampang tangki (m^2)
A2 = 0.25 * math.pi * (D2 ** 2)   # Luas penampang pipa (m^2)
Q  = A2 * v2                      # Debit volumetrik (m^3/s)
Q_liter = Q * 1000                # Konversi debit ke L/s
v1 = Q / A1                       # Kecepatan turun permukaan fluida (m/s)

# 3. IDENTITAS VARIASI DATA

variasi_rho0 = [800, 850, 900, 950, 998]     # Massa jenis awal (kg/m^3)
variasi_h    = [0.5, 1.0, 1.5, 2.0, 2.5]     # Ketinggian fluida (m)
variasi_T    = [20, 40, 60, 80]              # Temperatur fluida (°C)

total_data = len(variasi_rho0) * len(variasi_h) * len(variasi_T)


# 4. MENAMPILKAN RINCIAN RUMUS & OUTPUT TABEL I DI TERMINAL

print("=" * 74)
print("RINCIAN PERHITUNGAN KECEPATAN & DEBIT ALIRAN")
print("=" * 74)
print(f"Luas Tangki (A1)         = 1/4 * pi * ({D1})^2 = {fmt(A1, 4)} m^2")
print(f"Luas Pipa (A2)           = 1/4 * pi * ({D2})^2 = {fmt(A2, 4)} m^2")
print(f"Debit Aliran (Q)         = A2 * v2 = {fmt(Q, 4)} m^3/s ({fmt(Q_liter, 2)} L/s)")
print(f"Kecepatan Permukaan (v1) = Q / A1  = {fmt(v1, 5)} m/s")
print(f"Identitas Variasi        = {len(variasi_rho0)} jenis fluida x {len(variasi_h)} ketinggian x {len(variasi_T)} suhu = {total_data} kombinasi\n")

# Susun string variasi bertanda titik koma (;) seperti pada Tabel I
str_rho0 = "; ".join(str(r) for r in variasi_rho0) + " kg/m^3"
str_h    = "; ".join(fmt(k, 1) for k in variasi_h) + " m"
str_T    = "; ".join(str(t) for t in variasi_T) + " °C"

baris_tabel_1 = [
    ("Diameter tangki D1 / luas A1", f"{fmt(D1, 1)} m / {fmt(A1, 4)} m^2"),
    ("Diameter pipa D2 / luas A2",   f"{fmt(D2, 2)} m / {fmt(A2, 4)} m^2"),
    ("Kecepatan di pipa v2",         f"{fmt(v2, 1)} m/s"),
    ("Kecepatan permukaan v1",       f"{fmt(v1, 5)} m/s"),
    ("Debit Q",                      f"{fmt(Q, 4)} m^3/s ({fmt(Q_liter, 2)} L/s)"),
    ("Gravitasi g",                  f"{fmt(g, 2)} m/s^2"),
    ("Temperatur acuan T0",          f"{T0} °C"),
    ("Massa jenis awal rho0",        str_rho0),
    ("Ketinggian h",                 str_h),
    ("Temperatur T",                 str_T),
]

print("=" * 74)
print(f"{'TABEL I: PARAMETER TETAP DAN VARIASI':^74}")
print("=" * 74)
print(f"{'Parameter':<34} | {'Nilai':<37}")
print("-" * 74)
for parameter, nilai in baris_tabel_1:
    print(f"{parameter:<34} | {nilai:<37}")
print("=" * 74)