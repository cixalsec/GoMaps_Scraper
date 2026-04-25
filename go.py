from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException, StaleElementReferenceException
from webdriver_manager.chrome import ChromeDriverManager
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.parse import quote
import pandas as pd
import threading
import random
import time
import os

# ── ANSI Color Codes ──────────────────────────────────────────────────────────
R    = "\033[91m"
G    = "\033[92m"
Y    = "\033[93m"
B    = "\033[94m"
M    = "\033[95m"
C    = "\033[96m"
W    = "\033[97m"
DIM  = "\033[2m"
BOLD = "\033[1m"
RESET= "\033[0m"

_print_lock   = threading.Lock()
_counter_lock = threading.Lock()
_done_count   = 0
_skip_count   = 0

def safe_print(*args, **kwargs):
    with _print_lock:
        print(*args, **kwargs)

def print_banner():
    banner = f"""
{B}╔══════════════════════════════════════════════════════════╗ {RESET}
{B}║{RESET}  {BOLD}{M}  ██████╗ ██╗      █████╗  ██████╗███████╗{RESET}                 {B}║{RESET}
{B}║{RESET}  {BOLD}{M}  ██╔══██╗██║     ██╔══██╗██╔════╝██╔════╝{RESET}                 {B}║{RESET}
{B}║{RESET}  {BOLD}{M}  ██████╔╝██║     ███████║██║     █████╗  {RESET}                 {B}║{RESET}
{B}║{RESET}  {BOLD}{M}  ██╔═══╝ ██║     ██╔══██║██║     ██╔══╝  {RESET}                 {B}║{RESET}
{B}║{RESET}  {BOLD}{M}  ██║     ███████╗██║  ██║╚██████╗███████╗{RESET}                 {B}║{RESET}
{B}║{RESET}  {BOLD}{M}  ╚═╝     ╚══════╝╚═╝  ╚═╝ ╚═════╝╚══════╝{RESET}                 {B}║{RESET}
{B}║{RESET}                                                              {B}║{RESET}
{B}║{RESET}  {BOLD}{Y}  ███████╗ ██████╗██████╗  █████╗ ██████╗ ███████╗██████╗ {RESET} {B}║{RESET}
{B}║{RESET}  {BOLD}{Y}  ██╔════╝██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔════╝██╔══██╗{RESET} {B}║{RESET}
{B}║{RESET}  {BOLD}{Y}  ███████╗██║     ██████╔╝███████║██████╔╝█████╗  ██████╔╝{RESET} {B}║{RESET}
{B}║{RESET}  {BOLD}{Y}  ╚════██║██║     ██╔══██╗██╔══██║██╔═══╝ ██╔══╝  ██╔══██╗{RESET} {B}║{RESET}
{B}║{RESET}  {BOLD}{Y}  ███████║╚██████╗██║  ██║██║  ██║██║     ███████╗██║  ██║{RESET} {B}║{RESET}
{B}║{RESET}  {BOLD}{Y}  ╚══════╝ ╚═════╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝     ╚══════╝╚═╝  ╚═╝{RESET} {B}║{RESET}
{B}║{RESET}                                                              {B}║{RESET}
{B}║{RESET}         {DIM}{W}Google Maps Business Data Collector  {M}[PARALLEL]{RESET}   {B}║{RESET}
{B}║{RESET}                    {BOLD}{G}By : CIXAL  v3.1{RESET}                         {B}║{RESET}
{B}╚══════════════════════════════════════════════════════════╝{RESET}
"""
    print(banner)


def log_info(msg):  safe_print(f"{C}[INFO]{RESET} {msg}")
def log_ok(msg):    safe_print(f"{G}[OK]{RESET}   {msg}")
def log_warn(msg):  safe_print(f"{Y}[WARN]{RESET} {msg}")
def log_err(msg):   safe_print(f"{R}[ERR]{RESET}  {msg}")

def log_data(idx, total, nama, telepon, alamat, website):
    with _print_lock:
        print(f"  {B}[{idx}/{total}]{RESET} {BOLD}{W}{nama}{RESET}")
        print(f"         {C}{'Telepon':<10}{RESET}: {G}{telepon}{RESET}")
        print(f"         {C}{'Alamat':<10}{RESET}: {G}{alamat if alamat else DIM+'-'+RESET}{RESET}")
        print(f"         {C}{'Website':<10}{RESET}: {M}{website if website else DIM+'-'+RESET}{RESET}")


