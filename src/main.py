import sys
from PyQt6.QtWidgets import QApplication
from controllers.app_controller import AppController
from pathlib import Path

def main():
    app = QApplication(sys.argv)
    try:
        STYLE_PATH = Path(__file__).resolve().parent / "views" / "styles" / "light.qss"
        with open(STYLE_PATH, "r") as file:
            app.setStyleSheet(file.read())
    except FileNotFoundError:
        print("Advertencia: No se encontró el archivo de estilos QSS. Usando diseño nativo.")
    except Exception as e:
        print(f"Error inesperado al cargar estilos: {e}")
    
    controller = AppController()
    controller.show_login()

    sys.exit(app.exec())

if __name__ == "__main__":
    main()