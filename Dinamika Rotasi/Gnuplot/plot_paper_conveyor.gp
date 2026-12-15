# ==============================================================================
# plot_paper_conveyor.gp
# Skrip Visualisasi Grafik Publikasi Paper (IEEE Column Format)
# Sumber Data: hasil_simulasi_conveyor.txt (index 0 .. index 7)
# Output     : folder figures_paper/ (.pdf vektor & .png resolusi tinggi)
# ==============================================================================

reset
set encoding utf8

# Buat folder output otomatis (Windows / Linux / macOS)
if (strstrt(GPVAL_SYSNAME, "Windows") > 0) {
    system("if not exist figures_paper mkdir figures_paper")
} else {
    system("mkdir -p figures_paper")
}

DATAFILE = "hasil_simulasi_conveyor.txt"
v_target = 12.0

# Fungsi pembantu ekspor standar IEEE (lebar kolom tunggal 3.5 inci)
export_single(fname) = sprintf( \
    'set terminal pngcairo size 1050,750 enhanced font "Times New Roman,11" lw 1.6; ' . \
    'set output "figures_paper/%s.png"; replot; ' . \
    'set terminal pdfcairo size 3.5,2.5 enhanced font "Times New Roman,9" lw 1.6; ' . \
    'set output "figures_paper/%s.pdf"; replot; ' . \
    'set output', fname, fname)

# ==============================================================================
# FIG 1: DIAGRAM SKEMATIK BELT CONVEYOR MIRING
# ==============================================================================
reset
th_s = 30.0 * pi / 180.0
L_s  = 5.0; r_s = 0.4
x1 = 1.2; y1 = 1.1
x2 = x1 + L_s * cos(th_s); y2 = y1 + L_s * sin(th_s)
nx = -sin(th_s); ny = cos(th_s)

set xrange [0:7.6]
set yrange [0:5.1]
set size ratio -1
unset border
unset tics
unset key

set object 1 circle at x1,y1 size r_s fc rgb "#D9D9D9" fs solid 1.0 border lc rgb "#000000" lw 1.5
set object 2 circle at x2,y2 size r_s fc rgb "#D9D9D9" fs solid 1.0 border lc rgb "#000000" lw 1.5
set object 3 circle at x1,y1 size 0.06 fc rgb "#000000" fs solid 1.0
set object 4 circle at x2,y2 size 0.06 fc rgb "#000000" fs solid 1.0

set arrow 1 from x1+r_s*nx, y1+r_s*ny to x2+r_s*nx, y2+r_s*ny nohead lw 1.6 lc rgb "#000000"
set arrow 2 from x1-r_s*nx, y1-r_s*ny to x2-r_s*nx, y2-r_s*ny nohead lw 1.6 lc rgb "#000000"

xb = x1 + 2.2 * cos(th_s) + r_s * nx
yb = y1 + 2.2 * sin(th_s) + r_s * ny
w_b = 0.8; h_b = 0.5
p1x = xb - 0.5*w_b*cos(th_s); p1y = yb - 0.5*w_b*sin(th_s)
p2x = xb + 0.5*w_b*cos(th_s); p2y = yb + 0.5*w_b*sin(th_s)
p3x = p2x + h_b*nx;           p3y = p2y + h_b*ny
p4x = p1x + h_b*nx;           p4y = p1y + h_b*ny
set object 5 polygon from p1x,p1y to p2x,p2y to p3x,p3y to p4x,p4y to p1x,p1y \
    fc rgb "#F4B183" fs solid 0.95 border lc rgb "#000000" lw 1.3

cx = xb + 0.5*h_b*nx; cy = yb + 0.5*h_b*ny
set arrow 3 from cx,cy to cx, cy-1.05 head filled size 0.18,18 lw 1.6 lc rgb "#D62728"
set arrow 4 from cx,cy to cx+1.05*cos(th_s), cy+1.05*sin(th_s) head filled size 0.18,18 lw 1.6 lc rgb "#2CA02C"
set arrow 5 from cx,cy to cx-0.95*cos(th_s), cy-0.95*sin(th_s) head filled size 0.18,18 lw 1.6 lc rgb "#9467BD"
set arrow 6 from x2+0.72, y2+0.12 to x2+0.12, y2+0.72 head filled size 0.16,18 lw 1.6 lc rgb "#1F77B4"
set arrow 7 from x1, y1-0.45 to x1+L_s+0.5, y1-0.45 nohead dt 2 lw 1.0 lc rgb "#333333"

