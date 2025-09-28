class DetallePedido:
    """Representa un artículo específico y su cantidad en un pedido."""
    def __init__(self, producto: str, cantidad: int, precio_unitario: float):
        self.producto = producto
        self.cantidad = cantidad
        self.precio_unitario = precio_unitario

    def subtotal(self) -> float:
        return self.cantidad * self.precio_unitario

class Pedido:
    """Representa una orden de compra con un cliente, detalles y estado."""
    ESTADOS = ["Pendiente", "Procesando", "Enviado", "Entregado"]
    
    def __init__(self, cliente: str):
        self.cliente = cliente
        self.detalles = []
        self.estado = self.ESTADOS[0]

    def agregar_item(self, detalle: DetallePedido):
        self.detalles.append(detalle)

    def calcular_total(self) -> float:
        return sum(d.subtotal() for d in self.detalles)

    def actualizar_estado(self):
        try:
            indice_actual = self.ESTADOS.index(self.estado)
            self.estado = self.ESTADOS[indice_actual + 1]
            print(f"📦 Pedido de {self.cliente} actualizado a: {self.estado}")
        except IndexError:
            print(f"El pedido de {self.cliente} ya está en estado final: {self.estado}")

# --- Uso ---
print("\n--- Sistema de Pedidos ---")
pedido_carlos = Pedido("Carlos López")

pedido_carlos.agregar_item(DetallePedido("Camiseta", 2, 25.00))
pedido_carlos.agregar_item(DetallePedido("Pantalón", 1, 50.00))

print(f"Total a pagar por {pedido_carlos.cliente}: ${pedido_carlos.calcular_total():.2f}")

pedido_carlos.actualizar_estado() # Pendiente -> Procesando
pedido_carlos.actualizar_estado() # Procesando -> Enviado