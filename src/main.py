import sys
from PyQt6.QtWidgets import QApplication, QWidget

class Ventana(QWidget):
    def __init__(self):
        super().__init__()
        self.inicializarUI()
    
    def inicializarUI(self):
        self.setGeometry(100, 100, 400, 300)
        self.setWindowTitle("Quetzal Sport Gym")
        self.show()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = Ventana()
    sys.exit(app.exec()) # Liberar recursos al cerrar aplicacion
    