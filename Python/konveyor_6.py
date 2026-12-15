"""
simulasi_conveyor.py
Membuat semua gambar pendukung paper:
"Analisis Dinamika Rotasi dan Simulasi Start-Up Belt Conveyor"

Cara pakai:  python simulasi_conveyor.py
Kebutuhan :  pip install numpy matplotlib
Keluaran  :  folder gambar/ berisi fig1 ... fig7 (PNG dan PDF)
"""
import os
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, FancyArrowPatch

# ============================================================
# 1. PARAMETER (ubah di sini saja)
# ============================================================
R        = 0.2      # jari-jari drum (m)
m_drum   = 60.0     # massa tiap drum (kg)
m_sabuk  = 20.0     # massa sabuk (kg)
tau_mot  = 84.0     # torsi motor (N.m)
tau_ges  = 4.0      # torsi gesek bantalan (N.m)
v_target = 12.0     # kecepatan target (m/s)
g        = 10.0     # percepatan gravitasi (m/s^2)
dt       = 0.001    # langkah waktu (s)
T_total  = 14.0     # durasi simulasi (s)

I_total  = 2 * (0.5 * m_drum * R**2)   # momen inersia 2 drum (kg.m^2)
m_rot    = I_total / R**2              # massa ekuivalen rotasi (kg)
F_motor  = (tau_mot - tau_ges) / R     # gaya tarik motor (N)

os.makedirs("gambar", exist_ok=True)

# Pengaturan tampilan grafik (ukuran cocok untuk 1 kolom IEEE)
plt.rcParams.update({"font.size": 9, "axes.grid": True,
                     "grid.alpha": 0.3, "figure.dpi": 120})

def simpan(nama):
    plt.tight_layout()
    plt.savefig(f"gambar/{nama}.png", dpi=300)
    plt.savefig(f"gambar/{nama}.pdf")
    plt.close()
    print("tersimpan:", nama)

# ============================================================
# 2. FUNGSI SIMULASI (integrasi Euler langkah tetap)
# ============================================================
def simulasi(M_beban, theta_deg):
    """Mengembalikan t, v, s, a, t_target untuk satu skenario."""
    th      = np.radians(theta_deg)
    m_lurus = M_beban + m_sabuk
    M_tot   = m_lurus + m_rot
    F_grav  = m_lurus * g * np.sin(th)
    a       = (F_motor - F_grav) / M_tot          # persamaan (5)

    t = np.arange(0, T_total + dt, dt)
    v = np.zeros_like(t)
    s = np.zeros_like(t)
    for i in range(1, len(t)):
        v[i] = min(v[i-1] + a * dt, v_target)     # kecepatan ditahan di 12 m/s
        s[i] = s[i-1] + 0.5 * (v[i-1] + v[i]) * dt   # aturan trapesium
    idx = np.argmax(v >= v_target - 1e-9)         # indeks saat v mencapai target
    return dict(t=t, v=v, s=s, a=a, t_target=t[idx], s_target=s[idx],
                M_tot=M_tot, m_lurus=m_lurus, F_grav=F_grav)

