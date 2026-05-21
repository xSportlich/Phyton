# Service-Klasse für statistische Berechnungen
class StatistikService:

    # Berechnet den Notenschnitt des Studenten
    def berechneNotenschnitt(self, student):

        # Gibt den berechneten Notenschnitt zurück
        return student.getNotenschnitt()

    # Berechnet die gesamten ECTS-Credits
    def berechneCredits(self, student):

        # Gibt die Gesamtanzahl der Credits zurück
        return student.getGesamtCredits()

    # Berechnet die gesamte Lernzeit
    def berechneLernzeit(self, student):

        # Variable zur Speicherung der gesamten Lernzeit
        gesamt = 0

        # Durchläuft alle Belegungen des Studenten
        for b in student.belegungen:

            # Addiert die Lernzeit jeder Belegung
            gesamt += b.lernzeit

        # Gibt die gesamte Lernzeit zurück
        return gesamt