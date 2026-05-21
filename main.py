# Importiert den DashboardController
from controller.dashboard_controller import DashboardController

# Importiert die Dashboard-Oberfläche
from view.dashboard_view import Dashboard


# Erstellt eine Instanz des Controllers
controller = DashboardController()

# Erstellt das Dashboard und übergibt den Controller
dashboard = Dashboard(controller)