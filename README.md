# Fase 5 – Evaluación Final POA (Problema 1)

**Curso:** Fundamentos de Programación (213022) – UNAD
**Estudiante:** Samuel David Cortes Monedero
**Grupo:** 1124
**Programa:** Ingeniería de Sistemas

## Descripción
Programa en Python que evalúa el **nivel de compromiso** de sesiones de clientes en una plataforma digital.
Cada sesión se guarda en una matriz con el formato `[ID del cliente, Duración (segundos), Número de clics]`.

### Reglas de clasificación
| Clasificación | Condición |
|---|---|
| Alto | Duración > 180 s **y** clics > 8 |
| Bajo | Duración < 60 s **o** clics < 3 |
| Medio | Cualquier otro caso |

## Estructura del programa
- `clasificar_compromiso(duracion, clics)`: función que devuelve "Alto", "Medio" o "Bajo".
- `main()`: define la matriz (7 sesiones), recorre cada fila con un ciclo `for` y muestra el informe con el ID del cliente y su clasificación.

## Ejecución
```
python compromiso_sesiones.py
```

## Salida esperada
```
ID Cliente  Compromiso
101         Alto
102         Bajo
103         Medio
104         Bajo
105         Alto
106         Medio
107         Medio
```
