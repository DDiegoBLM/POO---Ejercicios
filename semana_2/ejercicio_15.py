
def validar_numero(num):
    while True:
        try:
            numero = int(input(num))
            if numero > 99 and numero <= 99999:
                return numero
            else:
                print("Deben ser numeros de 3-5 cifras.")
        except ValueError:
            print("Error. Ingrese un número válido.")

def es_capicua(n):
    copia_num = n
    invertido = 0

    while copia_num > 0:
        ultimo = copia_num % 10
        invertido = (invertido * 10) + ultimo
        copia_num = copia_num // 10

    if n == invertido:
        return "El numero es capicúa."
    else:
        suma = n + invertido
        return f"El valor de la suma del numero mas su inverso es: {suma}"

if __name__ == "__main__":
    numero = validar_numero("Ingrese un número: ")
    respuesta = es_capicua(numero)
    
    