class ProductoCarrito:
    """Representa un único artículo dentro del carrito."""
    def __init__(self, nombre: str, precio: float, cantidad: int, descuento: float = 0.0):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad
        self.descuento = descuento # Descuento como porcentaje (e.g., 0.10 para 10%)

    def subtotal(self) -> float:
        """Calcula el subtotal con descuento para este producto."""
        sub = self.precio * self.cantidad
        return sub * (1 - self.descuento)

class CarritoCompras:
    """Gestiona la colección de productos y el cálculo total."""
    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto: ProductoCarrito):
        self.productos.append(producto)

    def calcular_total(self) -> float:
        """Suma los subtotales de todos los productos en el carrito."""
        total = 0.0
        for producto in self.productos:
            total += producto.subtotal()
        return total

# --- Uso ---
c1 = ProductoCarrito("Laptop", 1200.00, 1)
c2 = ProductoCarrito("Mouse", 25.00, 2, descuento=0.10) # 10% de descuento
c3 = ProductoCarrito("Monitor", 300.00, 1)

carrito = CarritoCompras()
carrito.agregar_producto(c1)
carrito.agregar_producto(c2)
carrito.agregar_producto(c3)

print("\n--- Carrito de Compras ---")
print(f"Producto 'Mouse' Subtotal (con 10% desc): ${c2.subtotal():.2f}")
print(f"TOTAL DE LA COMPRA: ${carrito.calcular_total():.2f}")