set label 1 "mg" at cx+0.12, cy-1.05 tc rgb "#D62728" font "Times New Roman,9"
set label 2 "v, a" at cx+1.10*cos(th_s), cy+1.10*sin(th_s) tc rgb "#2CA02C" font "Times New Roman,9"
set label 3 "mg sin({/Symbol q})" at cx-1.65, cy-0.85 tc rgb "#9467BD" font "Times New Roman,9"
set label 4 "Beban + sabuk (m_{lurus})" at xb-2.2, yb+1.15 font "Times New Roman,9"
set label 5 "{/Symbol t}_{motor}" at x2+0.80, y2+0.62 tc rgb "#1F77B4" font "Times New Roman,9.5"
set label 6 "Drive pulley (m_1, I_1)\n{/Symbol t}_{gesek} (bantalan)" at x2+0.55, y2-0.45 font "Times New Roman,8.5"
set label 7 "Tail pulley (m_2, I_2)" at x1-0.75, y1-0.85 font "Times New Roman,8.5"
set label 8 "{/Symbol q} = sudut kemiringan (+ : menanjak)" at x1+2.8, y1-0.85 center font "Times New Roman,9"

plot NaN notitle
eval export_single("fig1_skema")

# ==============================================================================
# FIG 2: PROFIL KECEPATAN VS WAKTU - VARIASI BEBAN (DARI INDEX 5)
# ==============================================================================
reset
set grid lw 0.7 lc rgb "#D8D8D8"
set border lw 1.2
set tics out nomirror font "Times New Roman,9"
set xlabel "Waktu t (s)" font "Times New Roman,10"
set ylabel "Kecepatan linear sabuk v (m/s)" font "Times New Roman,10"
set xrange [0:14]
set yrange [0:13.5]
set key bottom right box opaque font "Times New Roman,8.5"

set arrow 1 from 0,v_target to 14,v_target nohead dt 2 lw 1.0 lc rgb "#444444"
set object 1 circle at 3.0, v_target size 0.14 fc rgb "#000000" fs solid 1.0 front
set object 2 circle at 6.0, v_target size 0.14 fc rgb "#000000" fs solid 1.0 front
set object 3 circle at 12.0, v_target size 0.14 fc rgb "#000000" fs solid 1.0 front

plot DATAFILE index 5 using 1:2 with linespoints pt 7 ps 0.55 lw 1.8 lc rgb "#0072B2" title "M = 20 kg (a = 4.0 m/s^2)", \
     DATAFILE index 5 using 1:3 with linespoints pt 5 ps 0.55 lw 1.8 lc rgb "#D55E00" title "M = 120 kg (a = 2.0 m/s^2)", \
     DATAFILE index 5 using 1:4 with linespoints pt 9 ps 0.60 lw 1.8 lc rgb "#009E73" title "M = 320 kg (a = 1.0 m/s^2)"

eval export_single("fig2_v_beban")

# ==============================================================================
# FIG 3: PROFIL KECEPATAN VS WAKTU - VARIASI SUDUT (DARI INDEX 6)
# ==============================================================================
reset
set grid lw 0.7 lc rgb "#D8D8D8"
set border lw 1.2
set tics out nomirror font "Times New Roman,9"
set xlabel "Waktu t (s)" font "Times New Roman,10"
set ylabel "Kecepatan linear sabuk v (m/s)" font "Times New Roman,10"
set xrange [0:8]
set yrange [0:13.5]
set key bottom right box opaque font "Times New Roman,8.5"

set arrow 1 from 0,v_target to 8,v_target nohead dt 2 lw 1.0 lc rgb "#444444"
set object 1 circle at 2.0, v_target size 0.10 fc rgb "#000000" fs solid 1.0 front
set object 2 circle at 3.0, v_target size 0.10 fc rgb "#000000" fs solid 1.0 front
set object 3 circle at 6.0, v_target size 0.10 fc rgb "#000000" fs solid 1.0 front

plot DATAFILE index 6 using 1:2 with linespoints pt 7 ps 0.60 lw 1.8 lc rgb "#0072B2" title "{/Symbol q} = -30 deg (a = 6.0 m/s^2)", \
     DATAFILE index 6 using 1:3 with linespoints pt 5 ps 0.60 lw 1.8 lc rgb "#D55E00" title "{/Symbol q} = 0 deg (a = 4.0 m/s^2)", \
     DATAFILE index 6 using 1:4 with linespoints pt 9 ps 0.65 lw 1.8 lc rgb "#009E73" title "{/Symbol q} = +30 deg (a = 2.0 m/s^2)"

eval export_single("fig3_v_sudut")

