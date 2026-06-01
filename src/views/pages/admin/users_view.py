from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout)

from utils.builders import *

class Users(QWidget):
    def __init__(self):
        super().__init__()
        
        self.initialize_ui()

    def initialize_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(150, 10, 150, 15)
        # main_layout.setSpacing(20)
        # main_layout.addStretch()
        
        logo = create_image(350, 130, "resource/logo.png")
        
        main_layout.addWidget(logo)
        
        panels_layout = QHBoxLayout()
        
        panels_layout.addWidget(create_label("Usuarios", "title-label"))

        main_layout.addLayout(panels_layout)

        main_layout.addStretch()

        self.setLayout(main_layout)
        