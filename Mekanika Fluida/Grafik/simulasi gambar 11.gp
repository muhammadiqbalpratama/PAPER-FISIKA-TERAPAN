
set encoding utf8

# 1. PARAMETER & PERSAMAAN FISIKA
T0 = 20.0
beta_800 = 9.50e-4
beta_850 = 8.00e-4
beta_900 = 7.50e-4
beta_950 = 6.50e-4
beta_998 = 2.07e-4

rel_P(T, beta) = (1.0 / (1.0 + beta * (T - T0)) - 1.0) * 100.0

# 2. HITUNG TITIK DATA PADA T = 20, 40, 60, 80 °C
set xrange [20:80]
set samples 4
set table $DATA_GRAFIK
plot rel_P(x, beta_800), \
     rel_P(x, beta_850), \
     rel_P(x, beta_900), \
     rel_P(x, beta_950), \
     rel_P(x, beta_998)
unset table

# 3. PENGATURAN TAMPILAN SUMBU, GRID, & LEGENDA
set border 15 lw 1.2
set xlabel "Temperatur T (°C)" font "Times New Roman,13"
set ylabel "Perubahan relatif P terhadap 20 °C (%)" font "Times New Roman,13"

set xrange [18:82]
set yrange [-6:0.5]
set xtics 20, 20, 80 nomirror
set ytics -6, 2, 0 nomirror

set grid xtics ytics lc rgb "#BFBFBF" lw 1 lt 1
set key bottom left Left reverse box opaque spacing 1.3 samplen 2.5

# 4. PENYESUAIAN WARNA RGB & BENTUK MARKER TIAP KURVA
set linetype 1 lc rgb "#0000FF" lw 1.6 pt 7  ps 1.25   # 800: Biru terang, lingkaran penuh
set linetype 2 lc rgb "#FF0000" lw 1.6 pt 5  ps 1.15   # 850: Merah terang, persegi penuh
set linetype 3 lc rgb "#734D26" lw 1.6 pt 9  ps 1.35   # 900: Cokelat tua, segitiga penuh
set linetype 4 lc rgb "#000000" lw 1.6 pt 13 ps 1.35   # 950: Hitam pekat, wajik penuh
set linetype 5 lc rgb "#0000FF" lw 1.6 pt 8  ps 1.35   # 998: Biru terang, segitiga berongga

# 5. PLOT GRAFIK KE LAYAR
plot $DATA_GRAFIK index 0 using 1:2 with linespoints lt 1 title "800", \
     $DATA_GRAFIK index 1 using 1:2 with linespoints lt 2 title "850", \
     $DATA_GRAFIK index 2 using 1:2 with linespoints lt 3 title "900", \
     $DATA_GRAFIK index 3 using 1:2 with linespoints lt 4 title "950", \
     $DATA_GRAFIK index 4 using 1:2 with linespoints lt 5 title "998"

pause -1 "Tekan Enter di terminal untuk menutup grafik..."