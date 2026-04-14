import tkinter as tk
from tkinter import messagebox

# Knowledge Base
knowledge_base = {
    "RAM Rusak": {
        "gejala": [
            "komputer sering restart",
            "layar biru",
            "tidak tampil display"
        ],
        "solusi": "Coba bersihkan pin RAM atau ganti RAM."
    },
    "Power Supply Lemah": {
        "gejala": [
            "komputer mati tiba-tiba",
            "tidak bisa menyala",
            "kipas tidak berputar"
        ],
        "solusi": "Periksa atau ganti Power Supply."
    },
    "Overheat Prosesor": {
        "gejala": [
            "komputer panas",
            "sering mati sendiri",
            "kipas berisik"
        ],
        "solusi": "Bersihkan kipas dan tambahkan thermal paste."
    },
    "VGA Bermasalah": {
        "gejala": [
            "layar bergaris",
            "tidak ada tampilan",
            "warna aneh"
        ],
        "solusi": "Periksa atau ganti VGA."
    },
    "Hardisk Corrupt": {
        "gejala": [
            "loading lama",
            "file sering hilang",
            "muncul bad sector"
        ],
        "solusi": "Scan disk atau ganti hardisk."
    }
}

# Daftar gejala unik
daftar_gejala = sorted(set(g for data in knowledge_base.values() for g in data["gejala"]))

# Fungsi diagnosa
def diagnosa():
    gejala_terpilih = [gejala for gejala, var in vars_gejala.items() if var.get() == 1]

    hasil = {}
    for kerusakan, data in knowledge_base.items():
        cocok = sum(1 for g in data["gejala"] if g in gejala_terpilih)
        if cocok > 0:
            hasil[kerusakan] = cocok

    if not hasil:
        messagebox.showinfo("Hasil", "Kerusakan tidak dapat didiagnosa.")
        return

    kerusakan_tertinggi = max(hasil, key=hasil.get)
    solusi = knowledge_base[kerusakan_tertinggi]["solusi"]

    messagebox.showinfo("Hasil Diagnosa",
                        f"Kerusakan: {kerusakan_tertinggi}\nSolusi: {solusi}")

# GUI
root = tk.Tk()
root.title("Sistem Pakar Diagnosa Komputer")

tk.Label(root, text="Pilih Gejala:", font=("Arial", 12, "bold")).pack()

vars_gejala = {}
for gejala in daftar_gejala:
    var = tk.IntVar()
    chk = tk.Checkbutton(root, text=gejala, variable=var)
    chk.pack(anchor="w")
    vars_gejala[gejala] = var

tk.Button(root, text="Diagnosa", command=diagnosa, bg="green", fg="white").pack(pady=10)

root.mainloop()