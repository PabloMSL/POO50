class Estudiante:
    """Representa un estudiante con su nivel de progreso."""
    def __init__(self, nombre: str, instrumento: str):
        self.nombre = nombre
        self.instrumento = instrumento
        self.progreso = "Principiante"
        
class Profesor:
    """Representa a un profesor de música."""
    def __init__(self, nombre: str, especialidad: str):
        self.nombre = nombre
        self.especialidad = especialidad

class Clase:
    """Define una clase programada con un profesor, estudiante y horario."""
    def __init__(self, estudiante: Estudiante, profesor: Profesor, horario: str):
        self.estudiante = estudiante
        self.profesor = profesor
        self.horario = horario

    def marcar_progreso(self, nuevo_nivel: str):
        self.estudiante.progreso = nuevo_nivel
        print(f"🔔 Progreso de {self.estudiante.nombre} actualizado a: {nuevo_nivel}")

# --- Uso ---
print("\n--- Escuela de Música ---")
e = Estudiante("Fabián", "Guitarra")
p = Profesor("Maestro Sol", "Cuerdas")

clase_f = Clase(e, p, "Lunes 16:00")

print(f"{e.nombre} toma clase de {e.instrumento} con {p.nombre} ({p.especialidad}) el {clase_f.horario}.")
clase_f.marcar_progreso("Intermedio")