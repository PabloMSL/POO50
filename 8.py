class Producto:
    def __init__(self, codigo, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock
        self.codigo = codigo
    def aplicar_descuento(self, porcentaje):
        if self.precio < 0 or porcentaje < 0:
            return "Error: El precio y el porcentaje deben ser valores positivos."
        else:
            descuento = self.precio * (porcentaje / 100)
            precio_con_descuento = self.precio - descuento
            return precio_con_descuento
producto1 = Producto("001", "Laptop", 1500, 10)
print("Precio con descuento del 10%:", producto1.aplicar_descuento(10))
producto2 = Producto("002", "Smartphone", 800, 20)
print("Precio con descuento del 15%:", producto2.aplicar_descuento(15))
producto3 = Producto("003", "Tablet", 300, 15)
print("Precio con descuento del 5%:", producto3.aplicar_descuento(5))
print("Precio con descuento del -5%:", producto3.aplicar_descuento(-5))
