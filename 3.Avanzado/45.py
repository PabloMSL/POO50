class Tratamiento:
    """Un procedimiento o medicación aplicada al paciente."""
    def __init__(self, nombre: str, fecha: str):
        self.nombre = nombre
        self.fecha = fecha

class Departamento:
    """Un área funcional dentro del hospital."""
    def __init__(self, nombre: str):
        self.nombre = nombre

class Doctor:
    """Un médico adscrito a un departamento."""
    def __init__(self, nombre: str, departamento: Departamento):
        self.nombre = nombre
        self.departamento = departamento

class Paciente:
    """Un paciente con un historial de tratamientos."""
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.historial = []

    def registrar_tratamiento(self, tratamiento: Tratamiento, doctor: Doctor):
        self.historial.append({
            "tratamiento": tratamiento.nombre,
            "fecha": tratamiento.fecha,
            "doctor": doctor.nombre
        })
        print(f"🩺 Tratamiento '{tratamiento.nombre}' registrado para {self.nombre}.")

# --- Uso ---
print("\n--- Gestión Hospitalaria ---")
cardio = Departamento("Cardiología")
dr = Doctor("Dr. Smith", cardio)
pac = Paciente("Julio Pérez")

t1 = Tratamiento("Consulta General", "2025-08-10")
t2 = Tratamiento("Ecocardiograma", "2025-08-15")

pac.registrar_tratamiento(t1, dr)
pac.registrar_tratamiento(t2, dr)

print(f"\nHistorial de {pac.nombre}:")
for reg in pac.historial:
    print(f" - {reg['fecha']}: {reg['tratamiento']} por Dr. {reg['doctor']}")