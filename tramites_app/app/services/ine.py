from db.database import insertar_tramite

def generar(nombre, pais, motivo, ingresos):

    if not nombre.strip() or not pais.strip():
        return "Datos incompletos"

    # 🔹 Validación extra (nivel pro)
    if not ingresos.strip().isdigit():
        return "Ingresos inválidos"

    try:
        ingresos_formato = f"${int(ingresos):,}"

        datos = f"{pais} | {motivo} | Ingresos: {ingresos_formato}"

        insertar_tramite("Visa", nombre, datos)

        return f"Visa ({motivo}) para {pais} generada para {nombre}"

    except Exception as e:
        return f"Error al generar la visa: {str(e)}"