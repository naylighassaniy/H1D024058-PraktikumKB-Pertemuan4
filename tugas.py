"""
============================================================
  SISTEM PAKAR DIAGNOSA KERUSAKAN KOMPUTER / LAPTOP
  Mata Kuliah : Sistem Pakar
  Deskripsi   : Program mendiagnosa kerusakan komputer
                berdasarkan gejala yang dimasukkan pengguna
                menggunakan mesin inferensi berbasis Dictionary.
============================================================
"""

# ─────────────────────────────────────────────
# 1. KNOWLEDGE BASE — disimpan dalam Dictionary
# ─────────────────────────────────────────────
knowledge_base = {
    "RAM Rusak / Bermasalah": {
        "gejala": [
            "komputer sering restart sendiri",
            "layar biru (blue screen / bsod)",
            "komputer tidak mau booting",
            "bunyi beep berulang saat dinyalakan",
            "program sering crash atau not responding",
            "komputer sangat lambat saat multitasking",
        ],
        "solusi": (
            "1. Cabut RAM lalu bersihkan pin kuning dengan penghapus karet.\n"
            "2. Coba pasang RAM di slot yang berbeda.\n"
            "3. Jika ada 2 keping RAM, uji satu per satu untuk menemukan yang rusak.\n"
            "4. Jika masalah berlanjut, RAM perlu diganti dengan yang baru."
        ),
        "min_cocok": 2,
    },
    "Overheat (Panas Berlebihan pada Prosesor)": {
        "gejala": [
            "komputer sering restart sendiri",
            "komputer tiba-tiba mati sendiri",
            "kipas berputar sangat kencang dan berisik",
            "performa turun drastis setelah lama dipakai",
            "badan laptop atau casing cpu terasa sangat panas",
            "game atau aplikasi berat sering crash",
        ],
        "solusi": (
            "1. Bersihkan debu pada heatsink dan kipas prosesor.\n"
            "2. Ganti thermal paste prosesor (biasanya mengering setelah 3+ tahun).\n"
            "3. Pastikan ventilasi udara tidak tertutup.\n"
            "4. Gunakan cooling pad jika menggunakan laptop.\n"
            "5. Periksa apakah kipas masih berfungsi normal."
        ),
        "min_cocok": 2,
    },
    "Power Supply (PSU) Lemah / Rusak": {
        "gejala": [
            "komputer tidak mau menyala sama sekali",
            "komputer tiba-tiba mati sendiri",
            "bunyi beep berulang saat dinyalakan",
            "komputer sering restart sendiri",
            "komponen perangkat keras tidak terdeteksi",
            "tegangan listrik di rumah tidak stabil",
        ],
        "solusi": (
            "1. Periksa kabel power apakah terpasang dengan benar.\n"
            "2. Coba ganti kabel power dengan kabel lain yang berfungsi.\n"
            "3. Uji PSU menggunakan PSU tester atau multimeter.\n"
            "4. Ganti PSU dengan yang baru sesuai kebutuhan daya perangkat.\n"
            "5. Gunakan UPS atau stabilizer untuk melindungi dari lonjakan tegangan."
        ),
        "min_cocok": 2,
    },
    "VGA / Kartu Grafis Bermasalah": {
        "gejala": [
            "layar blank atau hitam saat komputer menyala",
            "ada artefak visual di layar seperti titik atau garis aneh",
            "game atau aplikasi berat sering crash",
            "resolusi layar tidak bisa diubah",
            "driver grafis sering error atau crash",
            "layar berkedip-kedip",
        ],
        "solusi": (
            "1. Cabut dan pasang kembali kartu VGA, pastikan terkunci di slot PCIe.\n"
            "2. Bersihkan pin emas VGA dengan penghapus karet.\n"
            "3. Update atau install ulang driver VGA dari situs resmi.\n"
            "4. Coba sambungkan ke monitor lain untuk memastikan masalah di VGA.\n"
            "5. Jika menggunakan VGA onboard, coba pasang VGA eksternal."
        ),
        "min_cocok": 2,
    },
    "Hardisk / SSD Corrupt atau Rusak": {
        "gejala": [
            "komputer sangat lambat saat proses booting",
            "file tidak bisa dibuka atau tiba-tiba hilang",
            "muncul pesan error terkait disk saat windows berjalan",
            "ada suara klik-klik aneh dari hardisk",
            "windows sering masuk mode startup repair otomatis",
            "instalasi program sering gagal di tengah jalan",
        ],
        "solusi": (
            "1. Jalankan CHKDSK: buka CMD sebagai admin, ketik 'chkdsk C: /f /r'.\n"
            "2. Segera backup seluruh data penting sebelum hardisk benar-benar mati.\n"
            "3. Gunakan CrystalDiskInfo untuk memeriksa kesehatan hardisk.\n"
            "4. Lakukan defragmentasi (khusus HDD, jangan SSD).\n"
            "5. Jika bad sector sudah parah, ganti hardisk atau SSD baru."
        ),
        "min_cocok": 2,
    },
    "Terinfeksi Virus / Malware": {
        "gejala": [
            "komputer sangat lambat tiba-tiba tanpa sebab jelas",
            "program sering crash atau not responding",
            "muncul iklan atau pop-up tiba-tiba di desktop",
            "file tidak bisa dibuka atau tiba-tiba hilang",
            "penggunaan cpu atau ram tinggi tanpa program berat berjalan",
            "homepage browser berubah sendiri",
        ],
        "solusi": (
            "1. Scan menggunakan antivirus terbaru (Windows Defender, Malwarebytes).\n"
            "2. Boot ke Safe Mode lalu lakukan scan ulang secara mendalam.\n"
            "3. Hapus program mencurigakan melalui Control Panel > Programs.\n"
            "4. Reset browser ke pengaturan default / awal.\n"
            "5. Jika infeksi parah, pertimbangkan install ulang Windows.\n"
            "6. Aktifkan Windows Firewall dan rutin update sistem operasi."
        ),
        "min_cocok": 2,
    },
    "Motherboard Bermasalah": {
        "gejala": [
            "komputer tidak mau menyala sama sekali",
            "bunyi beep berulang saat dinyalakan",
            "komponen perangkat keras tidak terdeteksi",
            "layar blank atau hitam saat komputer menyala",
            "komputer sering restart sendiri",
            "port usb atau port lain tidak berfungsi",
        ],
        "solusi": (
            "1. Lepas semua komponen kecuali RAM + prosesor, coba nyalakan.\n"
            "2. Lakukan clear CMOS: cabut baterai CMOS selama 10 menit, pasang kembali.\n"
            "3. Periksa kapasitor di motherboard, jika menggelembung/bocor harus diganti.\n"
            "4. Bawa ke teknisi untuk diagnosa dan pengujian lebih lanjut.\n"
            "5. Jika kerusakan tidak dapat diperbaiki, motherboard perlu diganti."
        ),
        "min_cocok": 2,
    },
}

