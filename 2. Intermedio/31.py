class Vehiculo:
    """Representa un vehículo de transporte (ej: autobús)."""
    def __init__(self, placa: str, capacidad: int):
        self.placa = placa
        self.capacidad = capacidad

class Pasajero:
    """Representa a una persona que utiliza el transporte."""
    def __init__(self, nombre: str):
        self.nombre = nombre

class Ruta:
    """Define una ruta de transporte con un vehículo y lista de pasajeros."""
    def __init__(self, nombre: str, vehiculo: Vehiculo, horario: str):
        self.nombre = nombre
        self.vehiculo = vehiculo
        self.horario = horario
        self.pasajeros = []

    def abordar(self, pasajero: Pasajero):
        if len(self.pasajeros) < self.vehiculo.capacidad:
            self.pasajeros.append(pasajero)
            print(f"✅ {pasajero.nombre} abordó la ruta {self.nombre}.")
        else:
            print(f"❌ La ruta {self.nombre} está llena. Capacidad: {self.vehiculo.capacidad}")

    def describir(self):
        nombres = [p.nombre for p in self.pasajeros]
        print(f"\n--- Ruta {self.nombre} ---")
        print(f"Horario: {self.horario} | Vehículo: {self.vehiculo.placa}")
        print(f"Pasajeros a bordo ({len(nombres)}): {', '.join(nombres) if nombres else 'Ninguno'}")

# --- Uso ---
print("--- Sistema de Transporte ---")
bus_a = Vehiculo("ABC-123", 2) # Capacidad muy baja para la prueba
ruta_central = Ruta("Central", bus_a, "08:00 AM")

p1 = Pasajero("Ana")
p2 = Pasajero("Beto")
p3 = Pasajero("Carlos") # Este fallará

ruta_central.abordar(p1)
ruta_central.abordar(p2)
ruta_central.abordar(p3)

ruta_central.describir()