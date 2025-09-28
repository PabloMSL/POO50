class Candidato:
    """Representa a un candidato en la elección."""
    def __init__(self, nombre: str):
        self.nombre = nombre

class Votante:
    """Representa un votante con su estado de votación."""
    def __init__(self, id_unico: int):
        self.id_unico = id_unico
        self.ha_votado = False

class Eleccion:
    """Gestiona los candidatos, los votantes y el conteo de votos."""
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.candidatos = {} # {nombre_candidato: objeto_candidato}
        self.conteo_votos = {} # {nombre_candidato: contador}

    def agregar_candidato(self, candidato: Candidato):
        self.candidatos[candidato.nombre] = candidato
        self.conteo_votos[candidato.nombre] = 0

    def votar(self, votante: Votante, nombre_candidato: str):
        if votante.ha_votado:
            print(f"❌ Votante {votante.id_unico} ya ha votado.")
            return

        if nombre_candidato in self.conteo_votos:
            self.conteo_votos[nombre_candidato] += 1
            votante.ha_votado = True
            print(f"✅ Voto de {votante.id_unico} registrado para {nombre_candidato}.")
        else:
            print(f"❌ Candidato '{nombre_candidato}' no encontrado.")

    def mostrar_resultados(self):
        print(f"\n--- Resultados de Elección: {self.nombre} ---")
        for candidato, votos in self.conteo_votos.items():
            print(f"{candidato}: {votos} votos")

# --- Uso ---
print("\n--- Sistema de Votación ---")
eleccion_clase = Eleccion("Presidente de la Clase")

c_rojo = Candidato("Rojo")
c_azul = Candidato("Azul")
eleccion_clase.agregar_candidato(c_rojo)
eleccion_clase.agregar_candidato(c_azul)

v1 = Votante(101)
v2 = Votante(102)

eleccion_clase.votar(v1, "Rojo")
eleccion_clase.votar(v2, "Rojo")
eleccion_clase.votar(v1, "Azul") # Voto duplicado (fallará)

eleccion_clase.mostrar_resultados()