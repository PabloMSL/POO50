import random

class Carta:
    """Representa una única carta con palo y valor."""
    def __init__(self, valor: str, palo: str):
        self.valor = valor
        self.palo = palo

    def __str__(self):
        return f"{self.valor} de {self.palo}"

class Baraja:
    """Colección de 52 cartas con funcionalidad de mezclar y repartir."""
    def __init__(self):
        valores = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
        palos = ['Corazones', 'Diamantes', 'Tréboles', 'Picas']
        self.cartas = [Carta(v, p) for v in valores for p in palos]
        
    def mezclar(self):
        random.shuffle(self.cartas)
        print("La baraja ha sido mezclada.")

    def repartir(self) -> Carta:
        """Reparte la carta superior de la baraja."""
        if not self.cartas:
            raise IndexError("No quedan cartas en la baraja.")
        return self.cartas.pop()

class Mano:
    """Colección de cartas que tiene un jugador."""
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.cartas = []

    def recibir_carta(self, carta: Carta):
        self.cartas.append(carta)

    def mostrar_mano(self):
        cartas_str = [str(c) for c in self.cartas]
        print(f"Mano de {self.nombre}: {', '.join(cartas_str)}")

# --- Uso ---
mi_baraja = Baraja()
mi_baraja.mezclar()

jugador1 = Mano("Jugador 1")
jugador2 = Mano("Jugador 2")

# Repartir 3 cartas a cada jugador
print("\n--- Repartiendo Cartas ---")
for _ in range(3):
    jugador1.recibir_carta(mi_baraja.repartir())
    jugador2.recibir_carta(mi_baraja.repartir())

jugador1.mostrar_mano()
jugador2.mostrar_mano()