# ── Daftar User-Agent acak ────────────────────────────────────────────────────
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:124.0) Gecko/20100101 Firefox/124.0",
]

# ── Chrome Options anti-deteksi ───────────────────────────────────────────────
def buat_driver():
    """Buat instance Chrome baru dengan teknik anti-bot detection."""
    ua = random.choice(USER_AGENTS)

    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")           # headless mode baru (lebih mirip browser asli)
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1366,768")
    options.add_argument("--disable-extensions")
    options.add_argument("--disable-infobars")
    options.add_argument(f"--user-agent={ua}")

    # ── Anti-deteksi: sembunyikan tanda-tanda automation ──────────────────────
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation", "enable-logging"])
    options.add_experimental_option("useAutomationExtension", False)

    # ── Nonaktifkan gambar untuk lebih cepat ──────────────────────────────────
    options.add_experimental_option("prefs", {
        "profile.managed_default_content_settings.images": 2,
        "profile.default_content_setting_values.notifications": 2,
    })

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    # ── Hapus properti navigator.webdriver via CDP ────────────────────────────
    driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {
        "source": """
            Object.defineProperty(navigator, 'webdriver', { get: () => undefined });
            Object.defineProperty(navigator, 'plugins', { get: () => [1, 2, 3] });
            Object.defineProperty(navigator, 'languages', { get: () => ['id-ID', 'id', 'en-US'] });
            window.chrome = { runtime: {} };
        """
    })

    return driver


def jeda_manusiawi(min_detik=1.5, max_detik=4.0):
    """Jeda acak untuk meniru perilaku manusia."""
    waktu = random.uniform(min_detik, max_detik)
    time.sleep(waktu)


def scroll_manusiawi(driver, elemen):
    """Scroll panel secara bertahap seperti manusia (bukan langsung ke bawah)."""
    tinggi_sekarang = driver.execute_script("return arguments[0].scrollTop", elemen)
    tinggi_total    = driver.execute_script("return arguments[0].scrollHeight", elemen)
    langkah         = random.randint(300, 600)  # scroll per "ayunan"

    while tinggi_sekarang < tinggi_total:
        tinggi_sekarang += langkah
        driver.execute_script(
            "arguments[0].scrollTop = arguments[1]", elemen, tinggi_sekarang
        )
        time.sleep(random.uniform(0.3, 0.8))  # jeda kecil antar scroll


# ── Phase 1: Kumpulkan semua link dari panel pencarian ────────────────────────
def kumpulkan_link(kata_kunci):
    log_info("Phase 1 — Membuka browser utama untuk kumpulkan link...")
    driver = buat_driver()
    wait   = WebDriverWait(driver, 10)

    url = f"https://www.google.com/maps/search/{quote(kata_kunci)}"
    log_info(f"Membuka: {C}{url}{RESET}")
    driver.get(url)

    # Jeda manusiawi setelah buka halaman
    jeda_manusiawi(2.0, 4.0)

    # Tunggu feed muncul
    try:
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "div[role='feed']"))
        )
    except TimeoutException:
        time.sleep(2)

    # Tutup popup consent
    try:
        tombol = WebDriverWait(driver, 4).until(EC.element_to_be_clickable(
            (By.XPATH, "//button[@jsname='higCR'] | //button[@jsname='b3VHJd']")
        ))
        tombol.click()
        log_ok("Popup consent ditutup.")
        jeda_manusiawi(1.0, 2.0)
        WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "div[role='feed']"))
        )
    except TimeoutException:
        log_info("Tidak ada popup consent.")

    # Scroll panel hasil pencarian
    log_info("Scrolling panel hasil pencarian...")
    try:
        panel = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div[role='feed']")))
    except TimeoutException:
        log_warn("Panel feed tidak ditemukan.")
        driver.quit()
        return []

    jumlah_sebelumnya = 0
    tidak_berubah     = 0

    while True:
        # Scroll manusiawi (bertahap) bukan langsung ke bawah
        scroll_manusiawi(driver, panel)
        jeda_manusiawi(1.0, 2.5)

        items           = driver.find_elements(By.CSS_SELECTOR, "div[role='feed'] > div > div[jsaction]")
        jumlah_sekarang = len(items)
        safe_print(f"  {DIM}Item ditemukan:{RESET} {Y}{jumlah_sekarang}{RESET}")

        if jumlah_sekarang == jumlah_sebelumnya:
            tidak_berubah += 1
            if tidak_berubah >= 3:
                log_ok("Sudah sampai bawah.")
                break
        else:
            tidak_berubah = 0
        jumlah_sebelumnya = jumlah_sekarang

        try:
            akhir = driver.find_element(By.XPATH,
                "//*[contains(text(),'Anda telah mencapai') or contains(text(),\"You've reached the end\")]")
            if akhir:
                log_ok("Teks akhir daftar ditemukan.")
                break
        except NoSuchElementException:
            pass

    # Kumpulkan link unik
    raw   = driver.find_elements(By.CSS_SELECTOR, "div[role='feed'] a[href*='/maps/place/']")
    seen  = set()
    links = []
    for el in raw:
        href = el.get_attribute("href")
        if href and href not in seen:
            seen.add(href)
            links.append(href)

    driver.quit()
    safe_print(f"\n  {BOLD}{W}Total tempat ditemukan:{RESET} {Y}{len(links)}{RESET}\n")
    return links


