from utils.validators import validar_curp
from db.database import insertar_tramite

def generar(nombre, curp, tipo):

    if not validar_curp(curp):
        return "CURP inválida"

    try:
        datos = f"{curp} - {tipo}"

        insertar_tramite("Pasaporte", nombre, datos)

        return f"Pasaporte {tipo} generado para {nombre}"

    except Exception as e:
        return f"Error al generar pasaporte: {str(e)}"