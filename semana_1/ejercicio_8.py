# Formula
# C = (F - 32) / 1.8

try:
    dato = int(input("Ingrese un valor en F°: "))
    celsius = (dato - 32) / 1.8
    print(f"La temperatura en grados celsius es de: {celsius:.2f}")

except ValueError:
    print("Error. Ingrese un valor entero válido.")