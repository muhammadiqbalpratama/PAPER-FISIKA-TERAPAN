import math

# Parameter tetap sistem (diturunkan dari data Table II)
theta_deg = 0.0  # Sudut kemiringan lintasan (derajat)
F_bersih = 400.0  # Gaya bersih penggerak (N)
M_kendaraan = 80.0  # Massa kosong kendaraan/sistem (kg) -> M_total - M_beban
R_roda = 0.2  # Jari-jari roda (m) -> a / alpha
v_target = 12.0  # Kecepatan target (m/s) -> a * t_target

# Data skenario variasi massa beban (kg)
skenario_beban = [
    ("Ringan", 20),
    ("Sedang", 120),
    ("Berat", 320),
]


def jalankan_simulasi():
  print("=" * 68)
  print("Table II".center(68))
  print(
      f"HASIL SIMULASI VARIASI MASSA BEBAN (θ = {theta_deg:.0f}°, F_bersih ="
      f" {F_bersih:.0f} N)".center(68)
  )
  print("=" * 68)
  print(
      f"{'Skenario':<10} {'M_beban':>10} {'M_total':>10} {'a':>10}"
      f" {'alpha':>10} {'t_target':>12}"
  )
  print(
      f"{'':<10} {'(kg)':>10} {'(kg)':>10} {'(m/s²)':>10} {'(rad/s²)':>10}"
      f" {'(s)':>12}"
  )
  print("-" * 68)

  hasil = []
  for nama, m_beban in skenario_beban:
    # 1. Massa total sistem
    m_total = M_kendaraan + m_beban

    # 2. Percepatan linear (Hukum II Newton: a = F_bersih / M_total)
    # Jika sudut berubah, gaya bersih dapat disesuaikan dengan komponen berat
    theta_rad = math.radians(theta_deg)
    f_efektif = F_bersih * math.cos(theta_rad)
    a = f_efektif / m_total

    # 3. Percepatan sudut roda (alpha = a / R)
    alpha = a / R_roda

    # 4. Waktu untuk mencapai kecepatan target dari kondisi diam (t = v / a)
    t_target = v_target / a

    hasil.append({
        "skenario": nama,
        "M_beban": m_beban,
        "M_total": m_total,
        "a": a,
        "alpha": alpha,
        "t_target": t_target,
    })

    print(
        f"{nama:<10} {m_beban:>10.0f} {m_total:>10.0f} {a:>10.0f}"
        f" {alpha:>10.0f} {t_target:>12.0f}"
    )

  print("=" * 68)
  return hasil


if __name__ == "__main__":
  jalankan_simulasi()