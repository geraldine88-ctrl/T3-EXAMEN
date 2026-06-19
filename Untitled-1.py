def imprime(mat):
    for fila in mat:
        print(fila)
    print()


def valido(lab, res, f, c):

    if f < 0 or f >= len(lab):
        return False

    if c < 0 or c >= len(lab[0]):
        return False

    if lab[f][c] == 0:
        return False

    if res[f][c] == 1:
        return False

    return True


def sollab(lab, res, f, c, vidas):

    if not valido(lab, res, f, c):
        return False

    nuevas_vidas = vidas

    if lab[f][c] == -1:
        nuevas_vidas -= 1

    elif lab[f][c] == -2:
        nuevas_vidas -= 2
        
    if nuevas_vidas <= 0:
        return False

   
    res[f][c] = 1

    print("Posición:", (f, c))
    print("Vidas:", nuevas_vidas)
    imprime(res)

   
    if f == len(lab)-1 and c == 0:
        return True

    if sollab(lab, res, f+1, c, nuevas_vidas):
        return True

    if sollab(lab, res, f, c+1, nuevas_vidas):
        return True

    if sollab(lab, res, f-1, c, nuevas_vidas):
        return True
    if sollab(lab, res, f, c-1, nuevas_vidas):
        return True
    print("Retrocediendo desde:", (f, c))

    res[f][c] = 0
    imprime(res)

    return False


lab = [
    ['F',1,1,1,0,1,1,1,1],
    [-2,0,0,-1,0,1,0,1,0],
    [1,1,0,1,1,1,0,1,0],
    [0,1,0,-1,0,0,0,-1,0],
    [1,1,1,1,1,1,1,1,0],
    [-1,0,0,0,0,0,0,1,1],
    [1,1,1,1,-1,1,1,1,0],
    [1,0,0,1,0,1,0,1,0],
    ['I',1,-1,1,1,1,0,1,1]
]

res = []

for i in range(9):
    fila = []
    for j in range(9):
        fila.append(0)
    res.append(fila)

print("LABERINTO ORIGINAL\n")
imprime(lab)

print("RECORRIDO DEL RATÓN\n")

if sollab(lab, res, 0, 0, 3):

    print("EL RATÓN ENCONTRÓ LA SALIDA\n")

    print("CAMINO FINAL")
    imprime(res)

else:

    print("NO EXISTE UN CAMINO VÁLIDO")