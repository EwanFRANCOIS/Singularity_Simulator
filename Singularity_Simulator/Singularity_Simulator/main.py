import tkinter as tk # Bibli pour faire la fenêtre
from ctypes import windll # Pour enlever le blur du text

def bouger(event):
    print("--- KEY PRESSED ---")

def log(event):
    print(event)

# Configuration de l'écran
ecran = tk.Tk() # On init la variable ecran et on indique qu'on lance un window
ecran.title("Simulateur de Singularité")
ecran.geometry('1780x900')
ecran.resizable(False, False)

#canvas = tk.Canvas(ecran, width = 1780, height = 900, bg = 'black')
#canvas.create_rectangle((100, 100), (200, 200), fill = 'grey')
#canvas.pack(expand = True)

btn = tk.Button(ecran, text = 'Save')
btn.bind('<Return>', bouger)
btn.bind('<Return>', log, add = '+')

btn.focus()
btn.pack(expand = True)

try:
    windll.shcore.SetProcessDpiAwareness(1) # Fonction qui enlève le blur du text
finally:
    ecran.mainloop() # Affiche l'écran continuellement