# ── Phase 2: Worker — ambil detail satu link ──────────────────────────────────
def ambil_detail_worker(args):
    """
    Dijalankan di thread terpisah.
    Membuat browser sendiri, buka link, ambil data, tutup browser.
    Return dict hasil atau None jika skip/gagal.
    """
    global _done_count, _skip_count

    idx, total, link, kata_kunci = args

    driver = None
    try:
        driver = buat_driver()
        wait   = WebDriverWait(driver, 10)

        driver.get(link)

        # Jeda manusiawi setelah buka halaman detail
        jeda_manusiawi(1.5, 3.5)

        # Tunggu judul muncul
        try:
            WebDriverWait(driver, 8).until(
                EC.presence_of_element_located(
                    (By.CSS_SELECTOR, "h1.DUwDvf, h1[class*='fontHeadlineLarge']")
                )
            )
        except TimeoutException:
            pass

        # ── Ambil nama ────────────────────────────────────────────────────────
        nama = ""
        try:
            nama = wait.until(EC.presence_of_element_located(
                (By.CSS_SELECTOR, "h1.DUwDvf, h1[class*='fontHeadlineLarge']")
            )).text.strip()
        except TimeoutException:
            pass

        # ── Tunggu info items ─────────────────────────────────────────────────
        try:
            wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div[data-item-id]")))
        except TimeoutException:
            pass

        telepon = ""
        alamat  = ""
        website = ""

        # ── Ambil dari div[data-item-id] ──────────────────────────────────────
        try:
            for item in driver.find_elements(By.CSS_SELECTOR, "div[data-item-id]"):
                try:
                    data_id = item.get_attribute("data-item-id") or ""
                    teks    = item.text.strip()
                    if "phone" in data_id or "tel" in data_id:
                        telepon = teks
                    elif "address" in data_id or "laddr" in data_id:
                        alamat = teks
                except StaleElementReferenceException:
                    continue
        except Exception:
            pass

        # ── Ambil website ─────────────────────────────────────────────────────
        try:
            web_el  = driver.find_element(
                By.CSS_SELECTOR, "a[data-item-id*='authority'], a[data-item-id*='website']"
            )
            website = web_el.get_attribute("href") or web_el.text.strip()
        except NoSuchElementException:
            pass

        if not website:
            try:
                web_el  = driver.find_element(By.XPATH,
                    "//a[contains(@aria-label,'Website') or contains(@aria-label,'website') or contains(@aria-label,'Situs')]"
                )
                website = web_el.get_attribute("href") or web_el.text.strip()
            except NoSuchElementException:
                pass

        # ── Fallback button untuk telepon/alamat ──────────────────────────────
        if not telepon or not alamat:
            try:
                for btn in driver.find_elements(By.CSS_SELECTOR, "button[data-item-id], a[data-item-id]"):
                    try:
                        data_id = btn.get_attribute("data-item-id") or ""
                        aria    = btn.get_attribute("aria-label") or ""
                        teks    = btn.text.strip()
                        if not telepon and ("phone" in data_id or "tel" in data_id):
                            telepon = aria.replace("Telepon: ", "").replace("Phone: ", "").strip() or teks
                        if not alamat and ("address" in data_id or "laddr" in data_id):
                            alamat = aria.replace("Alamat: ", "").replace("Address: ", "").strip() or teks
                    except StaleElementReferenceException:
                        continue
            except Exception:
                pass

        # ── Skip jika tidak ada telepon ───────────────────────────────────────
        if not telepon:
            with _counter_lock:
                _skip_count += 1
            log_warn(f"Skip [{idx}/{total}] '{nama}' — tidak ada nomor telepon.")
            return None

        # ── Sukses ────────────────────────────────────────────────────────────
        with _counter_lock:
            _done_count += 1

        log_data(idx, total, nama, telepon, alamat, website)

        return {
            "Nama"       : nama,
            "Telepon"    : telepon,
            "Alamat"     : alamat,
            "Website"    : website,
            "Kata Kunci" : kata_kunci,
            "Link"       : link,
        }

    except Exception as e:
        log_err(f"[{idx}/{total}] Gagal: {e}")
        return None
    finally:
        if driver:
            try:
                driver.quit()
            except Exception:
                pass


