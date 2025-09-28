class Empleado:
    """Representa a un miembro del equipo."""
    def __init__(self, nombre: str):
        self.nombre = nombre

class Tarea:
    """Una actividad específica con estado y asignación."""
    def __init__(self, descripcion: str, fecha_limite: str):
        self.descripcion = descripcion
        self.fecha_limite = fecha_limite
        self.asignado_a: Empleado | None = None
        self.estado = "Pendiente"

    def asignar(self, empleado: Empleado):
        self.asignado_a = empleado
        self.estado = "En Progreso"
        print(f"📝 Tarea '{self.descripcion}' asignada a {empleado.nombre}.")

class Proyecto:
    """El contenedor principal de tareas y equipo."""
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.tareas = []
        self.equipo = []

    def agregar_tarea(self, tarea: Tarea):
        self.tareas.append(tarea)

    def agregar_miembro(self, empleado: Empleado):
        self.equipo.append(empleado)

    def cronograma(self):
        print(f"\n--- Cronograma de Proyecto '{self.nombre}' ---")
        for t in self.tareas:
            asignado = t.asignado_a.nombre if t.asignado_a else "Sin Asignar"
            print(f"[{t.estado}] {t.descripcion} (Límite: {t.fecha_limite}) -> {asignado}")

# --- Uso ---
print("\n--- Gestión de Proyectos ---")
p = Proyecto("Migración a la Nube")

e1 = Empleado("David")
e2 = Empleado("Elisa")
p.agregar_miembro(e1)
p.agregar_miembro(e2)

t1 = Tarea("Definir Arquitectura", "2025-12-01")
t2 = Tarea("Crear Cuentas AWS", "2025-11-15")
p.agregar_tarea(t1)
p.agregar_tarea(t2)

t1.asignar(e1)
p.cronograma()