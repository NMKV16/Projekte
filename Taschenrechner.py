import tkinter as tk

# Hauptfenster erstellen
root = tk.Tk()
root.title("♡₊✩‧₊Taschenrechner₊✩‧₊♡")
root.configure( bg = "#cd8c95")


# Globale Variable für die Eingabe
eingabe = ""

# Anzeige-Label
anzeige = tk.Label(root, text="", anchor="e", bg="#f0f0f0", fg="black", font=("Arial", 24), height=2, width=14)
anzeige.grid(row=0, column=0, columnspan=4, padx=10, pady=10,)

# Funktion zum Button-Klick
def button_click(symbol):
    global eingabe
    eingabe += str(symbol)
    anzeige.config(text=eingabe)

# Funktion zur Berechnung
def berechne():
    global eingabe
    try:
        ergebnis = eval(eingabe)
        anzeige.config(text=str(ergebnis))
        eingabe = str(ergebnis)
    except:
        anzeige.config(text="Fehler")
        eingabe = ""

# Funktion zum Löschen
def löschen():
    global eingabe
    eingabe = ""
    anzeige.config(text="")



# Button-Layout
buttons = [
    ('1',1,0,), ('2',1,1), ('3',1,2), ('/',1,3),
    ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
    ('7',3,0), ('8',3,1), ('9',3,2), ('-',3,3),
    ('0',4,0), ('.',4,1), ('=',4,2), ('+',4,3),
    ('Löschen',5,0)
]

# Buttons erstellen
for (text, row, col) in buttons:
    if text == '=':
        tk.Button(root, text=text, width=5, height=2,bg='#ffb6c1',command=berechne).grid(row=row, column=col, padx=5, pady=5)
    elif text == 'Löschen':
        tk.Button(root, text=text, width=22, height=2,bg='#ffb6c1', command=löschen).grid(row=row, column=col, columnspan=4, padx=5, pady=5)
    else:
        tk.Button(root, text=text, width=5, height=2,bg='#ffb6c1', command=lambda t=text: button_click(t)).grid(row=row, column=col, padx=5, pady=5)

# Hauptloop starten
root.mainloop()

