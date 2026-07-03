
def lista_nueva():
    lista = []

    for i in range(1, 11):
        lista.append(i)
    return lista
    
if __name__ == "__main__":
    nuevo = lista_nueva()
    print(nuevo)
    print(nuevo[::-1])