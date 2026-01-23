print("\n--- Convertidor de segundos a horas ---\n")

try:
    
    numero = int(input("Ingrese la cantidad de segundos para convertir a horas (debe ser entero): "))

    hora = numero // 3600
    segundos_prim = numero % 3600
    minutos = segundos_prim // 60
    segundos_finales = segundos_prim % 60

    print("\nResultado: ")
    print(f"{numero} segundos equivalen a:")
    print(f"{hora} horas, {minutos} minutos y {segundos_finales} segundos.")

except ValueError:
    print("Error. Debe ingresar un entero.")