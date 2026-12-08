import tkinter as tk
from tkinter import messagebox
import csv
import os
# ----------- importieren der Bibliotheken
CSV_DATEI = os.path.join(                
    os.path.dirname(os.path.abspath(__file__)),         # Ordnerpfad wird zurückgegeben & Pfad wird  zumP absoluten pfad
    "bewerbungen.csv"
)

print("CSV-Pfad:", CSV_DATEI)
class BewerbungsApp:

    def __init__(self, window):

        self.window = window                                # Fenster wird erstellt

        self.window.title("Bewerbungsmanager")
        self.window.geometry("500x200")
        self.window.configure(bg="#2FEB00")

                                                            # Methoden werden erstellt
        self.firmenname = ""
        self.strasse = ""
        self.hausnr = ""
        self.plz = ""
        self.ort = ""
        self.email = ""
        self.telefon = ""
        self.anrufdatum = ""
        self.kontakt = ""
        self.bewerbungsdatum = ""
        self.notizen = ""

        # Erstes Fenster öffnen
        self.fenster_firmenname()
    def csv_speichern(self):  # speichern in CSV
        felder = [              # CSV Felder deklarieren
            "Firmenname",
            "Straße",
            "Hausnummer",
            "PLZ",
            "Ort",
            "E-Mail",
            "Telefon",
            "Anrufdatum",
            "Kontakt",
            "Bewebungsdatum"
            "Notizen"
        ]

        daten = [               # Felder Metoden zuweisen
            self.firmenname,
            self.strasse,
            self.hausnr,
            self.plz,
            self.ort,
            self.email,
            self.telefon,
            self.anrufdatum,
            self.kontakt,
            self.bewerbungsdatum,          
            self.notizen
        ]

        datei_leer = (
            not os.path.exists(CSV_DATEI)
            or os.path.getsize(CSV_DATEI) == 0
        )

        with open(                              #CSV Datei wird geöffnet
            CSV_DATEI,
            "a",
            newline="",
            encoding="utf-8-sig"
        ) as datei:
            writer = csv.writer(datei, delimiter=";")

            if datei_leer:
                writer.writerow(felder)

            writer.writerow(daten)

        print("Bewerbung gespeichert in:", CSV_DATEI)


    def fenster_leeren(self):
        for widget in self.window.winfo_children():
            widget.destroy()


    def fertig(self):   
        try:
            self.csv_speichern()

        except (OSError, csv.Error) as fehler:
            messagebox.showerror(
                "Speicherfehler",
                f"CSV konnte nicht gespeichert werden:\n{fehler}",
                parent=self.window
            )
            return

        messagebox.showinfo(
            "Bewerbungsmanager",
            f"Bewerbung erfolgreich gespeichert!\n\n{CSV_DATEI}",
            parent=self.window
        )

        self.window.destroy()
#------------- Firmenname----------
    
    def fenster_firmenname(self):

        label = tk.Label(
            self.window,
            text="Firmenname:"
        )
        label.pack(pady=10)

        self.entry_firma = tk.Entry(
            self.window,
            width=40
        )
        self.entry_firma.pack()

        button = tk.Button(
            self.window,
            text="Absenden",
            command=self.speichern_firmenname
        )
        button.pack(pady=10)


    def speichern_firmenname(self):
        self.firmenname = self.entry_firma.get()
        self.fenster_strasse()
    
#------------- Straße ---------------
    
    def fenster_strasse(self):
        self.fenster_leeren()
        label = tk.Label(
        self.window,
        text="Strasse:"
        )
        label.pack(pady=10)
        
        self.entry_strasse = tk.Entry(
            self.window,
            width=40
        )
        self.entry_strasse.pack()
        
        button = tk.Button(
            self.window,
            text="Absenden",
            command=self.speichern_strasse
        )
        button.pack(pady=10)
        

    def speichern_strasse(self):

        self.strasse = self.entry_strasse.get()
        self.fenster_hausnr()

    # Hausnummer

    def fenster_hausnr(self):

        self.fenster_leeren()

        label = tk.Label(
            self.window,
            text="Hausnummer:"
        )
        label.pack(pady=10)

        self.entry_hausnr = tk.Entry(
            self.window,
            width=40
        )
        self.entry_hausnr.pack()

        button = tk.Button(
            self.window,
            text="Absenden",
            command=self.speichern_hausnr
        )
        button.pack(pady=10)


    def speichern_hausnr(self):

        self.hausnr = self.entry_hausnr.get()
        self.fenster_plz()
        
