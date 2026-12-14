from config import MAYUSCULAS, MINUSCULAS, NUMEROS, SIMBOLOS


def evaluar_fortaleza(clave: str) -> dict:
    tiene_mayus = any(ch in MAYUSCULAS for ch in clave)
    tiene_minus = any(ch in MINUSCULAS for ch in clave)
    tiene_num = any(ch in NUMEROS for ch in clave)
    tiene_simb = any(ch in SIMBOLOS for ch in clave)

    puntaje = 0
    if len(clave) >= 8:
        puntaje += 25
    if len(clave) >= 12:
        puntaje += 25
    if len(clave) >= 16:
        puntaje += 15

    variedad = int(tiene_mayus) + int(tiene_minus) + int(tiene_num) + int(tiene_simb)
    puntaje += variedad * 8
    if puntaje > 100:
        puntaje = 100

    if puntaje >= 80:
        nivel = "Alta"
    elif puntaje >= 50:
        nivel = "Media"
    else:
        nivel = "Básica"

    return {
        "longitud": len(clave),
        "puntaje": puntaje,
        "nivel": nivel,
        "variedad_tipos": variedad,
    }