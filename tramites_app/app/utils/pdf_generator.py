from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import letter
from datetime import datetime
import os
import qrcode

# 🔹 genera un folio persistente (incremental en archivo)
def generar_folio():
    os.makedirs("data", exist_ok=True)
    ruta = "data/folio.txt"
    if not os.path.exists(ruta):
        with open(ruta, "w") as f:
            f.write("100000")
    with open(ruta, "r+") as f:
        num = int(f.read().strip())
        num += 1
        f.seek(0)
        f.write(str(num))
        f.truncate()
    return f"MX-{num}"

def generar_pdf(datos, tipo, archivo_base):

    # 📁 carpeta automática
    carpeta = "comprobantes"
    os.makedirs(carpeta, exist_ok=True)

    # 🧾 nombre archivo con fecha
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    archivo = os.path.join(carpeta, f"{archivo_base}_{timestamp}.pdf")

    doc = SimpleDocTemplate(archivo, pagesize=letter)
    styles = getSampleStyleSheet()
    contenido = []

    # ===== ENCABEZADO =====
    contenido.append(Paragraph("<b>SISTEMA INTEGRAL DE TRÁMITES</b>", styles["Title"]))
    contenido.append(Spacer(1, 5))
    contenido.append(Paragraph(f"<b>Comprobante de trámite: {tipo}</b>", styles["Heading2"]))
    contenido.append(Spacer(1, 10))

    # ===== FOLIO + FECHA =====
    folio = generar_folio()
    fecha = datetime.now().strftime("%d/%m/%Y %H:%M")

    contenido.append(Paragraph(f"<b>Folio:</b> {folio}", styles["Normal"]))
    contenido.append(Paragraph(f"<b>Fecha:</b> {fecha}", styles["Normal"]))
    contenido.append(Spacer(1, 10))

    # ===== TABLA DATOS =====
    contenido.append(Paragraph("<b>Datos del solicitante</b>", styles["Heading3"]))
    contenido.append(Spacer(1, 8))

    tabla_datos = []
    for k, v in datos.items():
        tabla_datos.append([str(k), str(v)])

    tabla = Table(tabla_datos, colWidths=[180, 300])
    tabla.setStyle(TableStyle([
        ("GRID", (0,0), (-1,-1), 1, colors.black),
        ("BACKGROUND", (0,0), (0,-1), colors.lightgrey),
        ("FONTNAME", (0,0), (-1,-1), "Helvetica"),
        ("FONTSIZE", (0,0), (-1,-1), 10),
    ]))
    contenido.append(tabla)
    contenido.append(Spacer(1, 15))

    # ===== QR =====
    qr_data = f"Folio:{folio} | Tipo:{tipo} | Fecha:{fecha}"
    qr_img_path = os.path.join("data", "qr_temp.png")
    img = qrcode.make(qr_data)
    img.save(qr_img_path)

    contenido.append(Paragraph("<b>Validación QR</b>", styles["Heading3"]))
    contenido.append(Spacer(1, 5))
    contenido.append(Image(qr_img_path, width=100, height=100))
    contenido.append(Spacer(1, 15))

    # ===== MENSAJE =====
    contenido.append(Paragraph(
        "Documento generado electrónicamente. Uso académico.",
        styles["Normal"]
    ))
    contenido.append(Spacer(1, 20))
    contenido.append(Paragraph(
        "_____________________________________<br/>Firma del solicitante",
        styles["Normal"]
    ))

    doc.build(contenido)

    # limpia qr temporal
    if os.path.exists(qr_img_path):
        os.remove(qr_img_path)

    return archivo  # 👈 útil para mostrar ruta en GUI