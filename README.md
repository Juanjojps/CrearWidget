# Modern Toggle Widget

A sleek, animated toggle switch component for PySide6 applications.

## Features

- 🎨 Custom painted UI (no native OS look)
- ✨ Smooth animations
- 🔧 Easy to integrate (inherits from QCheckBox)

## Installation

```bash
pip install modern_toggle_juanjo
```

## Usage

```python
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout
from modern_toggle_widget import ModernToggle

app = QApplication([])
window = QWidget()
layout = QVBoxLayout(window)

toggle = ModernToggle()
toggle.stateChanged.connect(lambda s: print(f"State: {s}"))

layout.addWidget(toggle)
window.show()
app.exec()
```
