
try:
    numero = int(input("Ingrese un número entero: "))
    if numero > 0:
        variable = numero / 2
        if (variable % 2) == 0:
            print(f"El numero {numero} es el doble de un par.")
        else:
            print(f"El numero {numero} es el doble de un impar.")
    else:
        print("Error. El número debe ser mayor a 0.")
except ValueError:
    print("Error. Debe ingresar un valor válido.")

# Aqui el programa funciona, aunque no se valida todavía que sea un numero decimal (este no aplicaria como par e impar)