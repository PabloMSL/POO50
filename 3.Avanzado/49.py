class Neurona:
    """Una unidad de procesamiento con un valor (peso) simple."""
    def __init__(self, peso_inicial: float):
        self.peso = peso_inicial

class Red:
    """Una capa de neuronas simple."""
    def __init__(self, num_neuronas: int):
        self.neuronas = [Neurona(random.random()) for _ in range(num_neuronas)]

    def entrenar(self, dato_entrada: float, error: float):
        # Simulación de ajuste de pesos
        for n in self.neuronas:
            # Si hay error, ajusta el peso ligeramente
            n.peso += error * 0.1
        print("🧠 Pesos de la red ajustados (entrenamiento completado).")

    def prediccion(self, entrada: float) -> float:
        # Predicción simple: Suma ponderada
        salida = sum(n.peso * entrada for n in self.neuronas)
        return salida

# --- Uso ---
print("\n--- Sistema de Inteligencia Artificial ---")
red = Red(2)

# Simulación de entrenamiento (queremos que 1.0 devuelva cerca de 0.5)
entrada = 1.0
salida_deseada = 0.5

print(f"Predicción inicial: {red.prediccion(entrada):.3f}")

# Simulación de entrenamiento
salida_obtenida = red.prediccion(entrada)
error = salida_deseada - salida_obtenida
red.entrenar(entrada, error)

print(f"Predicción final: {red.prediccion(entrada):.3f}")