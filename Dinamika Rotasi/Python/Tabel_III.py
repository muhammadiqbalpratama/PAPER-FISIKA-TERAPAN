import math

# ==============================================================================
# Parameter Fisis Sistem Belt Conveyor (Table I)
# ==============================================================================
R = 0.2  # Jari-jari puli (m)
m1 = 60.0  # Massa drive pulley - silinder baja pejal (kg)
m2 = 60.0  # Massa tail pulley - silinder baja pejal (kg)
m_sabuk = 20.0  # Massa sabuk karet industri (kg)
tau_motor = 84.0  # Torsi motor keluaran gearbox (N·m)
tau_gesek = 4.0  # Torsi gesek bantalan / rugi poros (N·m)
v_target = 12.0  # Kecepatan target operasi nominal (m/s)
g = 10.0  # Percepatan gravitasi (m/s²)

# ==============================================================================
# Parameter Simulasi Variasi Kemiringan (Table III)
# ==============================================================================
M_beban = 20.0  # Massa beban konstan (kg)
skenario_kemiringan = [
    ("Menurun", -30.0),
    ("Datar", 0.0),
    ("Menanjak", 30.0),
]


def format_bertanda(nilai):
  """Menampilkan tanda '+' untuk nilai positif, '-' untuk negatif, dan '0' untuk nol."""
  if nilai == 0:
    return "0"
  return f"{nilai:+.0f}"


def jalankan_simulasi_kemiringan():
  # Momen inersia kedua puli silinder baja pejal: I = 1/2 * m * R^2
  I1 = 0.5 * m1 * (R**2)
  I2 = 0.5 * m2 * (R**2)
  m_eq_puli = (I1 + I2) / (R**2)

  # Massa total sistem termasuk beban (M_total = 100 kg)
  M_total = M_beban + m_sabuk + m_eq_puli

  # Massa komponen yang bergerak translasi pada lintasan miring (M_beban + m_sabuk = 40 kg)
  M_translasi = M_beban + m_sabuk

  # Gaya penggerak tangensial dari torsi bersih motor: F = (tau_motor - tau_gesek) / R = 400 N
  F_penggerak = (tau_motor - tau_gesek) / R

  print("=" * 76)
  print("Table III".center(76))
  print(
      f"HASIL SIMULASI VARIASI KEMIRINGAN (M_beban = {M_beban:.0f} kg, M_total"
      f" = {M_total:.0f} kg)".center(76)
  )
  print("=" * 76)
  print(
      f"{'Lintasan':<12} {'theta':>8} {'F_grav':>10} {'F_bersih':>12}"
      f" {'a':>10} {'alpha':>10} {'t_target':>10}"
  )
  print(
      f"{'':<12} {'(°)':>8} {'(N)':>10} {'(N)':>12} {'(m/s²)':>10}"
      f" {'(rad/s²)':>10} {'(s)':>10}"
  )
  print("-" * 76)

  hasil = []
  for lintasan, theta_deg in skenario_kemiringan:
    theta_rad = math.radians(theta_deg)

    # 1. Komponen gaya gravitasi pada lintasan miring (N)
    # Negatif saat menurun (membantu gerak), positif saat menanjak (menghambat gerak)
    F_grav = M_translasi * g * math.sin(theta_rad)

    # 2. Gaya penggerak bersih (N)
    F_bersih = F_penggerak - F_grav

    # 3. Percepatan linear sabuk (m/s²)
    a = F_bersih / M_total

    # 4. Percepatan sudut puli (rad/s²)
    alpha = a / R

    # 5. Waktu untuk mencapai kecepatan target dari kondisi diam (s)
    t_target = v_target / a

    hasil.append({
        "Lintasan": lintasan,
        "theta": theta_deg,
        "F_grav": F_grav,
        "F_bersih": F_bersih,
        "a": a,
        "alpha": alpha,
        "t_target": t_target,
    })

    theta_str = format_bertanda(theta_deg)
    f_grav_str = format_bertanda(F_grav)

    print(
        f"{lintasan:<12} {theta_str:>8} {f_grav_str:>10} {F_bersih:>12.0f}"
        f" {a:>10.0f} {alpha:>10.0f} {t_target:>10.0f}"
    )

  print("=" * 76)
  return hasil


if __name__ == "__main__":
  jalankan_simulasi_kemiringan()