# ============================================================
# 3. GAMBAR 1 - Diagram skematik sistem
# ============================================================
def gambar1_skema():
    fig, ax = plt.subplots(figsize=(7, 3.0))
    th = np.radians(30)
    L, r = 5.0, 0.4
    x1, y1 = 1.0, 1.0                                   # tail pulley
    x2, y2 = x1 + L*np.cos(th), y1 + L*np.sin(th)       # drive pulley
    n = np.array([-np.sin(th), np.cos(th)])             # normal sabuk
    for (x, y) in [(x1, y1), (x2, y2)]:
        ax.add_patch(Circle((x, y), r, fc="lightgray", ec="k", lw=1.5))
        ax.plot(x, y, "ko", ms=3)
    for sg in (+1, -1):                                 # sabuk atas & bawah
        p1 = np.array([x1, y1]) + sg*r*n
        p2 = np.array([x2, y2]) + sg*r*n
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], "k-", lw=2)
    # balok beban di atas sabuk
    xb, yb = x1 + 2.2*np.cos(th), y1 + 2.2*np.sin(th)
    box = Rectangle((-0.4, 0), 0.8, 0.5, fc="#f4b183", ec="k")
    box.set_transform(plt.matplotlib.transforms.Affine2D().rotate(th)
                      .translate(xb + r*n[0], yb + r*n[1]) + ax.transData)
    ax.add_patch(box)
    # pusat balok untuk titik pangkal panah
    cx, cy = xb + (r+0.25)*n[0], yb + (r+0.25)*n[1]
    def panah(dx, dy, warna, label, ox, oy):
        ax.add_patch(FancyArrowPatch((cx, cy), (cx+dx, cy+dy), color=warna,
                     arrowstyle="-|>", mutation_scale=14, lw=2))
        ax.text(cx+dx+ox, cy+dy+oy, label, color=warna, fontsize=9)
    panah(0, -1.0, "tab:red", "$mg$", 0.08, -0.25)
    panah(1.0*np.cos(th), 1.0*np.sin(th), "tab:green", "$v,\\ a$", 0.08, 0.0)
    panah(-0.9*np.cos(th), -0.9*np.sin(th), "tab:purple",
          "$mg\\,\\sin\\theta$", -1.1, -0.3)
    ax.text(xb - 2.6, yb + 1.0, "Beban + sabuk ($m_{lurus}$)", fontsize=9)
    # torsi motor (drive) dan gesek
    ax.annotate("", xy=(x2+0.1, y2+0.75), xytext=(x2+0.75, y2+0.1),
                arrowprops=dict(arrowstyle="-|>", color="tab:blue",
                                connectionstyle="arc3,rad=0.5", lw=2))
    ax.text(x2+0.8, y2+0.6, "$\\tau_{motor}$", color="tab:blue")
    ax.text(x2+0.6, y2-0.55, "Drive pulley ($m_1$, $I_1$)\n$\\tau_{gesek}$ (bantalan)",
            fontsize=8)
    ax.text(x1-0.6, y1-0.95, "Tail pulley ($m_2$, $I_2$)", fontsize=8)
    # garis horizontal dan busur sudut
    ax.plot([x1, x1+L+0.5], [y1-0.45, y1-0.45], "k--", lw=0.8)
    ang = np.linspace(0, th, 30)
    ax.plot(x1+1.2*np.cos(ang), y1-0.45+1.2*np.sin(ang), "k-", lw=0.8)  # busur sudut
    ax.text(x1+L*0.5+1.3, y1-0.8, "$\\theta$ = sudut kemiringan (+ : menanjak)",
            ha="center", fontsize=9)
    ax.set_xlim(0, 7.4); ax.set_ylim(-0.1, 4.9)
    ax.set_aspect("equal"); ax.axis("off")
    simpan("fig1_skema")

# ============================================================
# 4. GAMBAR 2 - Kecepatan vs waktu, variasi beban
# ============================================================
def gambar2_variasi_beban():
    plt.figure(figsize=(3.5, 2.6))
    for M, nama in [(20, "20 kg"), (120, "120 kg"), (320, "320 kg")]:
        h = simulasi(M, 0)
        plt.plot(h["t"], h["v"], label=f"{nama} ($a$={h['a']:.0f} m/s$^2$)")
        plt.plot(h["t_target"], v_target, "ko", ms=4)
    plt.axhline(v_target, color="k", ls="--", lw=0.8)
    plt.xlabel("Waktu $t$ (s)"); plt.ylabel("Kecepatan sabuk $v$ (m/s)")
    plt.xlim(0, 14); plt.ylim(0, 13.5); plt.legend(fontsize=7, loc="lower right")
    simpan("fig2_v_beban")

# ============================================================
# 5. GAMBAR 3 - Kecepatan vs waktu, variasi sudut
# ============================================================
def gambar3_variasi_sudut():
    plt.figure(figsize=(3.5, 2.6))
    for th, nama in [(-30, "$-30^\\circ$"), (0, "$0^\\circ$"), (30, "$+30^\\circ$")]:
        h = simulasi(20, th)
        plt.plot(h["t"], h["v"], label=f"{nama} ($a$={h['a']:.0f} m/s$^2$)")
        plt.plot(h["t_target"], v_target, "ko", ms=4)
    plt.axhline(v_target, color="k", ls="--", lw=0.8)
    plt.xlabel("Waktu $t$ (s)"); plt.ylabel("Kecepatan sabuk $v$ (m/s)")
    plt.xlim(0, 8); plt.ylim(0, 13.5); plt.legend(fontsize=7, loc="lower right")
    simpan("fig3_v_sudut")

