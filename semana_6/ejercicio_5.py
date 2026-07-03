
class Estudiante:
    def __init__(self, codigo, nombre, curso, notParcial, notFinal):
        self.codigo = codigo
        self.nombre = nombre
        self.curso = curso
        self.notParcial = notParcial
        self.notFinal = notFinal

    def __str__(self):
        return f"Estudiante({self.codigo}, {self.nombre}, {self.curso})"

    def notaFinal(self):
        final = self.notParcial * 0.4 + self.notFinal * 0.6
        return f"La nota final es: {final}"
    
if __name__ == "__main__":
    estudiante_1 = Estudiante("u202320438", "Daniel", "POO", 18, 20)
    print(estudiante_1)
    print(estudiante_1.notaFinal())