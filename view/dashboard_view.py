import tkinter as tk
from tkinter import ttk

import pandas as pd
import matplotlib.pyplot as plt

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


# Klasse zur Darstellung des Studien-Dashboards
class Dashboard:

    # Konstruktor der Klasse
    def __init__(self, controller):

        # Speichert den Controller und die Studentendaten
        self.controller = controller
        self.student = controller.student

        # Erstellt das Hauptfenster
        self.root = tk.Tk()

        # Einstellungen für das Fenster
        self.root.title("Studien Dashboard")
        self.root.geometry("1400x850")
        self.root.configure(bg="#f4f4f4")

        # Definiert Farben für das Dashboard
        self.BG_COLOR = "#f4f4f4"
        self.CARD_COLOR = "white"
        self.TITLE_COLOR = "#1e3a8a"

        # Erstellt die Benutzeroberfläche
        self.createUI()

        # Startet die GUI
        self.root.mainloop()

    # =================================================
    # UI
    # =================================================

    # Erstellt die Hauptstruktur der Benutzeroberfläche
    def createUI(self):

        # Erstellt den Header-Bereich
        header = tk.Frame(self.root, bg=self.BG_COLOR)
        header.pack(fill="x", padx=20, pady=10)

        # Erstellt die Überschrift
        title = tk.Label(
            header,
            text="Studien-Dashboard",
            font=("Arial", 30, "bold"),
            bg=self.BG_COLOR,
            fg=self.TITLE_COLOR
        )

        title.pack(side="left", expand=True)

        # Erstellt eine Trennlinie
        line = tk.Frame(self.root, bg="black", height=2)
        line.pack(fill="x", padx=20)

        # Hauptbereich für Inhalte
        content = tk.Frame(self.root, bg=self.BG_COLOR)
        content.pack(fill="both", expand=True, padx=20, pady=20)

        # Linker Bereich
        left_frame = tk.Frame(content, bg=self.BG_COLOR)
        left_frame.pack(side="left", fill="both", expand=True)

        # Rechter Bereich
        right_frame = tk.Frame(content, bg=self.BG_COLOR)
        right_frame.pack(side="right", fill="both", expand=True)

        # Erstellt die einzelnen Dashboard-Karten
        self.createStudyCard(left_frame)
        self.createGradeCard(left_frame)
        self.createProgressCard(right_frame)

    # =================================================
    # Lernzeit
    # =================================================

    # Erstellt die Lernzeit-Karte
    def createStudyCard(self, parent):

        # Erstellt die Karte
        card = tk.Frame(parent, bg=self.CARD_COLOR)
        card.pack(fill="both", expand=True, pady=10)

        # Titel der Karte
        title = tk.Label(
            card,
            text="Lernzeit",
            font=("Arial", 22, "bold"),
            bg=self.CARD_COLOR,
            fg=self.TITLE_COLOR
        )

        title.pack(anchor="w", padx=20, pady=10)

        # Berechnet die gesamte Lernzeit
        lernzeit = self.controller.statistikService.berechneLernzeit(
            self.student
        )

        # Zeigt die Lernzeit an
        label = tk.Label(
            card,
            text=f"Lernzeit: {lernzeit}h",
            font=("Arial", 16),
            bg=self.CARD_COLOR
        )

        label.pack(anchor="w", padx=20)

        # Erstellt eine Fortschrittsanzeige
        progress = ttk.Progressbar(
            card,
            orient="horizontal",
            length=400,
            mode="determinate"
        )

        # Berechnet den Fortschritt der Lernzeit
        progress["value"] = (
            lernzeit /
            self.student.ziel_lernzeit_pro_woche
        ) * 100

        progress.pack(padx=20, pady=20)

        # Listen für Module und Lernzeiten
        module = []
        lernzeiten = []

        # Fügt Daten der Belegungen hinzu
        for b in self.student.belegungen:

            module.append(b.modul.name)
            lernzeiten.append(b.lernzeit)

        # Erstellt ein DataFrame für das Diagramm
        df = pd.DataFrame({
            "Modul": module,
            "Lernzeit": lernzeiten
        })

        # Erstellt das Balkendiagramm
        fig, ax = plt.subplots(figsize=(5, 3))

        ax.bar(df["Modul"], df["Lernzeit"])

        ax.set_title("Lernzeit pro Modul")

        # Fügt das Diagramm in die GUI ein
        canvas = FigureCanvasTkAgg(fig, master=card)

        canvas.draw()

        canvas.get_tk_widget().pack(pady=10)

    # =================================================
    # Noten
    # =================================================

    # Erstellt die Notenübersicht
    def createGradeCard(self, parent):

        # Erstellt die Karte
        card = tk.Frame(parent, bg=self.CARD_COLOR)
        card.pack(fill="both", expand=True, pady=10)

        # Titel der Karte
        title = tk.Label(
            card,
            text="Notenübersicht",
            font=("Arial", 22, "bold"),
            bg=self.CARD_COLOR,
            fg=self.TITLE_COLOR
        )

        title.pack(anchor="w", padx=20, pady=10)

        # Berechnet den Notenschnitt
        note = self.controller.statistikService.berechneNotenschnitt(
            self.student
        )

        # Zeigt den Notenschnitt an
        label = tk.Label(
            card,
            text=f"Notenschnitt: {note}",
            font=("Arial", 16),
            bg=self.CARD_COLOR
        )

        label.pack(anchor="w", padx=20)

        # Liste für Noten
        noten = []

        # Fügt alle Noten hinzu
        for b in self.student.belegungen:

            noten.append(b.note)

        # Erstellt ein DataFrame für das Diagramm
        df = pd.DataFrame({
            "Modul": range(1, len(noten)+1),
            "Note": noten
        })

        # Erstellt das Liniendiagramm
        fig, ax = plt.subplots(figsize=(5, 3))

        ax.plot(
            df["Modul"],
            df["Note"],
            marker="o"
        )

        # Dreht die Notenskala um
        ax.invert_yaxis()

        ax.set_title("Notenverlauf")

        # Fügt das Diagramm in die GUI ein
        canvas = FigureCanvasTkAgg(fig, master=card)

        canvas.draw()

        canvas.get_tk_widget().pack(pady=10)

    # =================================================
    # Fortschritt
    # =================================================

    # Erstellt die Fortschritts-Karte
    def createProgressCard(self, parent):

        # Erstellt die Karte
        card = tk.Frame(parent, bg=self.CARD_COLOR)
        card.pack(fill="both", expand=True, pady=10)

        # Titel der Karte
        title = tk.Label(
            card,
            text="Studienfortschritt",
            font=("Arial", 24, "bold"),
            bg=self.CARD_COLOR,
            fg=self.TITLE_COLOR
        )

        title.pack(anchor="w", padx=20, pady=20)

        # Berechnet die erreichten Credits
        credits = self.controller.statistikService.berechneCredits(
            self.student
        )

        # Zeigt die Credits an
        label = tk.Label(
            card,
            text=f"ECTS: {credits} / 180",
            font=("Arial", 18),
            bg=self.CARD_COLOR
        )

        label.pack(anchor="w", padx=20)

        # Erstellt eine Fortschrittsanzeige
        progress = ttk.Progressbar(
            card,
            orient="horizontal",
            length=500,
            mode="determinate"
        )

        # Berechnet den Fortschritt der Credits
        progress["value"] = (credits / 180) * 100

        progress.pack(padx=20, pady=20)

        # Erstellt ein Kreisdiagramm
        fig, ax = plt.subplots(figsize=(4, 4))

        ax.pie(
            [credits, 180 - credits],
            labels=["Erreicht", "Offen"],
            autopct="%1.1f%%"
        )

        ax.set_title("ECTS Fortschritt")

        # Fügt das Diagramm in die GUI ein
        canvas = FigureCanvasTkAgg(fig, master=card)

        canvas.draw()

        canvas.get_tk_widget().pack(pady=20)