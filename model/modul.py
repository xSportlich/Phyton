# Klasse zur Speicherung von Modulinformationen
class Modul:

    # Konstruktor der Klasse
    def __init__(self, name, credits, pruefungstyp):

        # Speichert den Namen des Moduls
        self.name = name

        # Speichert die Anzahl der Credits des Moduls
        self.credits = credits

        # Speichert den Prüfungstyp des Moduls
        self.pruefungstyp = pruefungstyp