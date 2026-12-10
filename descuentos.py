def calcular_descuento(precio, porcentaje):
    """Devuelve el precio final después de aplicar el descuento."""
    return precio - precio * porcentaje / 100


def validar_correo(correo):
    """Revisa si el correo tiene un formato básico válido."""
    return "@" in correo and "." in correo.split("@")[-1]


def dividir_cuenta(total, personas):
    """Divide el total de una cuenta entre varias personas."""
    return round(total / personas, 2)
