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
BORDER_COLOR = "#b5b5b5"





def atjaunot_sarakstu():
    # 1. Izdzēšam visas vecās rindiņas (logrīkus) no rāmja
    for widget in saraksta_logs.winfo_children():
        widget.destroy()

    # 2. Izveidojam jaunu klikšķināmu rindiņu katram ierakstam
    for ieraksts in katalogs:
        teksts = f"--{ieraksts['nosaukums']} ({ieraksts['tips']} ({ieraksts['zanrs']})) - {ieraksts['vertejums']}/10 [{ieraksts['statuss']}]"
        
        rinda = ctk.CTkButton(
            saraksta_logs,
            text=teksts,
            anchor="w",
            fg_color=SURFACE_COLOR,
            hover_color="#45475a",
            text_color="#cdd6f4",
            height=30,
            corner_radius=8,
            command=lambda item=ieraksts: izvelets_ieraksts(item)
        )
        rinda.pack(fill="x", pady=3)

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
        "statuss": s,
        "piezimes": ""
    })

    ievade_nosaukums.delete(0, tk.END)
    tips_var.set("Filma")
    ievade_zanrs.delete(0, tk.END)
    ievade_vertejums.delete(0, tk.END)
    ievade_statuss.set("Pabeigts")
    atjaunot_sarakstu()


def izvelets_ieraksts(ieraksts):
# 1. Izveidojam uznirstošo logu
    domu_logs = ctk.CTkToplevel(logs)
    domu_logs.title(f"Secinājumi: {ieraksts['nosaukums']}")
    domu_logs.geometry("420x500")
    domu_logs.configure(fg_color=BG_COLOR)
    
    # Liekam logam atvērties virs galvenā loga un bloķējam galveno logu, kamēr šis vaļā
    domu_logs.transient(logs)
    domu_logs.grab_set()

    # Virsraksts ar filmas/spēles nosaukumu
    ctk.CTkLabel(
        domu_logs,
        text=f"{ieraksts['nosaukums']} ({ieraksts['vertejums']}/10)",
        font=("Segoe UI", 16, "bold"),
        text_color=TEXT_COLOR
    ).pack(pady=(15, 5))

    ctk.CTkLabel(
        domu_logs,
        text="Tavas domas un secinājumi:",
        text_color=TEXT_COLOR
    ).pack(pady=(0, 5))

    # 2. Teksta lauks, kurā var rakstīt un lasīt secinājumus
    domu_lauks = ctk.CTkTextbox(
        domu_logs,
        width=380,
        height=240,
        corner_radius=12,
        border_width=2,
        border_color=BORDER_COLOR,
        text_color=TEXT_COLOR,
        fg_color=SURFACE_COLOR
    )
    domu_lauks.pack(pady=5, padx=20)

    # 3. Ielādējam iepriekš saglabātās domas (ja tādas jau ir)
    ieprieksejas_domas = ieraksts.get("piezimes", "")
    domu_lauks.insert("1.0", ieprieksejas_domas)
    def saglabat_domas():
        # "end-1c" paņem visu tekstu bez liekās tukšās rindas beigās
        ieraksts["piezimes"] = domu_lauks.get("1.0", "end-1c")
        atjaunot_sarakstu()  # Atjaunojam sarakstu (piem., lai parādītu ikonu, ka ir piezīmes)
        domu_logs.destroy()

        # Saglabāšanas poga
    ctk.CTkButton(
        domu_logs,
        text="Saglabāt secinājumus",
        command=saglabat_domas,
        corner_radius=12,
        fg_color="#89b4fa",
        hover_color="#74c7ec",
        text_color="#11111b"
    ).pack(side="bottom", pady=15)

logs = ctk.CTk()
logs.title("Filmu un spēļu katalogs v0.1")
logs.geometry("500x800")
logs.configure(fg_color=BG_COLOR)

