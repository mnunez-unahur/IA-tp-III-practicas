import numpy as np
import sys

def busqueda_lineal(lista:np.array, valor):
    print(f"buscando {valor} en {lista}")
    for i in range(len(lista)):
        if lista[i] == valor:
            return i

    return -1

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("ingrese un número")
        sys.exit(1)


    valor = int(sys.argv[1])
    lista = np.array([10,14,19,26,27,31,33,42,44])
    pos = busqueda_lineal(lista, valor)
    print(pos)
