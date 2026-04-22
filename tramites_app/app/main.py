from PyQt5.QtWidgets import QApplication
from ui.main_window import MainWindow
from db.database import crear_tablas
import os


# ✅ Primero crear la app
app = QApplication([])

# ✅ Luego aplicar estilos
if os.path.exists("styles.qss"):
    with open("styles.qss", "r") as f:
        app.setStyleSheet(f.read())

# ✅ Base de datos
crear_tablas()

# ✅ Ventana
ventana = MainWindow()
ventana.show()

# ✅ Ejecutar app
app.exec_()