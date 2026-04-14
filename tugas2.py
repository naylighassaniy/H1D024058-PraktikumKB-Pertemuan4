# SISTEM PAKAR DIAGNOSA KOMPUTER (INPUT NOMOR)

# Daftar semua gejala
daftar_gejala = [
    "komputer sering restart",
    "layar biru",
    "tidak tampil display",
    "komputer mati tiba-tiba",
    "tidak bisa menyala",
    "kipas tidak berputar",
    "komputer panas",
    "sering mati sendiri",
    "kipas berisik",
    "layar bergaris",
    "tidak ada tampilan",
    "warna aneh",
    "loading lama",
    "file sering hilang",
    "muncul bad sector"
]

# Knowledge Base
knowledge_base = {
    "RAM Rusak": {
        "gejala": [
            "komputer sering restart",
            "layar biru",
            "tidak tampil display"
        ],
        "solusi": "Coba bersihkan pin RAM dengan penghapus atau ganti RAM."
    },
    "Power Supply Lemah": {
        "gejala": [
            "komputer mati tiba-tiba",
            "tidak bisa menyala",
            "kipas tidak berputar"
        ],
        "solusi": "Periksa PSU, coba ganti dengan yang baru."
    },
    "Overheat Prosesor": {
        "gejala": [
            "komputer panas",
            "sering mati sendiri",
            "kipas berisik"
        ],
        "solusi": "Bersihkan kipas dan heatsink, tambahkan thermal paste."
    },
    "VGA Bermasalah": {
        "gejala": [
            "layar bergaris",
            "tidak ada tampilan",
            "warna aneh"
        ],
        "solusi": "Periksa VGA, bersihkan, atau ganti kartu grafis."
    },
    "Hardisk Corrupt": {
        "gejala": [
            "loading lama",
            "file sering hilang",
            "muncul bad sector"
        ],
        "solusi": "Scan dengan tools disk check atau ganti hardisk."
    }
}

# Fungsi diagnosa
def diagnosa(gejala_terpilih):
    hasil = {}

    for kerusakan, data in knowledge_base.items():
        cocok = 0
        for gejala in data["gejala"]:
            if gejala in gejala_terpilih:
                cocok += 1

        if cocok > 0:
            hasil[kerusakan] = cocok

    if not hasil:
        return None, None

    kerusakan_tertinggi = max(hasil, key=hasil.get)
    return kerusakan_tertinggi, knowledge_base[kerusakan_tertinggi]["solusi"]


def main():
    print("=== SISTEM PAKAR DIAGNOSA KOMPUTER ===\n")
    print("Pilih gejala yang dialami (pisahkan dengan koma)\n")

    # Tampilkan daftar gejala dengan nomor
    for i, gejala in enumerate(daftar_gejala, start=1):
        print(f"{i}. {gejala}")

    # Input user
    pilihan = input("\nMasukkan nomor gejala (contoh: 1,3,5): ")

    try:
        nomor = [int(x.strip()) for x in pilihan.split(",")]
        gejala_terpilih = [daftar_gejala[i-1] for i in nomor if 0 < i <= len(daftar_gejala)]
    except:
        print("Input tidak valid!")
        return

    # Diagnosa
    kerusakan, solusi = diagnosa(gejala_terpilih)

    print("\n=== HASIL DIAGNOSA ===")
    if kerusakan:
        print(f"Kerusakan terdeteksi: {kerusakan}")
        print(f"Solusi: {solusi}")
    else:
        print("Kerusakan tidak dapat didiagnosa.")
        print("Coba pilih gejala yang lebih sesuai.")


if __name__ == "__main__":
    main()