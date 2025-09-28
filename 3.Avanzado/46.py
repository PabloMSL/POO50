class Propuesta:
    """Oferta para realizar un proyecto con un costo."""
    def __init__(self, freelancer: 'Freelancer', costo: float):
        self.freelancer = freelancer
        self.costo = costo

class Proyecto:
    """Trabajo ofrecido por un cliente."""
    def __init__(self, titulo: str, cliente: 'Cliente'):
        self.titulo = titulo
        self.cliente = cliente
        self.propuestas = []
        self.estado = "Abierto"

class Freelancer:
    """Ofrece servicios y tiene una calificación."""
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.calificaciones = [] # lista de ints (1-5)

    def calcular_rating(self) -> float:
        if not self.calificaciones: return 0.0
        return sum(self.calificaciones) / len(self.calificaciones)
        
    def recibir_calificacion(self, score: int):
        self.calificaciones.append(score)

class Cliente:
    """Publica proyectos y contrata."""
    def __init__(self, nombre: str):
        self.nombre = nombre

# --- Uso ---
print("\n--- Plataforma de Freelancing ---")
c = Cliente("Empresa X")
f1 = Freelancer("María")
f2 = Freelancer("Pedro")
p = Proyecto("Diseño Web", c)

# Proceso
p.propuestas.append(Propuesta(f1, 500.00))
p.propuestas.append(Propuesta(f2, 450.00))
print(f"{len(p.propuestas)} propuestas recibidas para '{p.titulo}'.")

f1.recibir_calificacion(5)
f1.recibir_calificacion(4)
print(f"Rating de {f1.nombre}: {f1.calcular_rating():.1f} estrellas.")