import sys
from PyQt6.QtWidgets import QApplication
from PyQt6.QtGui import QIcon
from controllers.app_controller import AppController
from utils.resources import load_stylesheet, resource_path

def main():
    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon(str(resource_path("logo.ico"))))
    try:
        app.setStyleSheet(load_stylesheet("light.qss"))
    except Exception as e:
        print(f"Error inesperado al cargar estilos: {e}")
        return

    controller = AppController()
    controller.show_login()

    sys.exit(app.exec())

if __name__ == "__main__":
    main()
