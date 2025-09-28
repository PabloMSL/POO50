class CuentaBanco:
    def __init__(self, saldoprivado):
        self.saldoprivado = saldoprivado
    def depositar(self, cantidad):
        self.saldoprivado += cantidad
        print(f"Depósito: {cantidad}. Nuevo saldo: {self.saldoprivado}")
    def retirar(self, cantidad):
        if cantidad <= self.saldoprivado:
            self.saldoprivado -= cantidad
            print(f"Retiro: {cantidad}. Nuevo saldo: {self.saldoprivado}")
        else:
            print("Fondos insuficientes para el retiro.")
    def consultar_saldo(self):
        return self.saldoprivado
cuenta = CuentaBanco(1000)
cuenta.depositar(500)
cuenta.retirar(200)
print("Saldo actual:", cuenta.consultar_saldo())
