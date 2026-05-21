
import json

from model.student import Student
from model.modul import Modul
from model.belegung import Belegung


# Klasse zur Verwaltung und zum Laden von Daten aus einer JSON-Datei
class DatenManager:

    # Konstruktor der Klasse
    def __init__(self, dateipfad):

        # Speichert den Pfad zur JSON-Datei
        self.dateipfad = dateipfad

    # Lädt Daten aus der JSON-Datei
    def ladeDaten(self):

        # Öffnet die Datei im Lesemodus
        with open(self.dateipfad, "r") as datei:

            # Liest die JSON-Daten ein
            daten = json.load(datei)

        # Erstellt ein Student-Objekt mit den geladenen Daten
        student = Student(
            daten["name"],
            daten["ziel_notenschnitt"],
            daten["ziel_lernzeit_pro_woche"],
            daten["ziel_studiendauer"]
        )

        # Durchläuft alle Belegungen des Studenten
        for b in daten["belegungen"]:

            # Erstellt ein Modul-Objekt
            modul = Modul(
                b["modul"],
                b["credits"],
                b["pruefungstyp"]
            )

            # Erstellt eine Belegung mit Modul, Note und Lernzeit
            belegung = Belegung(
                modul,
                b["note"],
                b["lernzeit"]
            )

            # Fügt die Belegung dem Studenten hinzu
            student.addBelegung(belegung)

        # Gibt das vollständige Student-Objekt zurück
        return student