import math as m

class Circulo:
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        calcular = m.pi * (self.radio**2)
        return f"El área del cuadrado es: {calcular}."
    
    def circunferencia(self):
        calc = self.radio * 2 * m.pi
        return f"La circunferencia es {calc}."

if __name__ == "__main__":
    circ_1 = Circulo(3)
    circ_2 = Circulo(10)
    circ_3 = Circulo(5)

    print(circ_1.area())
    print(circ_1.circunferencia())
    print(circ_2.area())
    print(circ_2.circunferencia())
    print(circ_3.area())
    print(circ_3.circunferencia())