# ─────────────────────────────────────────
# 2. MESIN INFERENSI
# ─────────────────────────────────────────
def inferensi(gejala_pengguna: list[str]) -> list[dict]:
    """
    Mencocokkan gejala pengguna dengan knowledge base.
    Mengembalikan daftar diagnosis yang terurut berdasarkan skor kecocokan.
    """
    hasil = []

    for nama_kerusakan, data in knowledge_base.items():
        gejala_kb   = data["gejala"]
        gejala_cocok = [g for g in gejala_kb if g in gejala_pengguna]
        jumlah_cocok = len(gejala_cocok)

        if jumlah_cocok >= data["min_cocok"]:
            skor = jumlah_cocok / len(gejala_kb)
            hasil.append({
                "nama"        : nama_kerusakan,
                "skor"        : skor,
                "cocok"       : gejala_cocok,
                "jumlah_cocok": jumlah_cocok,
                "total_gejala": len(gejala_kb),
                "solusi"      : data["solusi"],
            })

    # Urutkan dari skor tertinggi ke terendah
    hasil.sort(key=lambda x: x["skor"], reverse=True)
    return hasil

# ─────────────────────────────────────────
# 3. TAMPILAN / UI KONSOL
# ─────────────────────────────────────────
SEP_TEBAL = "=" * 62
SEP_TIPIS = "-" * 62

def cetak_judul():
    print(SEP_TEBAL)
    print("   SISTEM PAKAR DIAGNOSA KERUSAKAN KOMPUTER / LAPTOP")
    print("   Berbasis Python — Mesin Inferensi Dictionary")
    print(SEP_TEBAL)
    print()

