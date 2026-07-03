
import random as rd

def crear_aleatorios():
    lista = []

    for _ in range(50):
        lista.append(rd.randint(1, 100))
    return lista

# for i in lista:
#     nuevo = i * 2
#     i = lista.append(nuevo)

# print(lista)