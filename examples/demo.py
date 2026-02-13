import sys
import os

# Add the parent directory to path so we can import the package without installing it yet
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel
from modern_toggle_widget import ModernToggle

def main():
    app = QApplication(sys.argv)
    
    window = QWidget()
    window.setWindowTitle("Modern Toggle Demo")
    window.resize(300, 200)
    
    layout = QVBoxLayout(window)
    
    # Label
    label = QLabel("Toggle me!")
    layout.addWidget(label)
    
    # Toggle
    toggle = ModernToggle()
    layout.addWidget(toggle)
    
    # Status label
    status = QLabel("Status: Off")
    layout.addWidget(status)
    
    def on_toggled(state):
        status.setText(f"Status: {'On' if state else 'Off'}")
        
    toggle.stateChanged.connect(on_toggled)
    
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
