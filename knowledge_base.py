"""Basis pengetahuan sistem pakar diagnosis jaringan Wi-Fi dan internet."""

CF_OPTIONS = {
    "Tidak Mengalami / Tidak Tahu": 0.0,
    "Sedikit Yakin / Jarang": 0.4,
    "Cukup Yakin": 0.6,
    "Yakin": 0.8,
    "Sangat Yakin": 1.0,
}

SYMPTOMS = {
    "G01": "SSID (nama jaringan Wi-Fi) tidak muncul di daftar jaringan perangkat",
    "G02": "Sinyal Wi-Fi sangat lemah atau sering terputus saat menjauh dari router",
    "G03": "Terhubung ke Wi-Fi, tetapi berstatus 'No Internet / Tidak Ada Akses Internet'",
    "G04": "Lampu indikator LOS / PON / Internet pada modem/ONT menyala merah atau berkedip tidak normal",
    "G05": "Seluruh perangkat di lokasi sama-sama tidak dapat mengakses internet",
    "G06": "Hanya satu perangkat tertentu yang bermasalah, sedangkan perangkat lain terhubung normal",
    "G07": "Muncul pesan konflik IP (IP Address Conflict) atau gagal memperoleh IP (DHCP Failed)",
    "G08": "Ping ke IP publik (misalnya 8.8.8.8) berhasil, tetapi akses domain (misalnya google.com) gagal",
    "G09": "Ping ke gateway lokal (192.168.1.1) mengalami Request Timed Out atau latency sangat tinggi",
    "G10": "Koneksi internet sangat lambat pada jam sibuk atau saat banyak perangkat streaming/download",
    "G11": "Perangkat router terasa sangat panas atau sering melakukan restart sendiri",
    "G12": "Gangguan muncul setelah perubahan pengaturan, kabel tertekuk/tertarik, atau jatuh tempo tagihan ISP",
}

CONCLUSIONS = {
    "K01": {
        "name": "Gangguan Jalur Fisik / Optik / Layanan ISP",
        "solution": (
            "Periksa kabel patch cord optik agar tidak tertekuk atau terlepas, cek status tagihan ISP, "
            "dan hubungi layanan pelanggan ISP apabila lampu indikator LOS/PON tetap bermasalah."
        ),
    },
    "K02": {
        "name": "Kesalahan Konfigurasi DNS atau IP / DHCP",
        "solution": (
            "Perbarui lease IP (ipconfig /release lalu ipconfig /renew), gunakan DNS publik seperti "
            "8.8.8.8 atau 1.1.1.1, dan pastikan DHCP Server aktif pada router."
        ),
    },
    "K03": {
        "name": "Jangkauan Sinyal Lemah / Interferensi Router",
        "solution": (
            "Pindahkan router ke area yang lebih terbuka dan strategis, hindari penghalang tebal/logam, "
            "ganti kanal Wi-Fi yang tidak padat, atau tambahkan access point/repeater."
        ),
    },
    "K04": {
        "name": "Router Overload / Overheating",
        "solution": (
            "Matikan router selama 5–10 menit (cold reboot) untuk menurunkan suhu dan membersihkan memori, "
            "serta letakkan perangkat di tempat dengan sirkulasi udara yang baik."
        ),
    },
    "K05": {
        "name": "Kongesti Bandwidth (Pemakaian Berlebih)",
        "solution": (
            "Batasi unduhan/unggah berukuran besar pada jam sibuk, aktifkan fitur QoS atau pembatasan bandwidth "
            "pada router, atau evaluasi kapasitas paket layanan internet."
        ),
    },
    "K06": {
        "name": "Gangguan pada Perangkat Klien (Client Adapter)",
        "solution": (
            "Lakukan Forget Network lalu sambungkan kembali, restart perangkat klien, jalankan flush DNS, "
            "atau perbarui driver kartu jaringan (Wi-Fi adapter) pada perangkat terkait."
        ),
    },
}

# Setiap aturan memiliki operator AND/OR, daftar gejala, kesimpulan, dan CF pakar.
RULES = [
    {"id": "R01", "conditions": ("AND", ["G04", "G05"]), "conclusion": "K01", "cf_expert": 0.90,
     "desc": "Indikator optik/internet bermasalah dan semua perangkat terdampak mengarah ke jalur ISP/fisik."},
    {"id": "R02", "conditions": ("AND", ["G03", "G04", "G12"]), "conclusion": "K01", "cf_expert": 0.85,
     "desc": "Tidak ada akses internet dengan indikator optik bermasalah pasca perubahan kabel/layanan."},
    {"id": "R03", "conditions": ("AND", ["G03", "G08"]), "conclusion": "K02", "cf_expert": 0.90,
     "desc": "Koneksi ke IP publik berhasil namun resolusi nama domain gagal menunjukkan masalah DNS."},
    {"id": "R04", "conditions": ("AND", ["G03", "G07"]), "conclusion": "K02", "cf_expert": 0.85,
     "desc": "Terhubung ke Wi-Fi tanpa internet disertai konflik IP atau kegagalan DHCP."},
    {"id": "R05", "conditions": ("AND", ["G02", "G09"]), "conclusion": "K03", "cf_expert": 0.80,
     "desc": "Sinyal melemah saat menjauh disertai ping ke gateway tidak stabil menunjukkan masalah jangkauan/sinyal."},
    {"id": "R06", "conditions": ("AND", ["G01", "G02"]), "conclusion": "K03", "cf_expert": 0.75,
     "desc": "SSID sulit ditemukan dan sinyal lemah mengarah pada interferensi kanal atau penempatan router."},
    {"id": "R07", "conditions": ("AND", ["G05", "G11"]), "conclusion": "K04", "cf_expert": 0.85,
     "desc": "Seluruh perangkat terputus sementara router panas atau sering restart menandakan overheating."},
    {"id": "R08", "conditions": ("AND", ["G01", "G11"]), "conclusion": "K04", "cf_expert": 0.80,
     "desc": "Pancaran SSID bermasalah disertai suhu router tinggi mengarah pada overload modul nirkabel."},
    {"id": "R09", "conditions": ("AND", ["G05", "G10"]), "conclusion": "K05", "cf_expert": 0.80,
     "desc": "Koneksi melambat pada jam sibuk secara merata menandakan kongesti bandwidth."},
    {"id": "R10", "conditions": ("AND", ["G09", "G10"]), "conclusion": "K05", "cf_expert": 0.75,
     "desc": "Latency tinggi saat trafik padat menandakan antrean paket akibat pemakaian berlebih."},
    {"id": "R11", "conditions": ("AND", ["G03", "G06"]), "conclusion": "K06", "cf_expert": 0.85,
     "desc": "Tidak ada akses internet hanya pada satu perangkat menandakan gangguan lokal pada klien."},
    {"id": "R12", "conditions": ("AND", ["G06", "G07"]), "conclusion": "K06", "cf_expert": 0.80,
     "desc": "Konflik IP pada satu perangkat tertentu mengarah pada konfigurasi atau cache jaringan perangkat klien."},
]
