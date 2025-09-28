import random

class Accion:
    """Una acción cotizada en el mercado."""
    def __init__(self, simbolo: str, precio: float):
        self.simbolo = simbolo
        self.precio = precio

    def fluctuar(self):
        # Simula una subida o bajada de hasta el 5%
        cambio = self.precio * random.uniform(-0.05, 0.05)
        self.precio += cambio
        self.precio = max(0.01, self.precio) # Asegura que no sea negativo

class Portafolio:
    """Colección de acciones que posee un inversor."""
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.acciones = {} # {Accion_obj: cantidad}

    def obtener_valor(self) -> float:
        return sum(a.precio * cant for a, cant in self.acciones.items())

class Mercado:
    """El contenedor y gestor de todas las acciones."""
    def __init__(self):
        self.acciones = []

    def simular_dia(self):
        for accion in self.acciones:
            accion.fluctuar()

# --- Uso ---
print("\n--- Simulador de Bolsa de Valores ---")
m = Mercado()
a1 = Accion("TECH", 100.00)
a2 = Accion("RETAIL", 50.00)
m.acciones.extend([a1, a2])

p = Portafolio("Mi Inversión")
p.acciones[a1] = 10
p.acciones[a2] = 20

print(f"Valor inicial del portafolio: ${p.obtener_valor():.2f}")

m.simular_dia()
print("Día de simulación completado.")
print(f"Precio TECH actual: ${a1.precio:.2f}")
print(f"Valor actual del portafolio: ${p.obtener_valor():.2f}")