import tkinter as tk
from tkinter import messagebox
import threading
import pyautogui
import time
import keyboard

# Estado e configuração
clicking = False
delay = 0.5
quantidade = 10
modo_infinito = False

def iniciar_click():
    global clicking, delay, quantidade, modo_infinito

    try:
        delay = float(entry_delay.get())
    except ValueError:
        messagebox.showerror("Erro", "Delay inválido.")
        return

    qtd = entry_quantidade.get().strip().lower()
    if qtd == "inf":
        modo_infinito = True
    else:
        try:
            quantidade = int(qtd)
            modo_infinito = False
        except ValueError:
            messagebox.showerror("Erro", "Quantidade inválida.")
            return

    if not clicking:
        threading.Thread(target=autoclick, daemon=True).start()

def autoclick():
    global clicking
    clicking = True
    count = 0
    while clicking and (modo_infinito or count < quantidade):
        if keyboard.is_pressed("alt gr"):
            break
        pyautogui.click()
        count += 1
        time.sleep(delay)
    clicking = False

# Interface
root = tk.Tk()
root.title("AutoClicker")
root.geometry("300x200")
root.resizable(False, False)
root.configure(bg="#1e1e1e")

tk.Label(root, text="Delay entre clicks (s):", bg="#1e1e1e", fg="#ffffff").pack(pady=5)
entry_delay = tk.Entry(root)
entry_delay.insert(0, "0.5")
entry_delay.pack()

tk.Label(root, text="Quantidade de clicks ('inf' = infinito):").pack(pady=5)
entry_quantidade = tk.Entry(root)
entry_quantidade.insert(0, "10")
entry_quantidade.pack()

btn_start = tk.Button(root, text="▶ Iniciar", command=iniciar_click, bg="#4CAF50", fg="white")
btn_start.pack(pady=15)

tk.Label(root, text="Pressione 'AltGr' para pausar.").pack()

# Atualização para parar ao apertar AltGr
def checar_tecla():
    global clicking
    if keyboard.is_pressed("alt gr"):
        clicking = False
    root.after(100, checar_tecla)

checar_tecla()

root.mainloop()
