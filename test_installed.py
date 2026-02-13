from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel
from modern_toggle_widget import ModernToggle  # Import using the directory name
import sys

def main():
    app = QApplication(sys.argv)
    window = QWidget()
    window.setWindowTitle("Prueba del Paquete Instalado")
    window.resize(300, 200)
    
    layout = QVBoxLayout(window)
    layout.addWidget(QLabel("Si ves esto, estás usando la librería instalada:"))
    
    toggle = ModernToggle()
    layout.addWidget(toggle)
    
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
