# TALLER: LISTAS Y DICCIONARIOS EN PYTHON
# Cinco ejercicios

# --------------------------------------------------
# EJERCICIO 1 - Mi lista de favoritos
# Crear una lista con 5 peliculas o series favoritas.
# Imprimir el primer y ultimo elemento, agregar otro
# con append(), ordenar la lista e imprimirla.
# --------------------------------------------------

print("\nEJERCICIO 1 - Mi lista de favoritos")

favoritos = ["Interestelar", "Breaking Bad", "Shrek", "Dark", "Coco"]

print("Primer elemento:", favoritos[0])
print("Ultimo elemento:", favoritos[-1])

favoritos.append("The Walking Dead")
favoritos.sort()

print("Lista ordenada:", favoritos)


# --------------------------------------------------
# EJERCICIO 2 - Diccionario de estudiante
# Crear un diccionario con nombre, codigo y promedio.
# Imprimir nombre y promedio. Agregar la clave ciudad.
# --------------------------------------------------

print("\nEJERCICIO 2 - Diccionario de estudiante")

estudiante = {
    "nombre": "Johan",
    "codigo": 12345,
    "promedio": 4.2
}

print("Nombre:", estudiante["nombre"])
print("Promedio:", estudiante["promedio"])

estudiante["ciudad"] = "Bogota"

print("Diccionario actualizado:", estudiante)


# --------------------------------------------------
# EJERCICIO 3 - Comprension de listas
# Crear en una sola linea los cuadrados del 1 al 10
# y los numeros impares del 1 al 20.
# --------------------------------------------------

print("\nEJERCICIO 3 - Comprension de listas")

cuadrados = [numero ** 2 for numero in range(1, 11)]
impares = [numero for numero in range(1, 21) if numero % 2 != 0]

print("Cuadrados:", cuadrados)
print("Numeros impares:", impares)


# --------------------------------------------------
# EJERCICIO 4 - Conteo y busqueda
# Contar cuantas veces aparece 'a', encontrar la
# primera posicion de 'c' y eliminar duplicados.
# --------------------------------------------------

print("\nEJERCICIO 4 - Conteo y busqueda")

letras = ['a', 'b', 'a', 'c', 'b', 'a', 'd']

print("Lista original:", letras)
print("Veces que aparece 'a':", letras.count('a'))
print("Posicion de la primera 'c':", letras.index('c'))

sin_duplicados = list(set(letras))
print("Lista sin duplicados:", sin_duplicados)


# --------------------------------------------------
# EJERCICIO 5 - Notas por materia
# Crear un diccionario con 3 materias y listas de notas.
# Calcular el promedio de cada materia e indicar cual
# tiene el promedio mas alto.
# --------------------------------------------------

print("\nEJERCICIO 5 - Notas por materia")

notas = {
    "Matematicas": [4.0, 3.5, 4.2],
    "Ingles": [4.5, 4.0, 3.8],
    "Programacion": [4.8, 4.6, 5.0]
}

promedios = {}

for materia, calificaciones in notas.items():
    promedio = sum(calificaciones) / len(calificaciones)
    promedios[materia] = promedio
    print("Promedio de", materia, ":", round(promedio, 2))

materia_mayor = max(promedios, key=promedios.get)
print("La materia con el promedio mas alto es:", materia_mayor)
print("Promedio mas alto:", round(promedios[materia_mayor], 2))
