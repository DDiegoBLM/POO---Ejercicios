
try:
    numero = int(input("Ingrese un número: "))
    if numero > 0 and numero <= 100:
        if numero > 99:
            print(f"El numero {numero} tiene 3 digitos")
        elif numero > 9:
            print(f"El numero {numero} tiene 2 digitos") 
        else:
            print(f"El {numero} tiene 1 digito")
    else:
        print("Error. Debe ingresar un numero en el intervalo (1-100)")
except ValueError:
    print("Error. Debe ingresar un número entero válido")