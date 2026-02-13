from PySide6.QtWidgets import QApplication
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from micomponente import MiComponente  # IMPORTANTE

app = QApplication([])

loader = QUiLoader()
loader.registerCustomWidget(MiComponente)  # REGISTRO IMPORTANTE

file = QFile("formulario.ui")
file.open(QFile.ReadOnly)
window = loader.load(file)
file.close()

window.show()
app.exec()