class Transaccion:
    """Registro de un movimiento de dinero."""
    def __init__(self, tipo: str, monto: float):
        self.tipo = tipo  # "Deposito", "Retiro", "Transferencia"
        self.monto = monto

class Prestamo:
    """Un registro de deuda con interés."""
    def __init__(self, monto_inicial: float, tasa: float):
        self.monto_pendiente = monto_inicial
        self.tasa = tasa

    def calcular_pago_mensual(self) -> float:
        # Simulación de pago simple: 10% del capital + interés mensual
        interes = self.monto_pendiente * (self.tasa / 12)
        capital = self.monto_pendiente * 0.10
        return capital + interes

class Cuenta:
    """Cuenta bancaria que gestiona el saldo y el historial."""
    def __init__(self, titular: str, saldo: float):
        self.titular = titular
        self.saldo = saldo
        self.transacciones = []
        self.prestamos = []

    def realizar_transaccion(self, tipo: str, monto: float):
        t = Transaccion(tipo, monto)
        self.transacciones.append(t)
        if tipo == "Deposito":
            self.saldo += monto
        elif tipo == "Retiro" and self.saldo >= monto:
            self.saldo -= monto
        print(f"✅ {tipo} de ${monto:.2f}. Nuevo saldo: ${self.saldo:.2f}")

# --- Uso ---
print("\n--- Sistema Bancario Completo ---")
c = Cuenta("Laura Gómez", 1000.00)
c.realizar_transaccion("Deposito", 200.00)
c.realizar_transaccion("Retiro", 50.00)

p = Prestamo(5000.00, 0.08)
c.prestamos.append(p)
pago = p.calcular_pago_mensual()
print(f"💵 Pago mensual del préstamo: ${pago:.2f}")