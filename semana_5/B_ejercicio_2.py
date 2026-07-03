
import math

class Esfera:
    PI = math.pi
    def __init__(self, radio):
        self.radio = radio

    def calcular_volumen(self):
        return (4/3) * Esfera.PI * (self.radio**3)

    def calcular_area(self):
        return 4 * Esfera.PI * (self.radio**2)
    
# Ejemplo de uso

if __name__ == "__main__":
    esfera = Esfera(5)
    print(f"El volumen de la esfera es: {esfera.calcular_volumen():.2f}")
    print(f"El área de la esfera es: {esfera.calcular_area():.2f}")
