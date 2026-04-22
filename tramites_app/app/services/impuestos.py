from db.database import insertar_tramite

def generar(rfc, monto, tipo):

    # 🔹 Validaciones
    if not rfc.strip() or not monto.strip():
        return "Datos incompletos"

    if not monto.strip().isdigit():
        return "Monto inválido"

    try:
        monto_formato = f"${int(monto):,}"

        # 🔹 Línea de captura más realista
        linea_captura = f"{rfc.upper()}-{tipo[:3].upper()}-{int(monto):06d}-2026"

        datos = f"Tipo: {tipo} | Monto: {monto_formato} | Línea: {linea_captura}"

        insertar_tramite("Impuestos", rfc, datos)

        return f"Línea de captura generada:\n{linea_captura}"

    except Exception as e:
        return f"Error al generar línea de captura: {str(e)}"