
# Reglas asociativas en Python

a,b,c = 10, 100, 1000

ejem_a = ((b*b)-(4*a*c)) / (2*a) 
ejem_b = (b*b-4*a*c) / (2*a)
ejem_c = b*b-4*a*c / 2*a
ejem_d = (b*b) - (4*a*c/2*a)
ejem_e = 1/2 *b
ejem_f = b/2

print(ejem_a, ejem_b, ejem_c, ejem_d, ejem_e, ejem_f)

# Con esto podemos comprobar que la regla asociativa en Python se evalúa de izquierda a derecha y
# comprobamos que a y b son iguales, asimismo como c con d y e con f
