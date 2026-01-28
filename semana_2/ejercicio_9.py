
def calcular_años(c1, c2):
    cambio_1 = int(c1[-4:])
    cambio_2 = int(c2[-4:])
    if cambio_2 > cambio_1:
        diferencia = cambio_2 - cambio_1
    else:
        diferencia = cambio_1 - cambio_2
    return f"La diferencia de años es de {diferencia}"

cadena_1 = "El tercer campeonato mundial de fútbol fue en 1938"
cadena_2 = "El cuarto campeonato mundial de fútbol fue en 1950"

print(calcular_años(cadena_1, cadena_2))

