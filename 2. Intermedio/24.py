class CuentaBancaria:
    """Clase base para cualquier cuenta bancaria."""
    def __init__(self, titular: str, saldo: float):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, monto: float):
        self.saldo += monto
        print(f"Depósito de ${monto:.2f} realizado.")

    def ver_saldo(self):
        print(f"Saldo de {self.titular}: ${self.saldo:.2f}")
        
class CuentaAhorros(CuentaBancaria):
    """Cuenta con intereses anuales."""
    def __init__(self, titular: str, saldo: float, tasa_interes: float):
        super().__init__(titular, saldo)
        self.tasa_interes = tasa_interes # Ej: 0.05 para 5%

    def aplicar_intereses(self):
        intereses = self.saldo * self.tasa_interes
        self.saldo += intereses
        print(f"Intereses aplicados ({self.tasa_interes*100:.1f}%): +${intereses:.2f}")

class CuentaCorriente(CuentaBancaria):
    """Cuenta con límite de sobregiro."""
    def __init__(self, titular: str, saldo: float, limite_sobregiro: float):
        super().__init__(titular, saldo)
        self.limite_sobregiro = limite_sobregiro

    def retirar(self, monto: float):
        if self.saldo + self.limite_sobregiro >= monto:
            self.saldo -= monto
            print(f"Retiro de ${monto:.2f} exitoso.")
        else:
            print(f"Error: Monto excede el límite de sobregiro de ${self.limite_sobregiro:.2f}.")

# --- Uso ---
print("\n--- Cuenta Bancaria Avanzada ---")
ahorros = CuentaAhorros("Alicia", 1000.00, 0.03)
corriente = CuentaCorriente("Beto", 500.00, 200.00)

corriente.retirar(600.00) # Debería usar el sobregiro (Saldo: -100)
ahorros.aplicar_intereses()
ahorros.ver_saldo()