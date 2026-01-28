
def validar_datos(num):
    while True:
        try:
            numero = int(input(num))
            return numero
        except ValueError:
            print("Error. Debe ingresar un número válido.")

def cuadrado_primero(n1, n2):
    cuadrado_go = (n1**2)
    if n2 == cuadrado_go:
        return "El segundo es el cuadrado del primero"
    elif n2 < cuadrado_go:
        return "El segundo es menor que el cuadrado del primero"
    else:
        return "El segundo es mayor que el cuadrado del primero"
    

if __name__ == "__main__":
    num1 = validar_datos("Ingrese el 1er número: ")
    num2 = validar_datos("Ingrese el 2do número: ")

    cuadrado = cuadrado_primero(num1, num2)

    print(cuadrado)