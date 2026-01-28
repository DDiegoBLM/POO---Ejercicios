
try:
    n1 = int(input("Ingrese el primer numero: "))
    n2 = int(input("Ingrese el segundo numero: "))
    n3 = int(input("Ingrese el tercer numero: "))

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
    print(f"El menor de los numeros es {menor} y el mayor es {mayor}")
    
except ValueError:
    print("Error.")
