
def validar_enteros(m):
    new_list = []
    while True:
        try:
            numero = int(input(m))
            if numero > 0:
                new_list.append(numero)
            else:
                print("Saliendo...")
                return new_list
        except ValueError:
            print("Error. Debe ingresar un número válido.")

if __name__ == "__main__":
    entero = validar_enteros("Ingrese el número: ")
    print("---Total de números---")
    print(f"\t{len(entero)}")
    print("---Ultimo numero---")
    print(f"\t{entero[-1]}")
    print("---Lista inversa---")
    print(entero[::-1])