class Objeto:
    """Un elemento dentro del mundo virtual."""
    def __init__(self, nombre: str, valor: int):
        self.nombre = nombre
        self.posicion = (0, 0)
        self.valor = valor # Economía virtual

class Avatar:
    """El personaje del usuario con un inventario."""
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.inventario = []
        self.posicion = (0, 0)

    def interactuar(self, objeto: Objeto):
        print(f"✨ {self.nombre} interactúa con {objeto.nombre}.")
        if objeto.nombre == "Moneda":
            self.inventario.append(objeto)
            print(f"   {self.nombre} recolectó {objeto.valor} moneda virtual.")

class Mundo:
    """El entorno que contiene a los avatares y objetos."""
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.avatares = []
        self.objetos = []
        
    def simular_fisica(self):
        # Simulación simple de movimiento aleatorio
        for a in self.avatares:
            a.posicion = (a.posicion[0] + random.randint(-1, 1), a.posicion[1] + random.randint(-1, 1))
        print("🪐 Física simulada: Avatares se movieron ligeramente.")

# --- Uso ---
print("\n--- Metaverso Virtual ---")
m = Mundo("Ciudad Cripto")
a = Avatar("CyberPunk01")
m.avatares.append(a)

o1 = Objeto("Moneda", 10)
m.objetos.append(o1)

a.interactuar(o1)
m.simular_fisica()
print(f"Posición final de {a.nombre}: {a.posicion}")