# ==============================================================================
# FIG 4: RANGKUMAN PERCEPATAN & WAKTU START-UP (DARI INDEX 1 & INDEX 2)
# ==============================================================================
reset
do for [fmt in "png pdf"] {
    if (fmt eq "png") {
        set terminal pngcairo size 1050,1380 enhanced font "Times New Roman,11" lw 1.5
        set output "figures_paper/fig4_rangkuman.png"
    } else {
        set terminal pdfcairo size 3.5,4.6 enhanced font "Times New Roman,9" lw 1.5
        set output "figures_paper/fig4_rangkuman.pdf"
    }

    set multiplot layout 2,1 margins 0.14,0.96,0.07,0.94 spacing 0.13
    set grid y lw 0.7 lc rgb "#D8D8D8"
    set border lw 1.2
    set tics out nomirror font "Times New Roman,9"
    set style fill solid 0.85 border -1
    set boxwidth 0.34
    set xrange [-0.6:2.6]
    set key top left box opaque font "Times New Roman,8.5"

    set title "(a) Variasi beban ({/Symbol q} = 0 deg)" font "Times New Roman,10"
    set yrange [0:14.2]
    set ylabel "Nilai besaran" font "Times New Roman,9.5"
    plot DATAFILE index 1 using ($0-0.18):2:xtic(1) with boxes lc rgb "#0072B2" title "Percepatan a (m/s^2)", \
         DATAFILE index 1 using ($0+0.18):3 with boxes lc rgb "#D55E00" title "Waktu t_{target} (s)", \
         DATAFILE index 1 using ($0-0.18):($2+0.45):(sprintf("%.1f",$2)) with labels font "Times New Roman,8.5" notitle, \
         DATAFILE index 1 using ($0+0.18):($3+0.45):(sprintf("%.1f",$3)) with labels font "Times New Roman,8.5" notitle

    set title "(b) Variasi sudut kemiringan (M = 20 kg)" font "Times New Roman,10"
    set yrange [0:8.0]
    set ylabel "Nilai besaran" font "Times New Roman,9.5"
    plot DATAFILE index 2 using ($0-0.18):2:xtic(1) with boxes lc rgb "#0072B2" title "Percepatan a (m/s^2)", \
         DATAFILE index 2 using ($0+0.18):3 with boxes lc rgb "#D55E00" title "Waktu t_{target} (s)", \
         DATAFILE index 2 using ($0-0.18):($2+0.30):(sprintf("%.1f",$2)) with labels font "Times New Roman,8.5" notitle, \
         DATAFILE index 2 using ($0+0.18):($3+0.30):(sprintf("%.1f",$3)) with labels font "Times New Roman,8.5" notitle

    unset multiplot
    set output
}

# ==============================================================================
# FIG 5: NERACA ENERGI MEKANIK (+30 DEG) (DARI INDEX 7 & INDEX 3)
# ==============================================================================
reset
do for [fmt in "png pdf"] {
    if (fmt eq "png") {
        set terminal pngcairo size 1050,1440 enhanced font "Times New Roman,11" lw 1.5
        set output "figures_paper/fig5_energi.png"
    } else {
        set terminal pdfcairo size 3.5,4.8 enhanced font "Times New Roman,9" lw 1.5
        set output "figures_paper/fig5_energi.pdf"
    }

    set multiplot layout 2,1 margins 0.15,0.96,0.08,0.94 spacing 0.14
    set grid lw 0.7 lc rgb "#D8D8D8"
    set border lw 1.2
    set tics out nomirror font "Times New Roman,9"

    set title "(a) Evolusi energi terhadap waktu ({/Symbol q} = +30 deg, M = 20 kg)" font "Times New Roman,9.5"
    set xlabel "Waktu t (s)" font "Times New Roman,9.5"
    set ylabel "Energi (kJ)" font "Times New Roman,9.5"
    set xrange [0:6]
    set yrange [0:15.5]
    set key top left box opaque font "Times New Roman,8"
    plot DATAFILE index 7 every ::0::12 using 1:5 with lines lw 2.2 lc rgb "#000000" title "W_{motor}", \
         DATAFILE index 7 every ::0::12 using 1:6 with lines lw 1.8 lc rgb "#0072B2" title "E_p gravitasi", \
         DATAFILE index 7 every ::0::12 using 1:7 with lines lw 1.8 lc rgb "#D55E00" title "E_{k,rot} drum", \
         DATAFILE index 7 every ::0::12 using 1:8 with lines lw 1.8 lc rgb "#009E73" title "E_{k,tr} sabuk+beban", \
         DATAFILE index 7 every ::0::12 using 1:9 with lines dt 2 lw 1.8 lc rgb "#CC79A7" title "Total energi"

    unset key
    set grid y lw 0.7 lc rgb "#D8D8D8"
    set title "(b) Distribusi energi pada t = 6.0 s (W_{motor} = 14.4 kJ)" font "Times New Roman,9.5"
    set xlabel "Komponen energi" font "Times New Roman,9.5"
    set ylabel "Kontribusi terhadap W_{motor} (%)" font "Times New Roman,9.5"
    set xrange [-0.6:2.6]
    set yrange [0:62]
    set style fill solid 0.85 border -1
    set boxwidth 0.48
    plot DATAFILE index 3 using 0:2:xtic(1) with boxes lc rgb "#0072B2" notitle, \
         DATAFILE index 3 using 0:($2+2.3):(sprintf("%.0f%% (%.0f J)",$2,$3)) with labels font "Times New Roman,8.5" notitle

    unset multiplot
    set output
}

