from datetime import date, timedelta

class Libro:
    """Representa un libro en la biblioteca."""
    def __init__(self, titulo: str):
        self.titulo = titulo
        self.prestado = False

class Prestamo:
    """Representa un préstamo de un libro a un usuario."""
    def __init__(self, libro: Libro, usuario: str, dias_prestamo: int = 7):
        self.libro = libro
        self.usuario = usuario
        self.fecha_prestamo = date.today()
        self.fecha_vencimiento = self.fecha_prestamo + timedelta(days=dias_prestamo)
        self.libro.prestado = True

    def calcular_multa(self, fecha_devolucion: date) -> float:
        """Calcula la multa si la devolución es tardía (1.00 por día)."""
        if fecha_devolucion > self.fecha_vencimiento:
            dias_tarde = (fecha_devolucion - self.fecha_vencimiento).days
            return dias_tarde * 1.00 # 1.00 por día de multa
        return 0.0

# --- Uso ---
print("\n--- Biblioteca Digital ---")
l1 = Libro("POO para Principiantes")
p1 = Prestamo(l1, "Elena")

# Simular que han pasado 10 días desde el préstamo
fecha_actual = p1.fecha_prestamo + timedelta(days=10)

multa = p1.calcular_multa(fecha_actual)

print(f"Libro: {l1.titulo}")
print(f"Fecha Vencimiento: {p1.fecha_vencimiento}")
print(f"Fecha Devolución (simulada): {fecha_actual}")
print(f"Multa a pagar: ${multa:.2f}")