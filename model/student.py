# Klasse zur Verwaltung von Studentendaten
class Student:

    # Konstruktor der Klasse
    def __init__(
        self,
        name,
        ziel_notenschnitt,
        ziel_lernzeit_pro_woche,
        ziel_studiendauer
    ):

        # Speichert den Namen des Studenten
        self.name = name

        # Speichert den gewünschten Notenschnitt
        self.ziel_notenschnitt = ziel_notenschnitt

        # Speichert die gewünschte Lernzeit pro Woche
        self.ziel_lernzeit_pro_woche = ziel_lernzeit_pro_woche

        # Speichert die gewünschte Studiendauer
        self.ziel_studiendauer = ziel_studiendauer

        # Liste aller Modulbelegungen
        self.belegungen = []

    # Fügt eine neue Modulbelegung hinzu
    def addBelegung(self, belegung):

        # Fügt die Belegung zur Liste hinzu
        self.belegungen.append(belegung)

    # Berechnet den Durchschnitt aller Noten
    def getNotenschnitt(self):

        # Prüft, ob Belegungen vorhanden sind
        if len(self.belegungen) == 0:
            return 0

        # Variable zur Speicherung der Notensumme
        summe = 0

        # Durchläuft alle Belegungen
        for b in self.belegungen:

            # Addiert die Noten
            summe += b.note

        # Gibt den gerundeten Notendurchschnitt zurück
        return round(summe / len(self.belegungen), 2)

    # Berechnet alle erreichten Credits
    def getGesamtCredits(self):

        # Variable zur Speicherung der Credits
        credits = 0

        # Durchläuft alle Belegungen
        for b in self.belegungen:

            # Addiert die Credits der Module
            credits += b.modul.credits

        # Gibt die Gesamtanzahl der Credits zurück
        return credits