class Recurso:
    """Representa algo que puede ser reservado (sala, equipo, etc.)."""
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.reservas = []
        
    def esta_disponible(self, fecha: str) -> bool:
        """Verifica si el recurso está libre en una fecha específica."""
        return fecha not in [r.fecha for r in self.reservas]

class Reserva:
    """Representa una reserva específica."""
    def __init__(self, recurso: Recurso, usuario: str, fecha: str):
        self.recurso = recurso
        self.usuario = usuario
        self.fecha = fecha

    def confirmar(self):
        if self.recurso.esta_disponible(self.fecha):
            self.recurso.reservas.append(self)
            print(f"Reserva CONFIRMADA: {self.recurso.nombre} por {self.usuario} el {self.fecha}")
            return True
        else:
            print(f"Reserva FALLIDA: {self.recurso.nombre} ya está reservado el {self.fecha}")
            return False

# --- Uso ---
print("\n--- Sistema de Reservas ---")
sala = Recurso("Sala de Juntas A")

r1 = Reserva(sala, "Gerente", "2025-10-20")
r2 = Reserva(sala, "Equipo IT", "2025-10-20") # Intento de reserva duplicada

r1.confirmar()
r2.confirmar() # Fallará