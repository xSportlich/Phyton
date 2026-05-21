# Klasse zur Speicherung einer Modulbelegung
class Belegung:

    # Konstruktor der Klasse
    def __init__(self, modul, note, lernzeit):

        # Speichert das zugehörige Modul
        self.modul = modul

        # Speichert die Note des Moduls
        self.note = note

        # Speichert die Lernzeit für das Modul
        self.lernzeit = lernzeit