import tkinter as tk
from tkinter import ttk, messagebox
import math

# =========================
# MAIN WINDOW
# =========================
root = tk.Tk()
root.title("Engineering Calculation Tool")
root.geometry("600x600")
root.configure(bg="white")

# ICON
root.iconbitmap(r"C:\Users\danua\OneDrive\Pictures\05. LOGO\abb.ico")

# =========================
# STYLE (WHITE CLEAN)
# =========================
style = ttk.Style()
style.theme_use("clam")

style.configure("TNotebook", background="white", borderwidth=0)
style.configure("TNotebook.Tab", background="white", foreground="black")
style.map("TNotebook.Tab",
          background=[("selected", "white")],
          foreground=[("selected", "black")])
style.configure("TFrame", background="white")

# =========================
# HEADER (NO RED LINE)
# =========================
header = tk.Frame(root, bg="white", height=70)
header.pack(fill="x")

title = tk.Label(header, text="⚡ Engineering Calculation Tool",
                 font=("Segoe UI", 16, "bold"),
                 bg="white", fg="black")
title.pack(pady=(12, 0))

subtitle = tk.Label(header, text="ELDS Engineering Indonesia",
                    font=("Segoe UI", 10),
                    bg="white", fg="gray")
subtitle.pack(pady=(0, 10))

# =========================
# NOTEBOOK
# =========================
notebook = ttk.Notebook(root)
notebook.pack(expand=True, fill="both", padx=15, pady=15)

# =========================
# CARD FUNCTION
# =========================
def create_card(parent, title_text, formula_text):
    frame = tk.Frame(parent, bg="white")
    frame.pack(fill="both", expand=True, padx=10, pady=10)

    tk.Label(frame, text=title_text,
             font=("Segoe UI", 13, "bold"),
             bg="white", fg="black").pack(pady=5)

    tk.Label(frame, text=formula_text,
             font=("Segoe UI", 10),
             bg="white", fg="#e60000").pack(pady=5)

    return frame

# =========================
# INPUT ROW
# =========================
def create_row(parent, text):
    row = tk.Frame(parent, bg="white")
    row.pack(pady=6)

    tk.Label(row, text=text, width=22, anchor="w",
             bg="white", fg="black").pack(side="left")

    entry = tk.Entry(row, width=22, bd=1, relief="solid")
    entry.pack(side="left", ipady=3)

    return entry

# =========================
# TAB 1 - OHM LAW
# =========================
tab1 = tk.Frame(notebook, bg="white")
notebook.add(tab1, text="Ohm Law")

frame1 = create_card(tab1, "Ohm's Law", "V = I × R")

entry_V = create_row(frame1, "Voltage (V)")
entry_I = create_row(frame1, "Current (A)")
entry_R = create_row(frame1, "Resistance (Ω)")

label_result_ohm = tk.Label(frame1, text="", bg="white", fg="#e60000")
label_result_ohm.pack(pady=10)

def calculate_ohm():
    try:
        V = entry_V.get().strip()
        I = entry_I.get().strip()
        R = entry_R.get().strip()

        filled = sum([V != "", I != "", R != ""])

        if filled != 2:
            messagebox.showinfo("Info", "Isi hanya 2 nilai saja")
            return

        if V == "":
            result = float(I) * float(R)
            label_result_ohm.config(text=f"Voltage = {result:.2f} V")

        elif I == "":
            result = float(V) / float(R)
            label_result_ohm.config(text=f"Current = {result:.2f} A")

        elif R == "":
            result = float(V) / float(I)
            label_result_ohm.config(text=f"Resistance = {result:.2f} Ω")

    except:
        messagebox.showerror("Error", "Input harus angka")

tk.Button(frame1, text="Calculate", command=calculate_ohm,
          bg="#e60000", fg="white", width=15).pack(pady=10)

# =========================
# TAB 2 - 1 PHASE
# =========================
tab2 = tk.Frame(notebook, bg="white")
notebook.add(tab2, text="1 Phase")

frame2 = create_card(tab2, "1 Phase Power", "P = V × I × cosφ")

entry_V1 = create_row(frame2, "Voltage (V)")
entry_I1 = create_row(frame2, "Current (A)")
entry_pf1 = create_row(frame2, "Power Factor (cosφ)")

label_result_1ph = tk.Label(frame2, text="", bg="white", fg="#e60000")
label_result_1ph.pack(pady=10)

def calculate_1ph():
    try:
        V = float(entry_V1.get())
        I = float(entry_I1.get())
        pf = float(entry_pf1.get())

        P = V * I * pf
        label_result_1ph.config(text=f"Power = {P:.2f} W")

    except:
        messagebox.showerror("Error", "Input harus angka")

tk.Button(frame2, text="Calculate", command=calculate_1ph,
          bg="#e60000", fg="white", width=15).pack(pady=10)

# =========================
# TAB 3 - 3 PHASE
# =========================
tab3 = tk.Frame(notebook, bg="white")
notebook.add(tab3, text="3 Phase")

frame3 = create_card(tab3, "3 Phase Power", "P = √3 × V × I × cosφ")

entry_V3 = create_row(frame3, "Voltage (V)")
entry_I3 = create_row(frame3, "Current (A)")
entry_pf3 = create_row(frame3, "Power Factor (cosφ)")

label_result_3ph = tk.Label(frame3, text="", bg="white", fg="#e60000")
label_result_3ph.pack(pady=10)

def calculate_3ph():
    try:
        V = float(entry_V3.get())
        I = float(entry_I3.get())
        pf = float(entry_pf3.get())

        P = math.sqrt(3) * V * I * pf
        label_result_3ph.config(text=f"Power = {P:.2f} W")

    except:
        messagebox.showerror("Error", "Input harus angka")

tk.Button(frame3, text="Calculate", command=calculate_3ph,
          bg="#e60000", fg="white", width=15).pack(pady=10)

# =========================
# TAB 4 - POWER FACTOR
# =========================
tab4 = tk.Frame(notebook, bg="white")
notebook.add(tab4, text="Power Factor")

frame4 = create_card(tab4, "Power Factor", "PF = P / S")

entry_P = create_row(frame4, "Active Power (W)")
entry_S = create_row(frame4, "Apparent Power (VA)")

label_result_pf = tk.Label(frame4, text="", bg="white", fg="#e60000")
label_result_pf.pack(pady=10)

def calculate_pf():
    try:
        P = float(entry_P.get())
        S = float(entry_S.get())

        pf = P / S
        label_result_pf.config(text=f"Power Factor = {pf:.2f}")

    except:
        messagebox.showerror("Error", "Input harus angka")

tk.Button(frame4, text="Calculate", command=calculate_pf,
          bg="#e60000", fg="white", width=15).pack(pady=10)

# =========================
root.mainloop()