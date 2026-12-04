"""validacines reutilizables"""

def validar_codigo(codigo):
    """Valida que el código del estudiante sea un número de 5 dígitos"""
    if not isinstance(codigo, str):
        raise ValueError("El código debe ser una cadena de texto")
    if len(codigo) != 5 or not codigo.isdigit():
        raise ValueError("El código debe ser un número de 5 dígitos")
    return codigo.strip().upper()

def validar_nombre(nombre):
    """Valida que el nombre del estudiante no esté vacío y tenga al menos 3 caracteres"""
    if not isinstance(nombre, str):
        raise ValueError("El nombre debe ser una cadena de texto")
    if len(nombre.strip()) < 3:
        raise ValueError("El nombre debe tener al menos 3 caracteres")
    return nombre.strip().title()

def validar_nota(nota):
    """Valida que la nota del estudiante esté entre 0 y 20"""
    if not isinstance(nota, (int, float)):
        raise ValueError("La nota debe ser un número")
    if nota < 0 or nota > 20:
        raise ValueError("La nota debe estar entre 0 y 20")
    return float(nota)