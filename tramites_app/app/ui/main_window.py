from PyQt5.QtWidgets import *
from PyQt5.QtCore import QDate
from services import pasaporte, visa, ine, impuestos
from utils.pdf_generator import generar_pdf

class MainWindow(QTabWidget):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sistema Integral de Trámites")
        self.resize(700, 500)

        self.tab_pasaporte()
        self.tab_visa()
        self.tab_ine()
        self.tab_impuestos()

    # ================= PASAPORTE =================
    def tab_pasaporte(self):
        tab = QWidget()
        layout = QFormLayout()

        self.p_nombre = QLineEdit()
        self.p_curp = QLineEdit()
        self.p_fecha = QDateEdit()
        self.p_fecha.setCalendarPopup(True)

        self.p_estado = QComboBox()
        self.p_estado.addItems(["CDMX","Jalisco","Nuevo León","Puebla"])

        self.p_tipo = QComboBox()
        self.p_tipo.addItems(["Ordinario","Urgente"])

        resultado = QLabel()

        def enviar():
            try:
                if not self.p_nombre.text() or not self.p_curp.text():
                    QMessageBox.warning(self, "Error", "Completa todos los campos")
                    return

                datos = {
                    "Nombre": self.p_nombre.text(),
                    "CURP": self.p_curp.text(),
                    "Fecha de nacimiento": self.p_fecha.date().toString("dd/MM/yyyy"),
                    "Estado": self.p_estado.currentText(),
                    "Tipo": self.p_tipo.currentText()
                }

                res = pasaporte.generar(datos["Nombre"], datos["CURP"], datos["Tipo"])
                resultado.setText(res)

                generar_pdf(datos, "PASAPORTE", "./pasaporte.pdf")

                QMessageBox.information(self, "Éxito", "PDF generado correctamente")

            except Exception as e:
                QMessageBox.critical(self, "Error", str(e))

        btn = QPushButton("Generar trámite")
        btn.clicked.connect(enviar)

        layout.addRow("Nombre:", self.p_nombre)
        layout.addRow("CURP:", self.p_curp)
        layout.addRow("Fecha nacimiento:", self.p_fecha)
        layout.addRow("Estado:", self.p_estado)
        layout.addRow("Tipo:", self.p_tipo)
        layout.addRow(btn)
        layout.addRow("Resultado:", resultado)

        tab.setLayout(layout)
        self.addTab(tab, "Pasaporte")

    # ================= VISA =================
    def tab_visa(self):
        tab = QWidget()
        layout = QFormLayout()

        self.v_nombre = QLineEdit()
        self.v_pais = QLineEdit()
        self.v_motivo = QComboBox()
        self.v_motivo.addItems(["Turismo","Trabajo","Estudio"])
        self.v_ingresos = QLineEdit()

        resultado = QLabel()

        def enviar():
            try:
                if not self.v_nombre.text() or not self.v_pais.text():
                    QMessageBox.warning(self, "Error", "Completa todos los campos")
                    return

                datos = {
                    "Nombre": self.v_nombre.text(),
                    "País destino": self.v_pais.text(),
                    "Motivo": self.v_motivo.currentText(),
                    "Ingresos mensuales": self.v_ingresos.text()
                }

                res = visa.generar(
                    datos["Nombre"],
                    datos["País destino"],
                    datos["Motivo"],
                    datos["Ingresos mensuales"]
                )

                resultado.setText(res)

                generar_pdf(datos, "VISA", "./visa.pdf")

                QMessageBox.information(self, "Éxito", "PDF generado correctamente")

            except Exception as e:
                QMessageBox.critical(self, "Error", str(e))

        btn = QPushButton("Generar visa")
        btn.clicked.connect(enviar)

        layout.addRow("Nombre:", self.v_nombre)
        layout.addRow("País destino:", self.v_pais)
        layout.addRow("Motivo:", self.v_motivo)
        layout.addRow("Ingresos mensuales:", self.v_ingresos)
        layout.addRow(btn)
        layout.addRow("Resultado:", resultado)

        tab.setLayout(layout)
        self.addTab(tab, "Visa")

    # ================= INE =================
    def tab_ine(self):
        tab = QWidget()
        layout = QFormLayout()

        self.i_nombre = QLineEdit()
        self.i_curp = QLineEdit()
        self.i_tipo = QComboBox()
        self.i_tipo.addItems(["Primera vez","Renovación","Extravío","Corrección de datos"])

        resultado = QLabel()

        def enviar():
            try:
                if not self.i_nombre.text() or not self.i_curp.text():
                    QMessageBox.warning(self, "Error", "Completa todos los campos")
                    return

                datos = {
                    "Nombre": self.i_nombre.text(),
                    "CURP": self.i_curp.text(),
                    "Tipo trámite": self.i_tipo.currentText()
                }

                res = ine.generar(datos["Nombre"], datos["CURP"], datos["Tipo trámite"])
                resultado.setText(res)

                generar_pdf(datos, "INE", "./ine.pdf")

                QMessageBox.information(self, "Éxito", "PDF generado correctamente")

            except Exception as e:
                QMessageBox.critical(self, "Error", str(e))

        btn = QPushButton("Procesar INE")
        btn.clicked.connect(enviar)

        layout.addRow("Nombre:", self.i_nombre)
        layout.addRow("CURP:", self.i_curp)
        layout.addRow("Tipo trámite:", self.i_tipo)
        layout.addRow(btn)
        layout.addRow("Resultado:", resultado)

        tab.setLayout(layout)
        self.addTab(tab, "INE")

    # ================= IMPUESTOS =================
    def tab_impuestos(self):
        tab = QWidget()
        layout = QFormLayout()

        self.rfc = QLineEdit()
        self.monto = QLineEdit()
        self.tipo = QComboBox()
        self.tipo.addItems(["Tenencia","Predial","Nómina"])

        resultado = QLabel()

        def enviar():
            try:
                if not self.rfc.text() or not self.monto.text():
                    QMessageBox.warning(self, "Error", "Completa todos los campos")
                    return

                datos = {
                    "RFC": self.rfc.text(),
                    "Monto": self.monto.text(),
                    "Tipo impuesto": self.tipo.currentText()
                }

                res = impuestos.generar(datos["RFC"], datos["Monto"], datos["Tipo impuesto"])
                resultado.setText(res)

                generar_pdf(datos, "IMPUESTOS", "./impuestos.pdf")

                QMessageBox.information(self, "Éxito", "PDF generado correctamente")

            except Exception as e:
                QMessageBox.critical(self, "Error", str(e))

        btn = QPushButton("Generar línea de captura")
        btn.clicked.connect(enviar)

        layout.addRow("RFC:", self.rfc)
        layout.addRow("Monto:", self.monto)
        layout.addRow("Tipo impuesto:", self.tipo)
        layout.addRow(btn)
        layout.addRow("Resultado:", resultado)

        tab.setLayout(layout)
        self.addTab(tab, "Impuestos")