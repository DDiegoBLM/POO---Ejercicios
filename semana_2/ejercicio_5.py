
try:
    nota = int(input("Ingrese una nota(0-10): "))
    if nota >= 0 and nota <= 10:
        if nota >= 9:
            print("Sobresaliente")
        elif nota >= 7:
            print("Notable")
        elif nota == 6:
            print("Bien")
        elif nota == 5:
            print("Suficiente")
        else:
            print("Insuficiente")
    else:
        print("Error. La nota debe estar entre 0-10.")
except ValueError:
    print("Error. Debe ingresar un número válido.")