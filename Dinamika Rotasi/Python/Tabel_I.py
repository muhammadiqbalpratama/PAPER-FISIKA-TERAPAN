# ==============================================================================
# Table I: Parameter Fisis Sistem Belt Conveyor (Nilai Asumsi Perancangan)
# ==============================================================================

# 1. Definisi Variabel Parameter Fisis
R = 0.2  # Jari-jari puli (m)
m1 = 60.0  # Massa drive pulley - silinder baja pejal (kg)
m2 = 60.0  # Massa tail pulley - silinder baja pejal (kg)
m_sabuk = 20.0  # Massa sabuk karet industri (kg)
tau_motor = 84.0  # Torsi motor keluaran gearbox (N·m)
tau_gesek = 4.0  # Torsi gesek bantalan / asumsi rugi poros (N·m)
v_target = 12.0  # Kecepatan target operasi nominal (m/s)
g = 10.0  # Percepatan gravitasi / standar pembulatan (m/s²)

# 2. Struktur Data Tabel I
tabel_1 = [
    ("Jari-jari puli", "R", "0,2 m", "Asumsi perancangan"),
    ("Massa drive pulley", "m1", "60 kg", "Silinder baja pejal"),
    ("Massa tail pulley", "m2", "60 kg", "Silinder baja pejal"),
    ("Massa sabuk", "m_sabuk", "20 kg", "Sabuk karet industri"),
    ("Torsi motor", "τ_motor", "84 N m", "Keluaran gearbox"),
    ("Torsi gesek bantalan", "τ_gesek", "4 N m", "Asumsi rugi poros"),
    ("Kecepatan target", "v_target", "12 m/s", "Operasi nominal"),
    ("Percepatan gravitasi", "g", "10 m/s²", "Standar pembulatan"),
]


def tampilkan_tabel_1():
  print("=" * 72)
  print("Table I".center(72))
  print(
      "PARAMETER FISIS SISTEM BELT CONVEYOR (NILAI ASUMSI PERANCANGAN)".center(
          72
      )
  )
  print("=" * 72)
  print(f"{'Parameter':<24} {'Simbol':<10} {'Nilai':<12} {'Keterangan':<24}")
  print("-" * 72)
  for param, simbol, nilai, ket in tabel_1:
    print(f"{param:<24} {simbol:<10} {nilai:<12} {ket:<24}")
  print("=" * 72)


def hitung_karakteristik_dasar():
  # Momen inersia masing-masing puli silinder baja pejal: I = 1/2 * m * R^2
  I1 = 0.5 * m1 * (R**2)
  I2 = 0.5 * m2 * (R**2)

  # Massa ekuivalen sistem tanpa beban (sabuk + inersia rotasi kedua puli)
  m_eq_sistem = m_sabuk + (I1 + I2) / (R**2)

  # Torsi bersih dan gaya penggerak tangensial bersih
  tau_bersih = tau_motor - tau_gesek
  F_bersih = tau_bersih / R

  # Kecepatan sudut puli pada kondisi operasi nominal
  omega_target = v_target / R

  print("\nKarakteristik Turunan Sistem (Tanpa Beban):")
  print(f"- Momen inersia drive pulley (I1) : {I1:.2f} kg·m²")
  print(f"- Momen inersia tail pulley (I2)  : {I2:.2f} kg·m²")
  print(f"- Massa ekuivalen sistem kosong   : {m_eq_sistem:.2f} kg")
  print(f"- Torsi bersih penggerak          : {tau_bersih:.2f} N·m")
  print(f"- Gaya penggerak bersih (F_bersih): {F_bersih:.2f} N")
  print(f"- Kecepatan sudut nominal (ω)     : {omega_target:.2f} rad/s")


if __name__ == "__main__":
  tampilkan_tabel_1()
  hitung_karakteristik_dasar()