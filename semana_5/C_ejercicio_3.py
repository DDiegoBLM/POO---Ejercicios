# Sistema Bancario

class CuentaBancaria:
    def __init__(self, titular, saldo = 0):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, monto):
        self.saldo += monto
        return f"Has depositado {monto}. Saldo actual: {self.saldo}."

    def mostrar_saldo(self):
        return f"El saldo actual de {self.titular} es: {self.saldo}."

    def retirar(self, monto):
        if self.saldo >= monto:
            self.saldo -= monto
            return f"Usted a retirado un monto de {monto}. Saldo actual: {self.saldo}"
        else:
            return "Fondos Insuficientes."

#Main

if __name__ == "__main__":
    cliente1 = CuentaBancaria("Diego")
    print(cliente1.depositar(200))
    print(cliente1.mostrar_saldo())
    print(cliente1.retirar(50))
    print(cliente1.retirar(200))