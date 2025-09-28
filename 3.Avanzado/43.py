class Producto:
    """Artículo que se gestiona en el inventario."""
    def __init__(self, nombre: str, stock_actual: int):
        self.nombre = nombre
        self.stock_actual = stock_actual
        self.stock_minimo = 5 # Límite para reordenar

class Proveedor:
    """Entidad que suministra productos."""
    def __init__(self, nombre: str):
        self.nombre = nombre

class Orden:
    """Registro de un pedido de reabastecimiento."""
    def __init__(self, producto: Producto, cantidad: int, proveedor: Proveedor):
        self.producto = producto
        self.cantidad = cantidad
        self.proveedor = proveedor

class Almacen:
    """El contenedor del inventario y la lógica de gestión."""
    def __init__(self):
        self.inventario = {} # {nombre_producto: Producto_obj}

    def agregar_producto(self, producto: Producto):
        self.inventario[producto.nombre] = producto

    def predecir_stock(self):
        print("\n--- Predicción de Stock ---")
        for nombre, producto in self.inventario.items():
            if producto.stock_actual <= producto.stock_minimo:
                print(f"🚨 ALERTA: {nombre} ({producto.stock_actual}) necesita reorden. Se sugiere pedir 10.")
                p = Proveedor("Provedor X")
                orden = Orden(producto, 10, p)
                print(f"   Orden de compra generada para {p.nombre}.")
            else:
                print(f"✅ {nombre} ({producto.stock_actual}) está en nivel óptimo.")

# --- Uso ---
print("\n--- Sistema de Inventario Inteligente ---")
a = Almacen()
a.agregar_producto(Producto("Laptop", 3))
a.agregar_producto(Producto("Monitor", 15))
a.predecir_stock()