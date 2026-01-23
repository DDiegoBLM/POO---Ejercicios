# Le añadimos un 0 decimal a los valore sy comparamos con el ejercicio anterior
a, b, c = 10.0, 100.0, 1000.0 

ejem_a = ((b*b)-(4*a*c)) / (2*a) 
ejem_b = (b*b-4*a*c) / (2*a)
ejem_c = b*b-4*a*c / 2*a
ejem_d = (b*b) - (4*a*c/2*a)
ejem_e = 1/2 *b
ejem_f = b/2

print(ejem_a, ejem_b, ejem_c, ejem_d, ejem_e, ejem_f)

# Resultado vemos que son iguales y esto se debe a que aunque en el anterior ejercicio no se haya escrito
# el .0 adicional, python te devuelve un float al usar "/"