from analizador import evaluar_fortaleza
from generador import generar_contraseña
from validador import validar_longitud, validar_seleccion_caracteres


def mostrar_menu() -> None:
    print("\n=== GENERADOR Y ANALIZADOR DE CONTRASEÑAS SEGURAS ===")
    print("1. Generar y evaluar nueva contraseña")
    print("2. Ver resumen de sesión (estadísticas y niveles)")
    print("3. Salir")


def leer_entero(mensaje: str) -> int:
    while True:
        entrada = input(mensaje).strip()
        if entrada.isdigit():
            return int(entrada)
        print("Entrada inválida. Ingresa un número entero.")


def leer_opcion_sn(mensaje: str) -> bool:
    while True:
        resp = input(f"{mensaje} (s/n): ").strip().lower()
        if resp in ("s", "si", "sí"):
            return True
        if resp in ("n", "no"):
            return False
        print("Responde con 's' o 'n'.")


def main() -> None:
    historial_sesion: list[dict] = []

    while True:
        mostrar_menu()
        opcion = input("Elige una opción (1-3): ").strip()

        if opcion == "1":
            longitud = leer_entero("Longitud deseada (8 a 64): ")
            ok_lon, msg_lon = validar_longitud(longitud)
            if not ok_lon:
                print(f"Error: {msg_lon}")
                continue

            usar_mayus = leer_opcion_sn("¿Incluir mayúsculas?")
            usar_minus = leer_opcion_sn("¿Incluir minúsculas?")
            usar_num = leer_opcion_sn("¿Incluir números?")
            usar_simb = leer_opcion_sn("¿Incluir símbolos?")

            ok_sel, msg_sel = validar_seleccion_caracteres(
                usar_mayus, usar_minus, usar_num, usar_simb
            )
            if not ok_sel:
                print(f"Error: {msg_sel}")
                continue

            clave = generar_contraseña(
                longitud, usar_mayus, usar_minus, usar_num, usar_simb
            )
            analisis = evaluar_fortaleza(clave)

            registro = {
                "longitud": analisis["longitud"],
                "puntaje": analisis["puntaje"],
                "nivel": analisis["nivel"],
                "variedad_tipos": analisis["variedad_tipos"],
            }
            historial_sesion.append(registro)

            print("\n--- RESULTADO ---")
            print(f"Contraseña generada: {clave}")
            print(f"Nivel de fortaleza : {analisis['nivel']} ({analisis['puntaje']}/100)")
            print(f"Tipos de caracteres: {analisis['variedad_tipos']}/4")

        elif opcion == "2":
            if not historial_sesion:
                print("Aún no se han generado contraseñas en esta sesión.")
            else:
                total = len(historial_sesion)
                suma_puntajes = 0
                altas = 0
                medias = 0
                basicas = 0

                for item in historial_sesion:
                    suma_puntajes += item["puntaje"]
                    if item["nivel"] == "Alta":
                        altas += 1
                    elif item["nivel"] == "Media":
                        medias += 1
                    else:
                        basicas += 1

                promedio = suma_puntajes / total
                print("\n--- RESUMEN DE SESIÓN ---")
                print(f"Total de claves evaluadas: {total}")
                print(f"Puntaje promedio         : {promedio:.2f}/100")
                print(f"Fortaleza Alta / Media / Básica: {altas} / {medias} / {basicas}")

        elif opcion == "3":
            print("Cerrando el programa. ¡Cuida tu seguridad digital!")
            break

        else:
            print("Opción no válida. Selecciona 1, 2 o 3.")


if __name__ == "__main__":
    main()