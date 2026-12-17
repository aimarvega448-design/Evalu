# TALLER: MATRICES EN PYTHON
# Programacion Basica
# Cinco ejercicios

# --------------------------------------------------
# EJERCICIO 1 - Crear y mostrar
# Crear una matriz 3x3 con los numeros del 1 al 9
# e imprimir cada elemento con su posicion [i][j].
# --------------------------------------------------

print("\nEJERCICIO 1 - Crear y mostrar")

mat = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for i in range(3):
    for j in range(3):
        print("Elemento:", mat[i][j], "Posicion:", [i][j])


# --------------------------------------------------
# EJERCICIO 2 - Tabla de multiplicar
# Crear una matriz 5x5 usando comprension de listas
# e imprimirla fila por fila.
# --------------------------------------------------

print("\nEJERCICIO 2 - Tabla de multiplicar")

mat = [[(i + 1) * (j + 1) for j in range(5)] for i in range(5)]

for fila in mat:
    print(fila)


# --------------------------------------------------
# EJERCICIO 3 - Notas del salon
# Matriz de 3 estudiantes y 4 materias.
# Calcular el promedio de cada estudiante.
# --------------------------------------------------

print("\nEJERCICIO 3 - Notas del salon")

notas = [
    [4.0, 3.5, 4.2, 4.5],
    [3.0, 3.8, 4.0, 3.5],
    [4.5, 4.2, 3.9, 5.0]
]

for i in range(3):
    suma = 0

    for j in range(4):
        suma = suma + notas[i][j]

    promedio = suma / 4
    print("Estudiante", i + 1, "Promedio:", round(promedio, 2))


# --------------------------------------------------
# EJERCICIO 4 - Suma de columnas
# Calcular e imprimir la suma de cada columna
# de una matriz 3x3.
# --------------------------------------------------

print("\nEJERCICIO 4 - Suma de columnas")

mat = [
    [2, 4, 6],
    [1, 3, 5],
    [7, 8, 9]
]

for j in range(3):
    suma = 0

    for i in range(3):
        suma = suma + mat[i][j]

    print("Suma de la columna", j + 1, ":", suma)


# --------------------------------------------------
# EJERCICIO 5 - Buscar el maximo
# Crear una matriz 4x4 con numeros aleatorios
# y encontrar el elemento mayor.
# --------------------------------------------------

import random

print("\nEJERCICIO 5 - Buscar el maximo")

mat = [[random.randint(1, 100) for j in range(4)] for i in range(4)]

mayor = mat[0][0]

for i in range(4):
    for j in range(4):
        print(mat[i][j], end=" ")

        if mat[i][j] > mayor:
            mayor = mat[i][j]

    print()

print("El numero mayor es:", mayor)
