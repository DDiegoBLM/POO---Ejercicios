
class Ticket:
    def __init__(self, costo, hora):
        self.costo = costo
        self.hora = hora

    def __str__(self):
        return f"Ticket({self.costo}, {self.hora})"
    
    def esNocheHora(self):
        hora = int(self.hora.split(':')[0])
        return 18 <= hora <= 23

    def totalDescuento(self, n):
        if 5 <= n <= 9:
            return 10
        elif n >= 10:
            return 20
        else:
            return 0

if __name__ == "__main__":
    boleto_1 = Ticket(100, '18:35')
    print(boleto_1)
    print(f"¿Es noche? {boleto_1.esNocheHora()}")
    print(f"Total descuento: {boleto_1.totalDescuento(20)}")
