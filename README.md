# Sistem Pakar Diagnosis Masalah Jaringan Wi-Fi & Koneksi Internet

## 1. Deskripsi dan Identitas

Aplikasi ini merupakan prototipe sistem pakar berbasis web untuk membantu mengidentifikasi kemungkinan penyebab gangguan jaringan Wi-Fi dan koneksi internet berdasarkan gejala yang dipilih pengguna.

- **Nama aplikasi:** Sistem Pakar Diagnosis Masalah Jaringan Wi-Fi & Koneksi Internet
- **Domain:** Troubleshooting jaringan Wi-Fi dan internet
- **Metode:** Forward Chaining dan Certainty Factor (CF)
- **Pembuat:** [Isi nama lengkap]
- **NIM:** [Isi NIM]
- **Program Studi/Kelas:** [Isi program studi dan kelas]

> Aplikasi ini dibuat untuk keperluan akademik. Hasilnya berupa indikasi awal berdasarkan aturan yang tersedia, bukan pemantauan jaringan secara real-time atau pengganti pemeriksaan teknisi.

## 2. Teknologi dan Cara Menjalankan

### Teknologi
- Python 3.10 atau lebih baru
- Streamlit
- Modul Python bawaan: `unittest`, `json`

### Menjalankan di komputer lokal
1. Pastikan Python sudah terpasang.
2. Buka terminal/Command Prompt pada folder project.
3. Buat virtual environment (disarankan):
   - Windows: `python -m venv .venv`
   - Aktifkan: `.venv\\Scripts\\activate`
4. Instal dependensi: `pip install -r requirements.txt`
5. Jalankan aplikasi: `streamlit run app.py`
6. Buka alamat lokal yang ditampilkan Streamlit di terminal (biasanya `http://localhost:8501`).

## 3. Basis Pengetahuan (Knowledge Base)

### Gejala/Fakta

| Kode | Gejala |
|---|---|
| G01 | SSID tidak muncul di daftar jaringan |
| G02 | Sinyal lemah/sering terputus saat menjauh dari router |
| G03 | Terhubung ke Wi-Fi tetapi tidak ada akses internet |
| G04 | Indikator LOS/PON/Internet modem tidak normal |
| G05 | Semua perangkat di lokasi tidak dapat mengakses internet |
| G06 | Hanya satu perangkat yang bermasalah |
| G07 | Konflik IP atau DHCP gagal |
| G08 | Ping IP publik berhasil tetapi domain gagal diakses |
| G09 | Ping gateway lokal timeout atau latency tinggi |
| G10 | Internet lambat pada jam sibuk/banyak perangkat |
| G11 | Router panas atau sering restart |
| G12 | Gangguan setelah perubahan pengaturan, kabel bermasalah, atau tagihan ISP jatuh tempo |

### Tingkat keyakinan pengguna

| Pilihan | Nilai CF |
|---|---:|
| Tidak Mengalami / Tidak Tahu | 0.0 |
| Sedikit Yakin / Jarang | 0.4 |
| Cukup Yakin | 0.6 |
| Yakin | 0.8 |
| Sangat Yakin | 1.0 |

### Kesimpulan

| Kode | Kesimpulan |
|---|---|
| K01 | Gangguan Jalur Fisik / Optik / Layanan ISP |
| K02 | Kesalahan Konfigurasi DNS atau IP / DHCP |
| K03 | Jangkauan Sinyal Lemah / Interferensi Router |
| K04 | Router Overload / Overheating |
| K05 | Kongesti Bandwidth (Pemakaian Berlebih) |
| K06 | Gangguan pada Perangkat Klien (Client Adapter) |

### Aturan IF-THEN

| Aturan | Kondisi IF | Kesimpulan THEN | CF Pakar |
|---|---|---|---:|
| R01 | G04 AND G05 | K01 | 0.90 |
| R02 | G03 AND G04 AND G12 | K01 | 0.85 |
| R03 | G03 AND G08 | K02 | 0.90 |
| R04 | G03 AND G07 | K02 | 0.85 |
| R05 | G02 AND G09 | K03 | 0.80 |
| R06 | G01 AND G02 | K03 | 0.75 |
| R07 | G05 AND G11 | K04 | 0.85 |
| R08 | G01 AND G11 | K04 | 0.80 |
| R09 | G05 AND G10 | K05 | 0.80 |
| R10 | G09 AND G10 | K05 | 0.75 |
| R11 | G03 AND G06 | K06 | 0.85 |
| R12 | G06 AND G07 | K06 | 0.80 |

