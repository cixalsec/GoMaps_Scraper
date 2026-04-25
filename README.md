<div align="center">

```
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║   ██████╗  ███╗   ███╗ ██████╗  ███████╗                 ║
║  ██╔════╝  ████╗ ████║ ██╔══██╗ ██╔════╝                 ║
║  ██║  ███╗ ██╔████╔██║ ███████║ ███████╗                 ║
║  ██║   ██║ ██║╚██╔╝██║ ██╔══██║ ╚════██║                 ║
║  ╚██████╔╝ ██║ ╚═╝ ██║ ██║  ██║ ███████║                 ║
║   ╚═════╝  ╚═╝     ╚═╝ ╚═╝  ╚═╝ ╚══════╝                 ║
║                                                           ║
║         Google Maps Business Scraper  v3.1               ║
╚═══════════════════════════════════════════════════════════╝
```

<h1>🗺️ Google Maps Business Scraper</h1>

<p><strong>Ekstrak data bisnis dari Google Maps secara otomatis & cerdas</strong></p>

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Selenium](https://img.shields.io/badge/Selenium-Automation-43B02A?style=for-the-badge&logo=selenium&logoColor=white)](https://selenium.dev)
[![Chrome](https://img.shields.io/badge/Google_Chrome-Required-4285F4?style=for-the-badge&logo=googlechrome&logoColor=white)](https://www.google.com/chrome/)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)
[![Version](https://img.shields.io/badge/Version-3.1-red?style=for-the-badge)]()

<br/>

> *Tool otomatis untuk mengekstrak nama tempat, nomor telepon, alamat, website, dan link Google Maps dari hasil pencarian — dengan teknik anti-bot detection canggih.*

</div>

---

## ✨ Fitur Unggulan

<table>
<tr>
<td width="50%">

### 🔍 Pencarian Otomatis
Query kata kunci bebas pada Google Maps tanpa batas topik atau lokasi.

### 📋 Ekstraksi Detail Lengkap
Ambil **Nama**, **Telepon**, **Alamat**, **Website**, dan **Link Maps** dalam satu kali jalan.

### 🖱️ Scrolling Otomatis Humanis
Scroll bertahap yang meniru perilaku manusia asli — lebih aman, lebih natural.

</td>
<td width="50%">

### ⚡ Proses Paralel (Multi-Threading)
Jalankan **2–8 worker** secara bersamaan untuk hasil maksimal dalam waktu singkat.

### 🛡️ Anti-Bot Detection
Dilengkapi teknik anti-deteksi Google yang canggih agar tidak mudah diblokir.

### 📊 Output XLSX / TXT
Ekspor hasil ke **Excel (.xlsx)** atau **Text (.txt)** sesuai kebutuhan.

</td>
</tr>
</table>

---

## 🖥️ Persyaratan Sistem

| Komponen | Requirement |
|----------|-------------|
| 🐍 Python | `3.8` atau lebih baru |
| 🌐 Browser | Google Chrome (terinstal di sistem) |
| 📡 Internet | Koneksi stabil & tidak terputus |
| 💾 Storage | Minimal 200MB ruang kosong |

---

## 📦 Instalasi

**1. Clone repository ini:**
```bash
git clone https://github.com/username/gmaps-scraper.git
cd gmaps-scraper
```

**2. Install semua dependensi yang diperlukan:**
```bash
pip install selenium webdriver-manager pandas openpyxl
```

**3. Verifikasi instalasi:**
```bash
python -c "import selenium, pandas, openpyxl; print('✅ Semua dependensi siap!')"
```

> 💡 **Tips:** Disarankan menggunakan virtual environment untuk menghindari konflik package.
> ```bash
> python -m venv venv
> source venv/bin/activate   # Linux/Mac
> venv\Scripts\activate      # Windows
> pip install selenium webdriver-manager pandas openpyxl
> ```

---

## 🚀 Cara Penggunaan

```bash
python go.py
```

Setelah dijalankan, ikuti petunjuk interaktif di terminal:

```
┌─────────────────────────────────────────┐
│  [1] Masukkan kata kunci pencarian      │
│      contoh: "restoran padang jakarta"  │
│                                         │
│  [2] Tentukan nama file output          │
│      contoh: "hasil_scraping"           │
│                                         │
│  [3] Pilih jumlah worker (2-8)          │
│      rekomendasi: 3-4 untuk aman        │
│                                         │
│  [4] Pilih format output                │
│      → XLSX (Excel) atau TXT            │
└─────────────────────────────────────────┘
```

---

## 📁 Struktur Output

File hasil scraping akan berisi kolom-kolom berikut:

```
📊 hasil_scraping.xlsx
├── Nama          → Nama bisnis / tempat
├── Kata Kunci    → Query pencarian yang digunakan
├── Telepon       → Nomor telepon bisnis
├── Alamat        → Alamat lengkap
├── Website       → URL website resmi
└── Link Maps     → Direct link ke Google Maps
```

**Contoh hasil:**

| Nama | Telepon | Alamat | Website |
|------|---------|--------|---------|
| Warung Makan Sejahtera | +62 21 1234 5678 | Jl. Sudirman No. 10, Jakarta | warungsejatera.com |
| Restoran Padang Minang | +62 812 3456 7890 | Jl. Thamrin No. 5, Jakarta | - |

---

## ⚠️ Catatan Penting

> **Harap baca sebelum menggunakan:**

- ✅ **Gunakan secara bertanggung jawab** sesuai [Ketentuan Layanan Google](https://policies.google.com/terms)
- ⚡ **Hindari terlalu banyak worker** (max 4 disarankan) untuk mencegah pemblokiran IP
- ⏱️ **Jeda antar batch berjalan otomatis** — jangan dimatikan saat proses berlangsung
- 🔄 **Rotasi User-Agent** aktif secara default untuk keamanan ekstra
- 📌 Data yang dikumpulkan hanya untuk keperluan riset & bisnis yang sah

---

## 🛠️ Tech Stack

<div align="center">

![Python](https://img.shields.io/badge/-Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/-Selenium-43B02A?style=flat-square&logo=selenium&logoColor=white)
![Pandas](https://img.shields.io/badge/-Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![OpenPyXL](https://img.shields.io/badge/-OpenPyXL-217346?style=flat-square&logo=microsoftexcel&logoColor=white)
![Chrome](https://img.shields.io/badge/-ChromeDriver-4285F4?style=flat-square&logo=googlechrome&logoColor=white)

</div>

---

## 👤 Author

<div align="center">

<br/>

```
╔════════════════════════════════╗
║   Crafted with ❤️  by CIXAL   ║
║          Version 3.1           ║
╚════════════════════════════════╝
```

[![GitHub](https://img.shields.io/badge/GitHub-CIXAL-181717?style=for-the-badge&logo=github)](https://github.com/cixalsec)

<br/>

*"Automate the boring stuff, focus on what matters."*

</div>

---

<div align="center">
<sub>⭐ Jika tool ini membantu, jangan lupa kasih <strong>star</strong> di repo ini! ⭐</sub>
</div>
