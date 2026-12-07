"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación (213022) - UNAD
Estudiante: Samuel David Cortes Monedero - Grupo 1124

Problema 1: Nivel de compromiso de sesiones de clientes en una plataforma digital.

Cada fila de la matriz tiene el formato:
    [ID del cliente, Duración de la sesión (segundos), Número de clics]

Reglas de clasificación:
    - "Alto":  duración > 180 segundos Y clics > 8
    - "Bajo":  duración < 60 segundos  O  clics < 3
    - "Medio": cualquier otro caso
"""

# ---------------------------------------------------------------
# Constantes (umbrales de la lógica de negocio)
# ---------------------------------------------------------------
DURACION_ALTA = 180   # segundos
CLICS_ALTOS = 8
DURACION_BAJA = 60    # segundos
CLICS_BAJOS = 3


# ---------------------------------------------------------------
# Módulo: función de clasificación
# ---------------------------------------------------------------
def clasificar_compromiso(duracion, clics):
    """Recibe la duración (segundos) y el número de clics de una sesión
    y devuelve "Alto", "Medio" o "Bajo"."""
    if duracion > DURACION_ALTA and clics > CLICS_ALTOS:
        return "Alto"
    elif duracion < DURACION_BAJA or clics < CLICS_BAJOS:
        return "Bajo"
    else:
        return "Medio"


# ---------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------
def main():
    # Matriz de datos iniciales: [ID del cliente, Duración (s), Clics]
    sesiones = [
        [101, 240, 12],
        [102, 45, 10],
        [103, 120, 5],
        [104, 300, 2],
        [105, 181, 9],
        [106, 180, 8],
        [107, 60, 3],
    ]

    print("=" * 40)
    print("  INFORME DE COMPROMISO POR SESIÓN")
    print("=" * 40)
    print(f"{'ID Cliente':<12}{'Compromiso':<12}")
    print("-" * 40)

    # Estructura repetitiva: se recorre cada fila de la matriz
    for fila in sesiones:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]

        clasificacion = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<12}{clasificacion:<12}")

    print("=" * 40)


if __name__ == "__main__":
    main()