# ============================================================
# 6. GAMBAR 4 - Rangkuman percepatan & waktu start-up (batang)
# ============================================================
def gambar4_rangkuman():
    fig, ax = plt.subplots(1, 2, figsize=(7, 2.6))
    # kiri: variasi beban
    beban = [20, 120, 320]
    hs = [simulasi(M, 0) for M in beban]
    x = np.arange(3); lebar = 0.38
    ax[0].bar(x-lebar/2, [h["a"] for h in hs], lebar, label="$a$ (m/s$^2$)", color="tab:blue")
    ax[0].bar(x+lebar/2, [h["t_target"] for h in hs], lebar, label="$t_{target}$ (s)", color="tab:orange")
    for i, h in enumerate(hs):
        ax[0].text(i-lebar/2, h["a"]+0.2, f"{h['a']:.0f}", ha="center", fontsize=8)
        ax[0].text(i+lebar/2, h["t_target"]+0.2, f"{h['t_target']:.0f}", ha="center", fontsize=8)
    ax[0].set_xticks(x); ax[0].set_xticklabels([f"{b} kg" for b in beban])
    ax[0].set_title("(a) Variasi beban ($\\theta=0^\\circ$)", fontsize=9)
    ax[0].set_ylim(0, 14); ax[0].legend(fontsize=7)
    # kanan: variasi sudut
    sudut = [-30, 0, 30]
    hs = [simulasi(20, th) for th in sudut]
    ax[1].bar(x-lebar/2, [h["a"] for h in hs], lebar, label="$a$ (m/s$^2$)", color="tab:blue")
    ax[1].bar(x+lebar/2, [h["t_target"] for h in hs], lebar, label="$t_{target}$ (s)", color="tab:orange")
    for i, h in enumerate(hs):
        ax[1].text(i-lebar/2, h["a"]+0.1, f"{h['a']:.0f}", ha="center", fontsize=8)
        ax[1].text(i+lebar/2, h["t_target"]+0.1, f"{h['t_target']:.0f}", ha="center", fontsize=8)
    ax[1].set_xticks(x); ax[1].set_xticklabels([("%+d" % s if s else "0") + "$^\\circ$" for s in sudut])
    ax[1].set_title("(b) Variasi sudut ($M$=20 kg)", fontsize=9)
    ax[1].set_ylim(0, 8); ax[1].legend(fontsize=7)
    simpan("fig4_rangkuman")

# ============================================================
# 7. GAMBAR 5 - Neraca energi saat menanjak +30 derajat
# ============================================================
def gambar5_energi():
    h = simulasi(20, 30)
    mask = h["t"] <= h["t_target"]
    t, v, s = h["t"][mask], h["v"][mask], h["s"][mask]
    W     = F_motor * s
    Ek_tr = 0.5 * h["m_lurus"] * v**2
    Ek_ro = 0.5 * I_total * (v / R)**2
    Ep    = h["m_lurus"] * g * np.sin(np.radians(30)) * s
    fig, ax = plt.subplots(1, 2, figsize=(7, 2.7))
    ax[0].plot(t, W/1000, "k", lw=2, label="$W_{motor}$")
    ax[0].plot(t, Ep/1000, label="$E_p$ gravitasi")
    ax[0].plot(t, Ek_ro/1000, label="$E_{k,rot}$ drum")
    ax[0].plot(t, Ek_tr/1000, label="$E_{k,tr}$ sabuk+beban")
    ax[0].plot(t, (Ep+Ek_ro+Ek_tr)/1000, "r--", lw=1, label="Jumlah energi")
    ax[0].set_xlabel("Waktu $t$ (s)"); ax[0].set_ylabel("Energi (kJ)")
    ax[0].set_title("(a) Energi terhadap waktu", fontsize=9)
    ax[0].legend(fontsize=7)
    # diagram batang persen energi pada t = 6 s
    E = np.array([Ep[-1], Ek_ro[-1], Ek_tr[-1]])
    persen = 100 * E / W[-1]
    ax[1].bar(["$E_p$", "$E_{k,rot}$", "$E_{k,tr}$"], persen,
              color=["tab:blue", "tab:orange", "tab:green"])
    for i, p in enumerate(persen):
        ax[1].text(i, p+1, f"{p:.0f}% ({E[i]:.0f} J)", ha="center", fontsize=8)
    ax[1].set_ylim(0, 62); ax[1].set_ylabel("Porsi dari $W_{motor}$ (%)")
    ax[1].set_title(f"(b) Distribusi pada $t$={h['t_target']:.0f} s", fontsize=9)
    simpan("fig5_energi")
    sisa = W[-1] - E.sum()
    print(f"   neraca energi: W={W[-1]:.1f} J, sisa={sisa:.3f} J")

