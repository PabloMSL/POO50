class Producto:
    """Un artículo disponible para la venta."""
    def __init__(self, sku: str, nombre: str, precio: float):
        self.sku = sku
        self.nombre = nombre
        self.precio = precio

class Carrito:
    """Contenedor temporal para productos seleccionados."""
    def __init__(self):
        # Almacena {Producto_obj: cantidad}
        self.items = {}

    def agregar_item(self, producto: Producto, cantidad: int = 1):
        if producto in self.items:
            self.items[producto] += cantidad
        else:
            self.items[producto] = cantidad

    def calcular_total(self) -> float:
        total = sum(p.precio * cant for p, cant in self.items.items())
        return total

class Orden:
    """Registro de una compra realizada."""
    def __init__(self, usuario: str, carrito: Carrito):
        self.usuario = usuario
        self.items = carrito.items # Transfiere los items del carrito
        self.total = carrito.calcular_total()
        self.estado = "Pendiente de Pago"

class Pago:
    """Maneja la transacción final."""
    def __init__(self, orden: Orden):
        self.orden = orden

    def procesar_pago(self, metodo: str) -> bool:
        print(f"💰 Procesando pago de ${self.orden.total:.2f} con {metodo}...")
        
        # Simulación de pago
        if metodo in ["Tarjeta", "PayPal", "Transferencia"]:
            self.orden.estado = "Pagado y Procesando Envío"
            print(f"✅ Pago exitoso. Nueva Orden: {self.orden.estado}")
            return True
        else:
            self.orden.estado = "Fallo en Pago"
            print("❌ Error de pago: Método no válido.")
            return False

# --- Uso ---
print("\n--- E-commerce Completo ---")
p1 = Producto("A1", "Teclado Mecánico", 85.00)
p2 = Producto("B2", "Ratón Gaming", 35.00)
usuario = "Marco"

# 1. Carrito
mi_carrito = Carrito()
mi_carrito.agregar_item(p1)
mi_carrito.agregar_item(p2, 2)

print(f"Subtotal del carrito: ${mi_carrito.calcular_total():.2f}")

# 2. Orden
mi_orden = Orden(usuario, mi_carrito)
print(f"Orden creada. Estado: {mi_orden.estado}")

# 3. Pago
mi_pago = Pago(mi_orden)
mi_pago.procesar_pago("Tarjeta")