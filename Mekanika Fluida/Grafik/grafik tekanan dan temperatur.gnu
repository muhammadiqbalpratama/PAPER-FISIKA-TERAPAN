
# =====================================================
# GRAFIK TEKANAN HIDROSTATIK MURNI (Ph)
# TERHADAP VARIASI TEMPERATUR
# GRAFIK DIPISAH BERDASARKAN KETINGGIAN FLUIDA
# =====================================================

reset
datafile = "data fister temperatur.txt"
# Format gambar
set terminal pngcairo size 1400,900 enhanced font "Times,12"

# Judul dan label sumbu
set xlabel "Temperatur (°C)" font "Times,12"
set ylabel "Tekanan Hidrostatik Murni (Ph) (kPa)" font "Times,12"

# Pengaturan sumbu X
set xrange [15:85]
set xtics 10

# Pengaturan sumbu Y
set yrange [0:*]
set ytics auto

# Grid dan border
set grid xtics ytics lc rgb "#D9D9D9" lw 1
set border lw 1.5

# Legenda
set key outside right center
set key font "Times,12"
set key title "Variasi Densitas Awal"

# Variasi densitas awal (kg/m3)
array rho[5]
rho[1] = 800
rho[2] = 850
rho[3] = 900
rho[4] = 950
rho[5] = 998
# Variasi ketinggian fluida (m)
array h[5]
h[1] = 0.5
h[2] = 1.0
h[3] = 1.5
h[4] = 2.0
h[5] = 2.5

# Warna setiap variasi densitas
array warna[5]
warna[1] = "#E41A1C"
warna[2] = "#377EB8"
warna[3] = "#4DAF4A"
warna[4] = "#984EA3"
warna[5] = "#FF7F00"

# Membuat 5 grafik secara otomatis
do for [j=1:5] {

    # Nama file output
    set output sprintf("Grafik_Ph_Ketinggian_%g_m.png",h[j])

    # Judul grafik sesuai ketinggian
    set title sprintf("Grafik Hubungan Tekanan Hidrostatik Murni terhadap Temperatur (h = %g m)",h[j]) \
        font "Times Bold,12"

    # Membuat grafik berdasarkan ketinggian
    plot for [i=1:5] \
        "data fister temperatur.txt" \
        using (($2==h[j] && $1==rho[i]) ? $3 : 1/0):5 \
        with linespoints \
        lw 2.5 \
        pt 7 \
        ps 1.1 \
        lc rgb warna[i] \
        title sprintf("%g kg/m3",rho[i])

}

# Menutup output
set output

print "5 GRAFIK BERHASIL DIBUAT"
print "Grafik_Ph_Ketinggian_0.5_m.png"
print "Grafik_Ph_Ketinggian_1.0_m.png"
print "Grafik_Ph_Ketinggian_1.5_m.png"
print "Grafik_Ph_Ketinggian_2.0_m.png"
print "Grafik_Ph_Ketinggian_2.5_m.png"