# ==============================================================================
# FIG 6: VERIFIKASI NUMERIK VS ANALITIK (+30 DEG) (DARI INDEX 7)
# ==============================================================================
reset
do for [fmt in "png pdf"] {
    if (fmt eq "png") {
        set terminal pngcairo size 1050,1380 enhanced font "Times New Roman,11" lw 1.5
        set output "figures_paper/fig6_verifikasi.png"
    } else {
        set terminal pdfcairo size 3.5,4.6 enhanced font "Times New Roman,9" lw 1.5
        set output "figures_paper/fig6_verifikasi.pdf"
    }

    set multiplot layout 2,1 margins 0.16,0.96,0.08,0.94 spacing 0.14
    set grid lw 0.7 lc rgb "#D8D8D8"
    set border lw 1.2
    set tics out nomirror font "Times New Roman,9"

    set title "(a) Perbandingan kecepatan numerik vs analitik (+30 deg)" font "Times New Roman,9.5"
    set xlabel "Waktu t (s)" font "Times New Roman,9.5"
    set ylabel "Kecepatan v (m/s)" font "Times New Roman,9.5"
    set xrange [0:8]
    set yrange [1e-6:*]
    set key bottom right box opaque font "Times New Roman,8.5"
    plot DATAFILE index 7 using 1:3 with lines lw 3.0 lc rgb "#888888" title "Solusi analitik eksak", \
         DATAFILE index 7 using 1:2 with points pt 7 ps 0.85 lc rgb "#D55E00" title "Integrasi Euler (dt = 5 ms)"

    unset key
    set title "(b) Galat mutlak kecepatan |v_{num} - v_{an}|" font "Times New Roman,9.5"
    set xlabel "Waktu t (s)" font "Times New Roman,9.5"
    set ylabel "Galat mutlak (m/s)" font "Times New Roman,9.5"
    set yrange [1e-17:1e-13]
    set logscale y
    set format y "10^{%L}"
    set xrange [0:8]
    plot DATAFILE index 7 using 1:4 with linespoints pt 7 ps 0.65 lw 1.5 lc rgb "#0072B2" notitle

    unset multiplot
    set output
}

# ==============================================================================
# FIG 7: RESOLUSI ROTARY ENCODER & AMBANG SELIP (DARI INDEX 4)
# ==============================================================================
reset
set grid lw 0.7 lc rgb "#D8D8D8"
set border lw 1.2
set tics out nomirror font "Times New Roman,9"
set logscale xy
set format x "%g"
set format y "%g"
set xlabel "Resolusi rotary encoder (PPR)" font "Times New Roman,10"
set ylabel "Galat kuantisasi {/Symbol D}v (m/s)" font "Times New Roman,10"
set xrange [80:6500]
set yrange [0.004:0.6]
set key top right box opaque font "Times New Roman,8"

plot DATAFILE index 4 using 1:2 with linespoints pt 7 ps 1.0 lw 1.8 lc rgb "#0072B2" title "{/Symbol D}v kuantisasi (x4, T_s = 10 ms)", \
     0.25 with lines dt 2 lw 1.5 lc rgb "#D55E00" title "Ambang deteksi selip (0.25 m/s)", \
     DATAFILE index 4 every ::2::2 using 1:2 with points pt 13 ps 1.8 lc rgb "#000000" title "500 PPR terpilih (0.0628 m/s)"

eval export_single("fig7_encoder")

print "=================================================================="
print "SELESAI! 7 Grafik Paper (.pdf & .png) tersimpan di figures_paper/"
print "=================================================================="