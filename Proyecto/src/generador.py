import secrets
from config import MINUSCULAS, MAYUSCULAS, NUMEROS, SIMBOLOS


def construir_pool(
    usar_mayus: bool,
    usar_minus: bool,
    usar_num: bool,
    usar_simb: bool,
) -> list[str]:
    pool: list[str] = []
    if usar_mayus:
        pool.extend(MAYUSCULAS)
    if usar_minus:
        pool.extend(MINUSCULAS)
    if usar_num:
        pool.extend(NUMEROS)
    if usar_simb:
        pool.extend(SIMBOLOS)
    return pool


def generar_contraseña(
    longitud: int,
    usar_mayus: bool,
    usar_minus: bool,
    usar_num: bool,
    usar_simb: bool,
) -> str:
    categorias_activas: list[tuple[str, ...]] = []
    if usar_mayus:
        categorias_activas.append(MAYUSCULAS)
    if usar_minus:
        categorias_activas.append(MINUSCULAS)
    if usar_num:
        categorias_activas.append(NUMEROS)
    if usar_simb:
        categorias_activas.append(SIMBOLOS)

    caracteres: list[str] = []

    # Garantiza al menos un carácter de cada categoría seleccionada
    for grupo in categorias_activas:
        caracteres.append(secrets.choice(grupo))

    pool_general = construir_pool(usar_mayus, usar_minus, usar_num, usar_simb)
    while len(caracteres) < longitud:
        caracteres.append(secrets.choice(pool_general))

    # Mezcla de forma segura para evitar posiciones predecibles
    for i in range(len(caracteres) - 1, 0, -1):
        j = secrets.randbelow(i + 1)
        caracteres[i], caracteres[j] = caracteres[j], caracteres[i]

    return "".join(caracteres)