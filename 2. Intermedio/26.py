class Calificacion:
    """Representa una calificación específica con su peso."""
    def __init__(self, valor: float, peso: float):
        self.valor = valor
        self.peso = peso # Ej: 0.4 para 40%

class Materia:
    """Gestiona las calificaciones de un estudiante en una materia."""
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.calificaciones = []

    def agregar_calificacion(self, cal: Calificacion):
        self.calificaciones.append(cal)

    def calcular_promedio(self) -> float:
        suma_ponderada = 0.0
        suma_pesos = 0.0
        for c in self.calificaciones:
            suma_ponderada += c.valor * c.peso
            suma_pesos += c.peso
        
        # Evitar división por cero si no hay calificaciones
        return suma_ponderada / suma_pesos if suma_pesos > 0 else 0.0

class Estudiante:
    """Representa un estudiante y sus materias."""
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.materias = {} # {nombre_materia: objeto_materia}

# --- Uso ---
print("\n--- Sistema de Calificaciones ---")
est = Estudiante("Daniela")

# Materia de Matemáticas
mate = Materia("Matemáticas")
mate.agregar_calificacion(Calificacion(8.0, 0.4)) # Examen 1 (40%)
mate.agregar_calificacion(Calificacion(9.5, 0.6)) # Examen 2 (60%)

est.materias["Matemáticas"] = mate
promedio = est.materias["Matemáticas"].calcular_promedio()

print(f"Promedio de {est.nombre} en Matemáticas: {promedio:.2f}")