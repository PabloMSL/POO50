class Leccion:
    """Unidad de contenido más pequeña."""
    def __init__(self, titulo: str, duracion: int):
        self.titulo = titulo
        self.duracion = duracion

class Modulo:
    """Agrupación de lecciones."""
    def __init__(self, titulo: str):
        self.titulo = titulo
        self.lecciones = []

    def agregar_leccion(self, leccion: Leccion):
        self.lecciones.append(leccion)

class Curso:
    """Colección de módulos."""
    def __init__(self, titulo: str):
        self.titulo = titulo
        self.modulos = []

    def agregar_modulo(self, modulo: Modulo):
        self.modulos.append(modulo)

class Estudiante:
    """Registra el progreso del estudiante en cada curso."""
    def __init__(self, nombre: str):
        self.nombre = nombre
        # {Curso_obj: lecciones_completadas}
        self.progreso = {}

    def completar_leccion(self, curso: Curso, leccion: Leccion):
        lecciones_totales = sum(len(m.lecciones) for m in curso.modulos)
        
        if curso not in self.progreso:
            self.progreso[curso] = 0
            
        self.progreso[curso] += 1
        
        progreso_porcentaje = (self.progreso[curso] / lecciones_totales) * 100
        print(f"🎓 {self.nombre} completó '{leccion.titulo}'. Progreso: {progreso_porcentaje:.0f}%")
        
        if progreso_porcentaje == 100:
            print(f"🎉 ¡{self.nombre} ha obtenido su certificación en {curso.titulo}!")

# --- Uso ---
print("\n--- Plataforma de Cursos Online ---")
curso_poo = Curso("Python POO")
m1 = Modulo("Introducción")
m1.agregar_leccion(Leccion("Clases y Objetos", 15)) # Lección 1
m1.agregar_leccion(Leccion("Herencia", 20))         # Lección 2
curso_poo.agregar_modulo(m1)

est = Estudiante("Juan")

est.completar_leccion(curso_poo, m1.lecciones[0])
est.completar_leccion(curso_poo, m1.lecciones[1]) # Completa el curso