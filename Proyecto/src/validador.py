from config import MAX_LONGITUD, MIN_LONGITUD


def validar_longitud(longitud: int) -> tuple[bool, str]:
    if not (MIN_LONGITUD <= longitud <= MAX_LONGITUD):
        return False, f"La longitud debe estar entre {MIN_LONGITUD} y {MAX_LONGITUD} caracteres."
    return True, "Longitud válida."


def validar_seleccion_caracteres(
    usar_mayus: bool,
    usar_minus: bool,
    usar_num: bool,
    usar_simb: bool,
) -> tuple[bool, str]:
    total_activos = int(usar_mayus) + int(usar_minus) + int(usar_num) + int(usar_simb)
    if total_activos == 0:
        return False, "Debes activar al menos un tipo de carácter."
    return True, "Selección de caracteres válida."