mans_fonts = ctk.CTkFont(family="JetBrains Mono", size=13, weight="bold")
virsraksta_fonts = ctk.CTkFont(family="JetBrains Mono", size=18, weight="bold")

ctk.CTkLabel(logs, text="Mans katalogs", text_color=TEXT_COLOR, font=(virsraksta_fonts)).pack(pady=10)

saraksta_logs = ctk.CTkScrollableFrame(logs, width=390, height=200, corner_radius=15, border_width=2, border_color=BORDER_COLOR)
saraksta_logs.pack(pady=5)


ctk.CTkLabel(logs, text="Nosaukums:", text_color=TEXT_COLOR, font=(mans_fonts)).pack()
ievade_nosaukums = ctk.CTkEntry(logs,corner_radius=5)
ievade_nosaukums.pack()

ctk.CTkLabel(logs, text="Tips (Filma/Spēle):", font=(mans_fonts), text_color=TEXT_COLOR).pack()
tips_var = ctk.CTkComboBox(
    logs,
    values=["Filma", "Spēle"],     # Iepriekš sagatavotās izvēles
    width=150,
    corner_radius=12,
    border_width=2,                # Apmales biezums
    border_color=BORDER_COLOR,        # Apmales krāsa
    fg_color="#313244",            # Iekšējais fons
    button_color=BORDER_COLOR,        # Bultiņas pogas krāsa labajā pusē
    button_hover_color="#74c7ec",  # Bultiņas krāsa, uzbraucot ar peli
    text_color="#cdd6f4",          # Teksta krāsa
    dropdown_fg_color="#313244",   # Izkrītošā saraksta fona krāsa
    dropdown_text_color="#cdd6f4", # Izkrītošā saraksta teksta krāsa
    state="readonly"               # Neļauj ierakstīt muļķības — var tikai izvēlēties!
)
tips_var.set("Filma")           # Sākuma vērtība, kas rādās uzreiz
tips_var.pack(pady=(0, 5))

ctk.CTkLabel(logs, text="Žanrs:", font=(mans_fonts), text_color=TEXT_COLOR).pack()
ievade_zanrs = ctk.CTkEntry(logs,corner_radius=5)
ievade_zanrs.pack()

ctk.CTkLabel(logs, text="Vērtējums (0-10):", text_color=TEXT_COLOR, font=(mans_fonts)).pack()
ievade_vertejums = ctk.CTkEntry(logs,corner_radius=5)
ievade_vertejums.pack()

ctk.CTkLabel(logs, text="Statuss (Pabeigts/Plānots):", text_color=TEXT_COLOR, font=(mans_fonts)).pack()
ievade_statuss = ctk.CTkComboBox(
    logs,
    values=["Pabeigts", "Plānots"], # Iepriekš sagatavotās izvēles
    width=150,
    corner_radius=12,
    border_width=2,                # Apmales biezums
    border_color=BORDER_COLOR,        # Apmales krāsa
    fg_color="#313244",            # Iekšējais fons
    button_color=BORDER_COLOR,        # Bultiņas pogas krāsa labajā pusē
    button_hover_color="#74c7ec",  # Bultiņas krāsa, uzbraucot ar peli
    text_color="#cdd6f4",          # Teksta krāsa
    dropdown_fg_color="#313244",   # Izkrītošā saraksta fona krāsa
    dropdown_text_color="#cdd6f4", # Izkrītošā saraksta teksta krāsa
    state="readonly"               # Neļauj ierakstīt muļķības — var tikai izvēlēties!
)
ievade_statuss.set("Pabeigts")  # Sākuma vērtība, kas rādās uzreiz
ievade_statuss.pack(pady=(0, 5))

ctk.CTkButton(logs, text="Pievienot", command=pievienot_ierakstu, fg_color=SURFACE_COLOR, text_color=TEXT_COLOR, border_color=BORDER_COLOR, border_width=2).pack(pady=10,padx=10)

atjaunot_sarakstu()
logs.mainloop()