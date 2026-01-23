
# Evalúe el polinomio

x = int(input("Valor de x: "))

polinomio = pow(x, 4) + pow(x, 3) + (2*(pow(x, 2))) - x + 11 # En el python actual se puede usar el pow sin llamar a la libreria <<math>>
 
print(f"El resultado del polinomio con el valor de {x} es: {polinomio}")