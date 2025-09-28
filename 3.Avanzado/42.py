class Contenido:
    """Elemento que se puede reproducir (película, serie, documental)."""
    def __init__(self, titulo: str, tipo: str):
        self.titulo = titulo
        self.tipo = tipo
        self.reproducciones = 0

class Playlist:
    """Colección personalizada de contenido."""
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.contenidos = []

class Suscripcion:
    """Define el tipo de acceso."""
    def __init__(self, nivel: str):
        self.nivel = nivel # "Basico", "Premium"

class Usuario:
    """Usuario de la plataforma con su suscripción y lista de reproducción."""
    def __init__(self, nombre: str, suscripcion: Suscripcion):
        self.nombre = nombre
        self.suscripcion = suscripcion
        self.historial = []

    def ver_contenido(self, contenido: Contenido):
        contenido.reproducciones += 1
        self.historial.append(contenido.titulo)
        print(f"📺 {self.nombre} (Nivel {self.suscripcion.nivel}) viendo: {contenido.titulo}")

# --- Uso ---
print("\n--- Plataforma de Streaming ---")
cont1 = Contenido("Documental POO", "Documental")
s = Suscripcion("Premium")
u = Usuario("Ricardo", s)

p_favoritos = Playlist("Mis Favoritos")
p_favoritos.contenidos.append(cont1)

u.ver_contenido(cont1)
print(f"Estadística: '{cont1.titulo}' tiene {cont1.reproducciones} reprod.")
print(f"Historial de {u.nombre}: {u.historial}")