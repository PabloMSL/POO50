class Producto:
    """Representa un producto individual con su categoría."""
    def __init__(self, nombre: str, stock: int, categoria: str):
        self.nombre = nombre
        self.stock = stock
        self.categoria = categoria

class Inventario:
    """Gestiona la colección de productos y ofrece reportes."""
    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto: Producto):
        self.productos.append(producto)

    def reporte_stock(self):
        print("\n--- Reporte de Stock ---")
        for p in self.productos:
            estado = "Bajo" if p.stock < 5 else "OK"
            print(f"[{estado}] {p.nombre} ({p.categoria}): {p.stock} unidades")
    
    def buscar_categoria(self, categoria: str):
        resultados = [p.nombre for p in self.productos if p.categoria == categoria]
        print(f"\nProductos en '{categoria}': {', '.join(resultados)}")

# --- Uso ---
print("\n--- Inventario de Tienda ---")
inv = Inventario()
inv.agregar_producto(Producto("Leche", 12, "Lácteos"))
inv.agregar_producto(Producto("Pan", 3, "Panadería"))
inv.agregar_producto(Producto("Queso", 8, "Lácteos"))

inv.reporte_stock()
inv.buscar_categoria("Lácteos")