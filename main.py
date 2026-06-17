import tkinter as tk
from tkinter import ttk
from fuzzy_logic import hitung_fuzzy


# =========================
# DUMMY LOGIKA (GANTI NANTI)
# =========================
def hitung_risiko():

    umur = float(entry_umur.get())
    bmi = float(entry_bmi.get())
    gula = float(entry_gula.get())
    aktivitas = float(entry_aktivitas.get())

    kategori, z, teks = hitung_fuzzy(
        umur,
        bmi,
        gula,
        aktivitas
    )

    hasil_label.config(text=kategori)

    nilai_label.config(text=z)

    interpretasi.config(
        text=teks
    )

def reset():
    entry_umur.delete(0, tk.END)
    entry_bmi.delete(0, tk.END)
    entry_gula.delete(0, tk.END)
    entry_aktivitas.delete(0, tk.END)

    hasil_label.config(text="-")
    nilai_label.config(text="-")
    interpretasi.config(text="")


# =========================
# WINDOW
# =========================

root = tk.Tk()
root.title("Sistem Risiko Diabetes - Fuzzy Sugeno")
root.geometry("900x650")
root.configure(bg="white")


# TITLE
judul = tk.Label(
    root,
    text="SISTEM PENENTUAN RISIKO DIABETES",
    font=("Arial", 20, "bold"),
    bg="white"
)

judul.pack(pady=(20, 5))

sub = tk.Label(
    root,
    text="Metode Fuzzy Sugeno",
    font=("Arial", 11),
    bg="white"
)

sub.pack()


# MAIN FRAME
main = tk.Frame(root, bg="white")
main.pack(pady=20)


# INPUT
left = tk.LabelFrame(
    main,
    text="INPUT DATA",
    padx=20,
    pady=20
)

left.grid(row=0, column=0, padx=15)


def buat_input(text, row):

    tk.Label(
        left,
        text=text,
        font=("Arial", 11)
    ).grid(
        row=row,
        column=0,
        sticky="w",
        pady=12
    )

    e = ttk.Entry(left, width=18)

    e.grid(
        row=row,
        column=1,
        padx=20
    )

    return e


entry_umur = buat_input("Umur (tahun)", 0)
entry_bmi = buat_input("BMI (kg/m²)", 1)
entry_gula = buat_input("Gula Darah (mg/dL)", 2)
entry_aktivitas = buat_input("Aktivitas (jam/minggu)", 3)


btn_frame = tk.Frame(left)

btn_frame.grid(
    row=5,
    columnspan=2,
    pady=20
)

tk.Button(
    btn_frame,
    text="Hitung",
    bg="#2D6CDF",
    fg="white",
    width=12,
    command=hitung_risiko
).pack(
    side="left",
    padx=10
)

tk.Button(
    btn_frame,
    text="Reset",
    width=12,
    command=reset
).pack(
    side="left"
)


# HASIL
right = tk.LabelFrame(
    main,
    text="HASIL",
    padx=20,
    pady=20
)

right.grid(
    row=0,
    column=1
)

tk.Label(
    right,
    text="Tingkat Risiko",
    font=("Arial", 11)
).pack()

hasil_label = tk.Label(
    right,
    text="-",
    fg="orange",
    font=("Arial", 30, "bold")
)

hasil_label.pack(pady=15)

tk.Label(
    right,
    text="Nilai Akhir (z)"
).pack()

nilai_label = tk.Label(
    right,
    text="-",
    font=("Arial", 18)
)

nilai_label.pack()

tk.Label(
    right,
    text="Interpretasi",
    font=("Arial", 11, "bold")
).pack(pady=15)

interpretasi = tk.Label(
    right,
    text="",
    wraplength=250,
    justify="left"
)

interpretasi.pack()


# FOOTER
footer = tk.Label(
    root,
    text="Kelompok 6",
    bg="white"
)

footer.pack(
    side="bottom",
    pady=20
)

root.mainloop()