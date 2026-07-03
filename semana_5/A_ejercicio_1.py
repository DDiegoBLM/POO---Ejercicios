
class Libro:
    def __init__(self, titulo, autor, genero, fecha_publi):
        self.titulo = titulo
        self.autor = autor
        self.genero = genero
        self.fecha_publi = fecha_publi
        self.disponible = True

    def prestar_libro(self):
        if self.disponible:
            self.disponible = False
            return f"Has prestado el libro '{self.titulo}' de {self.autor}."
        else:
            return f"Lo siento, el libro '{self.titulo}' no está disponible en este momento."

    def devolver_libro(self):
        if not self.disponible:
            self.disponible = True
            return f"Has devuelto el libro '{self.titulo}' de {self.autor}."
        else:
            return f"El libro '{self.titulo}' ya estaba disponible."
        
# Ejemplo de uso
# Main

if __name__ == "__main__":
    
    libro1 = Libro("Cien Años de Soledad", "Gabriel García Márquez", "Novela", 1967)

    print(libro1.prestar_libro())
    print(libro1.prestar_libro())
    print(libro1.devolver_libro())