# ── Phase 2: Koordinator paralel dengan jeda antar batch ─────────────────────
def proses_paralel(links, kata_kunci, max_workers=3):
    log_info(f"Phase 2 — Memproses {Y}{len(links)}{RESET} link dengan {M}{max_workers}{RESET} worker paralel...")
    safe_print(f"  {DIM}{'─' * 50}{RESET}\n")

    total = len(links)
    args  = [(i + 1, total, link, kata_kunci) for i, link in enumerate(links)]

    hasil       = []
    UKURAN_BATCH = max_workers * 2  # proses per batch agar bisa jeda

    for i in range(0, len(args), UKURAN_BATCH):
        batch = args[i:i + UKURAN_BATCH]
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            futures = {executor.submit(ambil_detail_worker, a): a for a in batch}
            for future in as_completed(futures):
                result = future.result()
                if result:
                    hasil.append(result)

        # Jeda antar batch supaya tidak kena rate-limit
        if i + UKURAN_BATCH < len(args):
            jeda = random.uniform(3.0, 7.0)
            safe_print(f"  {DIM}[Batch selesai] Jeda {jeda:.1f}s sebelum batch berikutnya...{RESET}")
            time.sleep(jeda)

    return hasil


# ── Simpan TXT ────────────────────────────────────────────────────────────────
def simpan_txt(data_hasil, nama_file):
    with open(nama_file, "w", encoding="utf-8") as f:
        f.write("BUSINESS PLACE SCRAPER — By CIXAL\n")
        f.write(f"Total data: {len(data_hasil)}\n")
        f.write("=" * 65 + "\n\n")
        for i, item in enumerate(data_hasil, 1):
            f.write(f"[{i}] {item['Nama']}\n")
            f.write(f"    Kata Kunci : {item['Kata Kunci']}\n")
            f.write(f"    Telepon    : {item['Telepon']}\n")
            f.write(f"    Alamat     : {item['Alamat'] if item['Alamat'] else '-'}\n")
            f.write(f"    Website    : {item['Website'] if item['Website'] else '-'}\n")
            f.write(f"    Link       : {item['Link']}\n")
            f.write("-" * 65 + "\n")


# ── Main ──────────────────────────────────────────────────────────────────────
os.system("")   # Aktifkan ANSI color di Windows
print_banner()

print(f"{BOLD}{W}  [ INPUT ]{RESET}")
print(f"  {DIM}{'─' * 50}{RESET}")

kata_kunci_input = input(f"  {C}» Kata kunci pencarian{RESET}           : ").strip()
if not kata_kunci_input:
    kata_kunci_input = "smp di cibinong"
    print(f"  {DIM}Default: {kata_kunci_input}{RESET}")

nama_file_input = input(f"  {C}» Nama file output (tanpa ekstensi){RESET} : ").strip()
if not nama_file_input:
    nama_file_input = kata_kunci_input.replace(" ", "_")
    print(f"  {DIM}Default: {nama_file_input}{RESET}")

print(f"\n  {BOLD}{W}  Jumlah worker paralel:{RESET}")
print(f"  {G}  [1]{RESET} 2 worker  {DIM}(aman, koneksi lambat){RESET}")
print(f"  {Y}  [2]{RESET} 3 worker  {DIM}(default, direkomendasikan){RESET}")
print(f"  {M}  [3]{RESET} 5 worker  {DIM}(cepat, butuh koneksi stabil){RESET}")
print(f"  {R}  [4]{RESET} 8 worker  {DIM}(sangat cepat, risiko rate-limit){RESET}")
pilihan_worker = input(f"  {C}» Pilihan (1/2/3/4){RESET} : ").strip()