def tampilkan_daftar_gejala():
    """Mengumpulkan semua gejala unik dari knowledge base dan menampilkannya."""
    semua_gejala = []
    for data in knowledge_base.values():
        for g in data["gejala"]:
            if g not in semua_gejala:
                semua_gejala.append(g)
    semua_gejala.sort()

    print("  DAFTAR GEJALA YANG TERSEDIA:")
    print(SEP_TIPIS)
    for i, gejala in enumerate(semua_gejala, start=1):
        print(f"  {i:>2}. {gejala}")
    print(SEP_TIPIS)
    return semua_gejala

def input_gejala(semua_gejala: list[str]) -> list[str]:
    """
    Meminta pengguna memilih nomor gejala.
    Mengembalikan list gejala yang dipilih.
    """
    print("\n  Masukkan nomor gejala yang dialami (pisahkan dengan koma).")
    print("  Contoh: 1,3,5")
    print()

    while True:
        pilihan_raw = input("  Gejala Anda: ").strip()
        if not pilihan_raw:
            print("  [!] Pilihan tidak boleh kosong. Coba lagi.\n")
            continue

        nomor_list = []
        valid = True
        for token in pilihan_raw.split(","):
            token = token.strip()
            if not token.isdigit():
                print(f"  [!] '{token}' bukan angka yang valid. Coba lagi.\n")
                valid = False
                break
            n = int(token)
            if n < 1 or n > len(semua_gejala):
                print(f"  [!] Nomor {n} di luar jangkauan (1-{len(semua_gejala)}). Coba lagi.\n")
                valid = False
                break
            nomor_list.append(n)

        if not valid:
            continue

        gejala_dipilih = [semua_gejala[n - 1] for n in nomor_list]
        return gejala_dipilih

def tampilkan_hasil(hasil: list[dict], gejala_pengguna: list[str]):
    """Menampilkan hasil diagnosa ke layar."""
    print()
    print(SEP_TEBAL)
    print("   HASIL DIAGNOSA")
    print(SEP_TEBAL)

    print(f"\n  Gejala yang Anda masukkan ({len(gejala_pengguna)} gejala):")
    for g in gejala_pengguna:
        print(f"    • {g}")
    print()

    if not hasil:
        print(SEP_TIPIS)
        print("  [?] TIDAK DITEMUKAN KECOCOKAN")
        print(SEP_TIPIS)
        print()
        print("  Gejala yang Anda masukkan tidak cocok dengan kerusakan")
        print("  yang ada dalam knowledge base sistem ini.")
        print()
        print("  Saran:")
        print("  • Coba pilih gejala yang berbeda atau lebih banyak.")
        print("  • Bawa perangkat ke teknisi komputer terpercaya.")
        print()
        return

    print(f"  Ditemukan {len(hasil)} kemungkinan kerusakan:\n")

    for i, r in enumerate(hasil, start=1):
        pct = r["skor"] * 100

        # Label tingkat kemungkinan
        if pct >= 60:
            level = "TINGGI"
        elif pct >= 35:
            level = "SEDANG"
        else:
            level = "RENDAH"

        print(f"  [{i}] {r['nama']}")
        print(f"      Kemungkinan : {level} ({pct:.0f}%)")
        print(f"      Gejala cocok: {r['jumlah_cocok']} dari {r['total_gejala']}")
        print(f"      Detail      : {', '.join(r['cocok'])}")
        print()
        print("      SOLUSI YANG DISARANKAN:")
        for baris in r["solusi"].split("\n"):
            print(f"        {baris}")
        print()
        if i < len(hasil):
            print(SEP_TIPIS)
            print()

    print(SEP_TEBAL)

# ─────────────────────────────────────────
# 4. PROGRAM UTAMA
# ─────────────────────────────────────────
def main():
    cetak_judul()

    while True:
        semua_gejala   = tampilkan_daftar_gejala()
        gejala_dipilih = input_gejala(semua_gejala)
        hasil_diagnosa = inferensi(gejala_dipilih)
        tampilkan_hasil(hasil_diagnosa, gejala_dipilih)

        print("\n  Apakah ingin melakukan diagnosa ulang? (y/n): ", end="")
        ulang = input().strip().lower()
        if ulang != "y":
            print()
            print("  Terima kasih telah menggunakan Sistem Pakar ini.")
            print(SEP_TEBAL)
            break
        print("\n" + SEP_TEBAL + "\n")

if __name__ == "__main__":
    main()