# ============================================================
# 8. GAMBAR 6 - Verifikasi: numerik vs analitik
# ============================================================
def gambar6_verifikasi():
    h = simulasi(20, 30)
    a_an = (F_motor - 40*g*0.5) / 100.0           # = 2 m/s^2
    t = h["t"]
    t_ak = v_target / a_an
    v_an = np.minimum(a_an * t, v_target)
    s_an = np.where(t <= t_ak, 0.5*a_an*t**2, 0.5*a_an*t_ak**2 + v_target*(t-t_ak))
    galat = np.abs(h["v"] - v_an)
    fig, ax = plt.subplots(1, 2, figsize=(7, 2.6))
    ax[0].plot(t, v_an, "k-", lw=3, alpha=0.4, label="Analitik")
    ax[0].plot(t[::500], h["v"][::500], "ro", ms=3, label="Numerik (Python)")
    ax[0].set_xlabel("Waktu $t$ (s)"); ax[0].set_ylabel("$v$ (m/s)")
    ax[0].set_title("(a) Numerik vs analitik, $+30^\\circ$", fontsize=9)
    ax[0].set_xlim(0, 8); ax[0].legend(fontsize=7)
    ax[1].semilogy(t[1:], galat[1:] + 1e-16)
    ax[1].set_xlabel("Waktu $t$ (s)"); ax[1].set_ylabel("Galat mutlak $|v_{num}-v_{an}|$ (m/s)")
    ax[1].set_title("(b) Galat kecepatan", fontsize=9)
    ax[1].set_xlim(0, 8)
    simpan("fig6_verifikasi")
    print(f"   t_target numerik = {h['t_target']:.3f} s, s = {h['s_target']:.3f} m")
    print(f"   galat maks v = {galat.max():.2e} m/s")

# ============================================================
# 9. GAMBAR 7 - Resolusi encoder dan ambang deteksi selip
# ============================================================
def gambar7_encoder():
    Ts = 0.010                                   # periode cuplik (s)
    ppr = np.array([100, 250, 500, 1000, 2500, 5000])
    cpr = 4 * ppr                                # kuadratur x4
    dv  = R * (2*np.pi/cpr) / Ts                 # galat kuantisasi (m/s)
    fig, ax = plt.subplots(figsize=(3.5, 2.6))
    ax.loglog(ppr, dv, "o-", label="$\\Delta v$ kuantisasi")
    ax.axhline(0.25, color="r", ls="--", label="Ambang selip 0,25 m/s")
    ax.plot(500, R*(2*np.pi/2000)/Ts, "k*", ms=12, label="500 PPR (dipilih)")
    ax.set_xlabel("Resolusi encoder (PPR)"); ax.set_ylabel("$\\Delta v$ (m/s)")
    ax.legend(fontsize=7)
    simpan("fig7_encoder")
    print(f"   500 PPR -> dv = {R*(2*np.pi/2000)/Ts:.4f} m/s")

# ============================================================
# 10. PROGRAM UTAMA
# ============================================================
if __name__ == "__main__":
    print(f"I_total = {I_total} kg.m2 | m_rot = {m_rot} kg | F_motor = {F_motor} N")
    gambar1_skema()
    gambar2_variasi_beban()
    gambar3_variasi_sudut()
    gambar4_rangkuman()
    gambar5_energi()
    gambar6_verifikasi()
    gambar7_encoder()
    print("Selesai. Semua gambar ada di folder 'gambar/'.")
