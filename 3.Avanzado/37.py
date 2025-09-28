class Habitacion:
    """Representa una habitación individual con su estado."""
    def __init__(self, numero: int, tipo: str, precio: float):
        self.numero = numero
        self.tipo = tipo
        self.precio = precio
        self.disponible = True

class Huesped:
    """Representa a la persona que se aloja."""
    def __init__(self, nombre: str):
        self.nombre = nombre

class Reserva:
    """Registro de la ocupación de una habitación por un huésped."""
    def __init__(self, habitacion: Habitacion, huesped: Huesped, dias: int):
        self.habitacion = habitacion
        self.huesped = huesped
        self.dias = dias
        self.costo_total = habitacion.precio * dias
        self.habitacion.disponible = False # Ocupa la habitación

class Hotel:
    """Gestor de habitaciones y reservas."""
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.habitaciones = []
        self.reservas = []

    def agregar_habitacion(self, habitacion: Habitacion):
        self.habitaciones.append(habitacion)

    def buscar_disponible(self) -> Habitacion | None:
        for hab in self.habitaciones:
            if hab.disponible:
                return hab
        return None

    def facturar(self, huesped: Huesped):
        reserva = next((r for r in self.reservas if r.huesped == huesped), None)
        if reserva:
            print(f"🧾 Factura de {huesped.nombre}: Hab. {reserva.habitacion.numero} ({reserva.dias} días)")
            print(f"   Total a pagar: ${reserva.costo_total:.2f}")

# --- Uso ---
print("\n--- Gestión Hotelera ---")
hotel = Hotel("El Gran Descanso")
hotel.agregar_habitacion(Habitacion(101, "Simple", 50.00))
hotel.agregar_habitacion(Habitacion(202, "Doble", 80.00))

h1 = Huesped("Sofía")

# Reserva 1
hab_libre = hotel.buscar_disponible()
if hab_libre:
    res = Reserva(hab_libre, h1, 3)
    hotel.reservas.append(res)
    print(f"Reserva creada para {h1.nombre} en Hab. {hab_libre.numero}.")
    hotel.facturar(h1)