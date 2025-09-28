class Ambiente:
    """Define las condiciones del ecosistema."""
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.recursos = 100

class Planta:
    """Productor base de la cadena."""
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.energia = 10

class Animal:
    """Clase base para todos los animales."""
    def __init__(self, especie: str, energia: int):
        self.especie = especie
        self.energia = energia

    def alimentarse(self, alimento):
        if isinstance(alimento, Planta):
            self.energia += alimento.energia
            print(f"🌿 {self.especie} come {alimento.nombre} y gana {alimento.energia} energía.")
        elif isinstance(alimento, Animal):
            self.energia += alimento.energia // 2 # Gana la mitad
            print(f"🥩 {self.especie} caza a {alimento.especie} y gana energía.")

class Depredador(Animal):
    def __init__(self, especie: str):
        super().__init__(especie, 50)

class Presa(Animal):
    def __init__(self, especie: str):
        super().__init__(especie, 30)

# --- Uso ---
print("\n--- Simulador de Ecosistema ---")
a = Ambiente("Bosque")
hierba = Planta("Hierba")
conejo = Presa("Conejo")
lobo = Depredador("Lobo")

conejo.alimentarse(hierba)
print(f"Energía del Conejo: {conejo.energia}")

lobo.alimentarse(conejo)
print(f"Energía del Lobo: {lobo.energia}")