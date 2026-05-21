from service.statistik_service import StatistikService
from data.daten_manager import DatenManager

# Controller-Klasse zur Verwaltung des Dashboards
class DashboardController:
     # Konstruktor der Klasse
    def __init__(self):

        # Erstellt den Statistik-Service für Berechnungen
        self.statistikService = StatistikService()

         # Erstellt den Datenmanager und verbindet ihn mit der Datei student.json
        self.datenManager = DatenManager(
            "student.json"
        )

         # Lädt die Studentendaten aus der JSON-Datei
        self.student = self.datenManager.ladeDaten()