#-------------- PLZ ----------------

    def fenster_plz(self):

        self.fenster_leeren()
        label = tk.Label(
            self.window,
            text="Postleitzahl:"
        )
        label.pack(pady=10)
        self.entry_plz = tk.Entry(
            self.window,
            width=40
        )
        self.entry_plz.pack()
        button = tk.Button(
            self.window,
            text="Absenden",
            command=self.speichern_plz
        )
        button.pack(pady=10)

    def speichern_plz(self):

        self.plz = self.entry_plz.get()
        self.fenster_ort()

#-------------- Ort ------------------
   
    def fenster_ort(self):

        self.fenster_leeren()

        label = tk.Label(
            self.window,
            text="Ort:"
        )
        label.pack(pady=10)
        self.entry_ort = tk.Entry(
            self.window,
            width=40
        )
        self.entry_ort.pack()
        button = tk.Button(
            self.window,
            text="Absenden",
            command=self.speichern_ort
        )
        button.pack(pady=10)


    def speichern_ort(self):

        self.ort = self.entry_ort.get()

        self.fenster_email()

#--------------------- E-Mail -------
   
    def fenster_email(self):

        self.fenster_leeren()

        label = tk.Label(
            self.window,
            text="E-Mail-Adresse:"
        )
        label.pack(pady=10)
        self.entry_email = tk.Entry(
            self.window,
            width=40
        )
        self.entry_email.pack()
        button = tk.Button(
            self.window,
            text="Absenden",
            command=self.speichern_email
        )
        button.pack(pady=10)


    def speichern_email(self):

        self.email = self.entry_email.get()
        self.fenster_telefon()
   
    # Telefon

    def fenster_telefon(self):

        self.fenster_leeren()

        label = tk.Label(
            self.window,
            text="Telefonnummer:"
        )
        label.pack(pady=10)
        self.entry_telefon = tk.Entry(
            self.window,
            width=40
        )
        self.entry_telefon.pack()
        button = tk.Button(
            self.window,
            text="Absenden",
            command=self.speichern_telefon
        )
        button.pack(pady=10)


    def speichern_telefon(self):

        self.telefon = self.entry_telefon.get()
        self.fenster_anrufdatum()

    # Bewerbungsdatum

    def fenster_anrufdatum(self):

        self.fenster_leeren()
        label = tk.Label(
            self.window,
            text="Anrufdatumdatum:"
        )
        label.pack(pady=10)
        self.entry_anrufdatum = tk.Entry(
            self.window,
            width=40
        )
        self.entry_anrufdatum.pack()

        button = tk.Button(
            self.window,
            text="Absenden",
            command=self.speichern_anrufdatum
        )
        button.pack(pady=10)


    def speichern_anrufdatum(self):

        self.anrufdatum = self.entry_anrufdatum.get()
        self.fenster_kontakt()

#------------------ Kontakt ----------
     
    def fenster_kontakt(self):

        self.fenster_leeren()
        label = tk.Label(
            self.window,
            text="Ansprechpartner / Kontakt:"
        )
        label.pack(pady=10)

        self.entry_kontakt = tk.Entry(
            self.window,
            width=40
        )
        self.entry_kontakt.pack()

        button = tk.Button(
            self.window,
            text="Absenden",
            command=self.speichern_kontakt
        )
        button.pack(pady=10)

    def speichern_kontakt(self):

        self.kontakt = self.entry_kontakt.get()
        self.fenster_bewerbungsdatum()

    def fenster_bewerbungsdatum(self):

        self.fenster_leeren()
        label = tk.Label(
            self.window,
            text="Bewerbungsdatum:"
        )
        label.pack(pady=10)
        self.entry_bewerbungsdatum = tk.Entry(
            self.window,
            width=40
        )
        self.entry_bewerbungsdatum.pack()
        button = tk.Button(
            self.window,
            text="Absenden",
            command=self.speichern_bewerbungsdatum
        )
        button.pack(pady=10)


    def speichern_bewerbungsdatum(self):

        self.bewerbungsdatum = self.entry_bewerbungsdatum.get()
        self.fenster_notizen()

#---------------Notizen-------------------
    
    def fenster_notizen(self):

        self.fenster_leeren()

        label = tk.Label(
            self.window,
            text="Notizen:"
        )
        label.pack(pady=10)
        self.entry_notizen = tk.Entry(
            self.window,
            width=40
        )
        self.entry_notizen.pack()
        button = tk.Button(
            self.window,
            text="Absenden",
            command=self.speichern_notizen
        )
        button.pack(pady=10)


    def speichern_notizen(self):
        self.notizen = self.entry_notizen.get(
            
             ).strip()
        self.fertig()
           
#----------- Fertig -------------


window = tk.Tk()
app = BewerbungsApp(window)

window.mainloop()
