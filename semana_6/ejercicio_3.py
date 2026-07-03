
class CuentaBancaria:
    def __init__(self, nombre, saldo, tasaInteres):
        self.nombre = nombre
        self.saldo = saldo
        self.tasaInteres = tasaInteres

    def aplicaInteres(self):
        self.saldo += self.saldo * self.tasaInteres

    def mostrarSaldo(self):
        print(f"El saldo actual es:{self.saldo}.")

if __name__ == "__main__":
    cta_1 = CuentaBancaria("Juan de Arona", 1000, 0.3)
    cta_1.aplicaInteres()
    cta_1.mostrarSaldo()