worker_map  = {"1": 2, "2": 3, "3": 5, "4": 8}
max_workers = worker_map.get(pilihan_worker, 3)
if pilihan_worker not in worker_map:
    print(f"  {DIM}Pilihan tidak dikenal, menggunakan 3 worker.{RESET}")

print(f"\n  {BOLD}{W}  Pilih format output:{RESET}")
print(f"  {G}  [1]{RESET} xlsx  {DIM}(Excel){RESET}")
print(f"  {Y}  [2]{RESET} txt   {DIM}(Text){RESET}")
pilihan_format = input(f"  {C}» Pilihan (1/2){RESET} : ").strip()

if pilihan_format == "2":
    format_output = "txt"
else:
    format_output = "xlsx"
    if pilihan_format not in ("1", "2"):
        log_warn("Pilihan tidak dikenal, menggunakan xlsx.")

print(f"\n  {DIM}{'─' * 50}{RESET}")
print(f"  {G}Kata kunci :{RESET} {BOLD}{kata_kunci_input}{RESET}")
print(f"  {G}Workers    :{RESET} {BOLD}{M}{max_workers}{RESET}")
print(f"  {G}Format     :{RESET} {BOLD}{format_output.upper()}{RESET}")
print(f"  {G}File       :{RESET} {BOLD}{nama_file_input}.{format_output}{RESET}")
print(f"  {DIM}{'─' * 50}{RESET}\n")

# ── Jalankan ──────────────────────────────────────────────────────────────────
waktu_mulai = time.time()

links = kumpulkan_link(kata_kunci_input)

if not links:
    print(f"\n{R}  ✘ Tidak ada link yang ditemukan.{RESET}\n")
    exit()

hasil = proses_paralel(links, kata_kunci_input, max_workers=max_workers)

waktu_selesai = time.time()
durasi        = waktu_selesai - waktu_mulai

# ── Simpan ────────────────────────────────────────────────────────────────────
if hasil:
    urutan = {link: i for i, link in enumerate(links)}
    hasil.sort(key=lambda x: urutan.get(x["Link"], 9999))

    nama_file_lengkap = f"{nama_file_input}.{format_output}"
    if format_output == "txt":
        simpan_txt(hasil, nama_file_lengkap)
    else:
        df = pd.DataFrame(hasil)
        df.to_excel(nama_file_lengkap, index=False)

    menit      = int(durasi // 60)
    detik      = int(durasi % 60)
    durasi_str = f"{menit}m {detik}s" if menit > 0 else f"{detik}s"
    path_lengkap = os.path.abspath(nama_file_lengkap)

    baris_bersih = [
        "  ✔  SELESAI!",
        "",
        f"  Berhasil    : {len(hasil)} data",
        f"  Dilewati    : {_skip_count} (no telepon)",
        f"  Durasi      : {durasi_str}",
        f"  Disimpan di : {nama_file_lengkap}",
        f"  Path        : {path_lengkap}",
    ]
    lebar = max(len(b) for b in baris_bersih) + 2

    def baris_box(teks_bersih, teks_warna):
        pad = lebar - len(teks_bersih)
        return f"{G}║{RESET}{teks_warna}{' ' * pad}{G}║{RESET}"

    garis_h = "═" * lebar
    print(f"\n{G}╔{garis_h}╗{RESET}")
    print(baris_box(baris_bersih[0], f"  {BOLD}{W}✔  SELESAI!{RESET}"))
    print(f"{G}║{' ' * lebar}║{RESET}")
    print(baris_box(baris_bersih[2], f"  {W}Berhasil    :{RESET} {BOLD}{G}{len(hasil)} data{RESET}"))
    print(baris_box(baris_bersih[3], f"  {W}Dilewati    :{RESET} {BOLD}{Y}{_skip_count} (no telepon){RESET}"))
    print(baris_box(baris_bersih[4], f"  {W}Durasi      :{RESET} {BOLD}{C}{durasi_str}{RESET}"))
    print(baris_box(baris_bersih[5], f"  {W}Disimpan di :{RESET} {Y}{nama_file_lengkap}{RESET}"))
    print(baris_box(baris_bersih[6], f"  {DIM}{path_lengkap}{RESET}"))
    print(f"{G}╚{garis_h}╝{RESET}\n")
else:
    print(f"\n{R}  ✘ Tidak ada data yang berhasil diekstrak.{RESET}\n")
