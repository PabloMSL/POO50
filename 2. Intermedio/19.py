class ElementoSistema:
    """Clase base para cualquier elemento del sistema de archivos."""
    def __init__(self, nombre: str):
        self.nombre = nombre

    def obtener_nombre(self):
        return self.nombre

class Archivo(ElementoSistema):
    """Representa un archivo individual."""
    def __init__(self, nombre: str, tamano: int):
        super().__init__(nombre)
        self.tamano = tamano

    def describir(self):
        print(f"  [Archivo] {self.nombre} ({self.tamano} KB)")

class Carpeta(ElementoSistema):
    """
    Representa una carpeta que puede contener otros ElementosSistema.
    Aplica el patrón Compositor.
    """
    def __init__(self, nombre: str):
        super().__init__(nombre)
        self.contenido = []

    def agregar_elemento(self, elemento: ElementoSistema):
        self.contenido.append(elemento)

    def describir(self):
        print(f"[CARPETA] {self.nombre}:")
        for elemento in self.contenido:
            elemento.describir()

# --- Uso ---
doc = Archivo("documento.txt", 100)
img = Archivo("foto.jpg", 500)
sub_carpeta = Carpeta("Recursos")
sub_carpeta.agregar_elemento(Archivo("data.csv", 200))

carpeta_principal = Carpeta("ProyectoX")
carpeta_principal.agregar_elemento(doc)
carpeta_principal.agregar_elemento(img)
carpeta_principal.agregar_elemento(sub_carpeta)

print("\n--- Sistema de Archivos ---")
carpeta_principal.describir()