class Paquete:
    """Un artículo que necesita ser transportado."""
    def __init__(self, id_paquete: str, destino: str):
        self.id_paquete = id_paquete
        self.destino = destino
        self.entregado = False

class Vehiculo:
    """Medio de transporte con capacidad."""
    def __init__(self, placa: str, capacidad_max: int):
        self.placa = placa
        self.capacidad_max = capacidad_max

class Ruta:
    """Una asignación de paquetes a un vehículo."""
    def __init__(self, nombre: str, vehiculo: Vehiculo):
        self.nombre = nombre
        self.vehiculo = vehiculo
        self.paquetes = []

    def cargar_paquete(self, paquete: Paquete):
        if len(self.paquetes) < self.vehiculo.capacidad_max:
            self.paquetes.append(paquete)
            print(f"📦 Paquete {paquete.id_paquete} cargado en {self.nombre}.")
        else:
            print(f"❌ Vehículo {self.vehiculo.placa} lleno.")

    def optimizar_entrega(self):
        # Optimización simple: ordena por destino alfabético
        self.paquetes.sort(key=lambda p: p.destino)
        print(f"🔄 Ruta {self.nombre} optimizada por destino alfabético.")

# --- Uso ---
print("\n--- Sistema de Logística ---")
v = Vehiculo("LOG-456", 2)
r = Ruta("Zona Sur", v)

p1 = Paquete("P001", "Avenida B")
p2 = Paquete("P002", "Calle A")
p3 = Paquete("P003", "Avenida C")

r.cargar_paquete(p1)
r.cargar_paquete(p2)
r.cargar_paquete(p3) # Fallará por capacidad

r.optimizar_entrega()
print("Orden de entrega (después de optimizar):", [p.destino for p in r.paquetes])