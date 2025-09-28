import random
from collections import Counter

class Dado:
    def __init__(self, caras: int = 6):
        if caras < 2:
            raise ValueError("El dado debe tener al menos 2 caras.")
        self.caras = caras
        # Counter registra la frecuencia de cada resultado
        self.estadisticas = Counter()

    def lanzar(self) -> int:
        # Genera un número aleatorio entre 1 y el número de caras (ambos incluidos)
        resultado = random.randint(1, self.caras)
        self.estadisticas[resultado] += 1
        return resultado

    def obtener_estadisticas(self) -> dict:
        return dict(self.estadisticas)

# --- Ejemplo de Uso Simple ---
print("--- Usando el Dado Simple (D6) ---")
mi_dado = Dado(6)

# Lanzamos 15 veces
for _ in range(15):
    print(f"Resultado: {mi_dado.lanzar()}")

# Mostramos solo las estadísticas de frecuencia
stats = mi_dado.obtener_estadisticas()
total = sum(stats.values())

print("\n--- Resumen de Lanzamientos ---")
print(f"Total de lanzamientos: {total}")
# Ordenamos para una mejor lectura
print("Frecuencia de caras:", dict(sorted(stats.items())))