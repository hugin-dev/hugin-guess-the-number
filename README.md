# Adivina el Número

Un juego de lógica desarrollado en Python donde el usuario debe adivinar un número secreto generado aleatoriamente. Este proyecto pone en práctica conceptos fundamentales de programación como el manejo de ámbitos (scope), bucles anidados y control de flujo moderno.

## Características

- **Generación Aleatoria:** Cada partida utiliza un número único entre 1 y 100.
- **Niveles de Dificultad:**
  - **Fácil:** 10 intentos para adivinar.
  - **Difícil:** 5 intentos para adivinar.
- **Retroalimentación en Tiempo Real:** El programa indica si el número ingresado es muy alto o muy bajo.
- **Sistema de Rejugabilidad:** Opción de iniciar nuevas partidas sin necesidad de reiniciar el script.

## Conceptos Técnicos Implementados

- **Uso de Scope:** Diferenciación entre constantes globales para la configuración del juego y variables locales para el estado de la partida actual.
- **Match-Case:** Implementación de la sintaxis moderna de Python (3.10+) para una selección de dificultad más limpia y legible.
- **Manejo de Bucles:** Uso de `while` anidados para gestionar tanto los intentos por ronda como la persistencia de la aplicación.
- **Validación de Entradas:** Uso de `continue` para manejar selecciones de dificultad no válidas.

## Instalación y Ejecución

1. Asegúrate de tener instalado Python en tu sistema.
2. Clona este repositorio o descarga el archivo `main.py`.
3. Abre una terminal en la carpeta del proyecto.
4. Ejecuta el comando:
   ```bash
   python3 main.py