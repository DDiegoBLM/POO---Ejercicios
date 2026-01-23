
a = 5
b = 5

print(a is not b) 

# La respuesta da False y aunque puede sonar simple porque solo se le está diciendo a no es b == False, 
# va mas por el tema de lugar en memoria que ocupa. Puedes verificarlo usando print(id(a)) y print(id(b))