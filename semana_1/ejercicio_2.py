
x = 10

polinomio = (13 * pow(x,3)) + (1/2 * pow(x, 0.5)) - x + 3

forma_2 = (13 * x**3) + (1/2 * x**(1/2)) - x + 3

print(f"El valor de la primera manera del polinomio es: {polinomio:.2f}") 
# Usamos el :.2f para que asi solo muestre 2 decimales, puedes probar quitándolo también 
print(f"El valor de la segunda forma es: {forma_2:.2f}")