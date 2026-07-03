
class Loro:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def mostrar_info(self):
        print(f"{self.nombre} tiene {self.edad} años.")

if __name__ == "__main__":
    loro1 = Loro("Azul", 10)
    loro2 = Loro("Galan", 15)

    loro1.mostrar_info()
    loro2.mostrar_info()
