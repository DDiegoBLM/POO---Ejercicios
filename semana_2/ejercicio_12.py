
def ordenar_datos(n1, n2, n3):
    mayor = n1
    menor = n1
    if n2 > mayor:
        mayor = n2
    if n2 < menor:
        menor = n2
    if n3 > mayor:
        mayor = n3
    if n3 < menor:
        menor = n3
    medio = (n1 + n2 + n3) - mayor - menor

    return mayor, medio, menor
    
def validar(numero):
    while True:
        try:
            dato = int(input(numero))
            if dato > 0:
                return dato
            else:
                print("Solo se aceptan numeros positivos.")
        except ValueError:
            print("Error. Debe ingresar un número válido.")
        
if __name__ == "__main__":
    num1 = validar("Ingrese el 1er numero: ")
    num2 = validar("Ingrese el 2do numero: ")
    num3 = validar("Ingrese el 3er numero: ")

    print("--- Numeros ordenados ---")
    print(ordenar_datos(num1, num2, num3))