**Catatan sumber basis pengetahuan:** gejala, aturan, nilai CF pakar, kesimpulan, dan rekomendasi pada prototipe ini merupakan rancangan basis pengetahuan proyek. Sebelum pengumpulan, cantumkan referensi teknis yang benar-benar digunakan untuk memvalidasi aturan dan nilai CF, atau validasi melalui wawancara pakar/teknisi dan jelaskan prosesnya. Jangan menyebut nilai CF sebagai hasil wawancara jika belum dilakukan.

## 4. Metode Inferensi dan Contoh Perhitungan

### Forward Chaining
Forward Chaining dimulai dari fakta/gejala yang dipilih pengguna. Sistem memeriksa kondisi setiap aturan. Aturan AND aktif jika semua gejala pada aturan memiliki nilai CF pengguna lebih dari 0. Jika suatu aturan menggunakan OR, aturan aktif jika setidaknya satu gejala bernilai lebih dari 0.

Untuk kondisi AND, CF pengguna gabungan diambil dari nilai minimum gejala. Untuk OR, diambil dari nilai maksimum gejala.

### Certainty Factor
Nilai CF aturan dihitung dengan:

`CF_rule = CF_pakar × CF_pengguna`

Jika beberapa aturan menghasilkan kesimpulan yang sama, nilai positif digabungkan dengan:

`CF_gabungan = CF_lama + CF_baru × (1 - CF_lama)`

### Contoh penelusuran
Misalnya pengguna memilih:
- G03 = 0.8 (Yakin)
- G08 = 1.0 (Sangat Yakin)

Aturan R03 (`IF G03 AND G08 THEN K02`) aktif karena kedua gejala memiliki nilai lebih dari 0.

- CF pengguna = min(0.8, 1.0) = 0.8
- CF pakar R03 = 0.90
- CF aturan = 0.90 × 0.8 = 0.72
- Kesimpulan K02 memperoleh CF 0.72 atau 72%

Jika ada aturan lain yang aktif dan menghasilkan K02, nilainya digabungkan menggunakan rumus CF gabungan di atas.

## 5. Fitur Penjelasan (Explanation Facility)

Setelah pengguna menekan tombol **Jalankan Diagnosis**, aplikasi menampilkan:
1. Diagnosis utama dengan kode dan nama kesimpulan.
2. Nilai CF dan persentase keyakinan.
3. Rekomendasi penanganan.
4. Kemungkinan diagnosis lainnya jika ada.
5. Daftar aturan aktif, termasuk kondisi, CF pakar, CF pengguna, CF aturan, dan CF gabungan.
6. Langkah inferensi yang memperlihatkan proses perhitungan.

Jika gejala yang dipilih tidak memenuhi aturan mana pun, aplikasi menampilkan informasi bahwa belum ada aturan lengkap yang aktif.

## 6. Skenario Pengujian

Kasus uji disimpan di `tests/test_cases.json` dan dapat dijalankan dengan perintah `python -m unittest discover -s tests -v`.

| ID | Input gejala | Hasil yang diharapkan |
|---|---|---|
| TC01 | G04=1.0, G05=0.8 | K01 |
| TC02 | G03=0.8, G08=1.0 | K02 |
| TC03 | G02=0.8, G09=0.6 | K03 |
| TC04 | G05=0.8, G11=1.0 | K04 |
| TC05 | G05=0.8, G10=0.8 | K05 |
| TC06 | G03=0.8, G06=1.0 | K06 |
| TC07 | G01=0.8 | Tidak ada aturan aktif |
| TC08 | G03=0.8, G08=0.8, G07=0.6 | K02; dua aturan K02 digabung |

**Hasil aktual dan status:** jalankan pengujian pada perangkat sebelum pengumpulan, lalu catat hasil aktual (lulus/gagal) berdasarkan keluaran program. File pengujian otomatis memeriksa hasil yang diharapkan.

## 7. Struktur Direktori

```text
sistem-pakar-wifi/
├── app.py
├── inference_engine.py
├── knowledge_base.py
├── requirements.txt
├── README.md
└── tests/
    ├── test_cases.json
    └── test_inference.py
```

## 8. Menjalankan Pengujian

Dari folder utama project, jalankan:

```bash
python -m unittest discover -s tests -v
```

Pastikan seluruh pengujian berhasil sebelum mengumpulkan tugas.

## 9. Deployment Online

Project menggunakan Streamlit sehingga tidak dijalankan langsung dengan GitHub Pages.

1. Upload seluruh isi folder project ke repository GitHub.
2. Masuk ke Streamlit Community Cloud dan hubungkan akun GitHub.
3. Buat aplikasi baru dari repository tersebut.
4. Pilih branch yang digunakan (umumnya `main`) dan file utama `app.py`.
5. Deploy, lalu uji tautan aplikasi dari browser.

Jangan memasukkan password, token, atau data rahasia ke repository publik.
