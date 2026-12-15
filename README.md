# Analisis Dinamika Rotasi dan Simulasi Sistem Belt Conveyor

Repositori ini berisi kode simulasi numerik, skrip visualisasi grafik, serta dokumen *paper* untuk kajian dinamika rotasi pada sistem *belt conveyor* dengan variasi beban dan sudut kemiringan.

## Struktur Direktori
* **`Python/`** — Skrip simulasi komputasi untuk menghitung parameter dinamika rotasi sistem konveyor.
* **`Gnuplot/`** — Skrip Gnuplot (`.gp`) untuk menghasilkan grafik dari data keluaran simulasi.
* **`main_Rotasi_Fisiter.tex`** — Kode sumber LaTeX untuk penyusunan naskah *paper*.
* **`Paper Fisiter-Belt Konveyor.pdf`** — Dokumen lengkap *paper* hasil akhir.

## Cara Menjalankan Simulasi
1. Pastikan **Python 3** dan **Gnuplot** sudah terpasang di perangkat.
2. Jalankan skrip simulasi di dalam folder `Python/` untuk menghasilkan data numerik.
3. Jalankan skrip pada folder `Gnuplot/` untuk memplot grafik hasil simulasi:
   ```bash
   gnuplot nama_file.gp
   ```

## Penulis
* **Muhammad Iqbal Pratama** - Institut Teknologi Sepuluh Nopember (ITS)
* **Indah Tri Aulia Zahra** - Institut Teknologi Sepuluh Nopember (ITS)
