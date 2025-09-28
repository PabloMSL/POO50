class Paciente:
    """Representa un paciente con un historial médico básico."""
    def __init__(self, nombre: str, historial: list = None):
        self.nombre = nombre
        self.historial = historial if historial is not None else []

    def agregar_nota(self, nota: str):
        self.historial.append(nota)

class Doctor:
    """Representa a un médico con su especialidad."""
    def __init__(self, nombre: str, especialidad: str):
        self.nombre = nombre
        self.especialidad = especialidad

class Cita:
    """Programa una cita entre un doctor y un paciente en una fecha."""
    def __init__(self, paciente: Paciente, doctor: Doctor, fecha: str):
        self.paciente = paciente
        self.doctor = doctor
        self.fecha = fecha
        
    def generar_reporte(self, diagnostico: str):
        nota = f"[{self.fecha} - Dr. {self.doctor.nombre}]: {diagnostico}"
        self.paciente.agregar_nota(nota)
        print(f"📝 Nota agregada al historial de {self.paciente.nombre}.")

# --- Uso ---
print("\n--- Clínica Médica ---")
p = Paciente("Eva")
d = Doctor("Dr. Ramírez", "Cardiología")

cita1 = Cita(p, d, "2025-11-01")

cita1.generar_reporte("Presión arterial alta, requiere seguimiento.")
p.agregar_nota("Medicación recetada: Lisinopril.")

print(f"\nHistorial de {p.nombre}:")
for nota in p.historial:
    print(f"- {nota}")