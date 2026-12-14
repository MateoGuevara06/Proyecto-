# El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas

**Proyecto:** Generador y Analizador de Contraseñas Seguras (CLI en Python)  
**Integrante:** Mateo Guevara  
**Fecha:** 13 de diciembre de 2026  

## Objetivo del sistema
Desarrollar una aplicación de consola modular en Python que permita generar contraseñas robustas y aleatorias mediante parámetros configurables, validar entradas y reglas de seguridad, evaluar la fortaleza de cada clave y presentar un resumen estadístico de la sesión, contribuyendo a mejores prácticas de seguridad digital frente a los riesgos del entorno tecnológico actual.

## Descripción de funcionalidades
- **Configuración y validación de parámetros:** Verifica que la longitud esté dentro del rango permitido (8 a 64 caracteres) y que se active al menos un conjunto de caracteres.
- **Generación criptográficamente segura:** Construye la contraseña combinando categorías activas mediante el módulo `secrets` y mezclando el resultado sin depender de patrones predecibles.
- **Evaluación de fortaleza:** Analiza longitud, variedad de tipos de caracteres (mayúsculas, minúsculas, números y símbolos) y asigna un puntaje (0 a 100) y nivel (*Básica*, *Media* o *Alta*).
- **Resumen estadístico en sesión:** Registra en memoria las contraseñas generadas y evaluadas durante la ejecución y calcula totales, promedio y distribución por nivel de fortaleza.
- **Control de versiones en GitHub:** Organiza el código fuente, los diagramas y la documentación en un repositorio estructurado.

## Estructura del repositorio
- `README.md`: Documentación general del proyecto.
- `documento_proyecto.md`: Informe técnico y reflexivo del Proyecto Integrador.
- `docs/diagramas/`: Diagramas de casos de uso, flujo y arquitectura.
- `src/`: Módulos en Python (`config.py`, `validador.py`, `generador.py`, `analizador.py`, `main.py`).