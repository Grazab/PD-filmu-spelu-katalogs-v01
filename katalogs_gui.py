# Filmu un spēļu katalogs v0.1 (B variants - Tkinter)
import tkinter as tk
from tkinter import font
import customtkinter as ctk

katalogs = [
    {"nosaukums": "Interstellar", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 9, "statuss": "Pabeigts"},
    {"nosaukums": "The Witcher 3", "tips": "Spēle", "zanrs": "RPG", "vertejums": 10, "statuss": "Pabeigts"},
    {"nosaukums": "Dune: Part Two", "tips": "Filma", "zanrs": "Sci-Fi", "vertejums": 0, "statuss": "Plānots"},
    {"nosaukums": "Minecraft", "tips": "Spēle", "zanrs": "Sandbox", "vertejums": 8, "statuss": "Pabeigts"},
    {"nosaukums": "The Hunger games", "tips": "Filma", "zanrs": "Sci-fi", "vertejums": 10, "statuss": "Pabeigts"}
]

BG_COLOR =  "#2d5986"     
SURFACE_COLOR = "#313244"  
TEXT_COLOR = "#f2f2f2"    
ACCENT_COLOR = "#89b4fa" 





def atjaunot_sarakstu():
    saraksta_logs.configure(state="normal")
    saraksta_logs.delete("1.0", "end")
    for ieraksts in katalogs:
        teksts = f"{ieraksts['nosaukums']} ({ieraksts['tips']}) - {ieraksts['vertejums']}/10"
        saraksta_logs.insert(tk.END, teksts)

def pievienot_ierakstu():
    n = ievade_nosaukums.get()
    if not n:  # Neļauj pievienot ierakstu bez nosaukuma
        return
    
    t = tips_var.get()
    z = ievade_zanrs.get()
    v = int(ievade_vertejums.get())
    s = ievade_statuss.get()

    try:
        v = int(ievade_vertejums.get())
        # Ierobežo vērtējumu no 0 līdz 10
        v = max(0, min(10, v))
    except ValueError:
        v = 0
    katalogs.append({
        "nosaukums": n,
        "tips": t,
        "zanrs": z,
        "vertejums": v,
        "statuss": s
    })

    ievade_nosaukums.delete(0, tk.END)
    tips_var.set("Filma")
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    ievade_statuss.delete(0, tk.END)
    atjaunot_sarakstu()

logs = ctk.CTk()
logs.title("Filmu un spēļu katalogs v0.1")
logs.geometry("450x500")
logs.configure(bg=BG_COLOR)

ctk.CTkLabel(logs, text="Mans katalogs", font=("Segoe UI", 18, "bold")).pack(pady=10)

saraksta_logs = ctk.CTkTextbox(logs, width=390, height=160, corner_radius=15)
saraksta_logs.pack(pady=5)


tk.Label(logs, text="Nosaukums:").pack()
ievade_nosaukums = tk.Entry(logs)
ievade_nosaukums.pack()

tk.Label(logs, text="Tips (Filma/Spēle):").pack()
tips_var = tk.StringVar(value="Filma")   # Noklusējuma vērtība
izvelne = tk.OptionMenu(logs, tips_var, "Filma", "Spēle") # Izveido izvēles menu, kurā var izvēlēties no vērtīobām "Filma" vai "Spēle"
izvelne.pack()

tk.Label(logs, text="Žanrs:").pack()
ievade_zanrs = tk.Entry(logs)
ievade_zanrs.pack()

tk.Label(logs, text="Vērtējums (0-10):").pack()
ievade_vertejums = tk.Entry(logs)
ievade_vertejums.pack()

tk.Label(logs, text="Statuss (Pabeigts/Plānots):").pack()
ievade_statuss = tk.Entry(logs)
ievade_statuss.pack()

tk.Button(logs, text="Pievienot", command=pievienot_ierakstu).pack(pady=10)

atjaunot_sarakstu()
logs.mainloop()