matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
for fila in matriz:
    print(fila) 
for i in range(len(matriz)):
    for j in range(len(matriz[i])):
        print(matriz[i][j], end = " ")
    print()    
matriz [1][1] = 99
print(matriz)