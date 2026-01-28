# Formula C a F
# C = (F - 32) / 1.8

print("*" * 41)
print("Convertidor de grados Farenheit a Celsius")
print("*" * 41)
print()

try:
    f = float(input("Ingrese la cantidad en grados farenheit: "))
    c = (f - 32) / 1.8
    if f <= -459.67:
        print("Error. El número ingresado no puede ser menor que el cero absoluto (-459.67).")
    else:
        print(f"La cantidad en °F de {f} es de {c} en °C")
except ValueError:
    print("Error. Debe ingresar un valor válido.")