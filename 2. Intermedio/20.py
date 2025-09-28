from abc import ABC, abstractmethod

class Instrumento(ABC):
    """Clase base abstracta para cualquier instrumento musical."""
    def __init__(self, nombre: str):
        self.nombre = nombre

    @abstractmethod
    def tocar(self):
        """Método abstracto para producir sonido."""
        pass

class Guitarra(Instrumento):
    """Instrumento de cuerda."""
    def __init__(self, tipo: str):
        super().__init__("Guitarra")
        self.tipo = tipo
        
    def tocar(self):
        print(f"🎸 La Guitarra {self.tipo} está sonando un 'riff'.")

class Piano(Instrumento):
    """Instrumento de teclado."""
    def tocar(self):
        print("🎹 El Piano está tocando un 'arpegio' melódico.")

class Bateria(Instrumento):
    """Instrumento de percusión."""
    def tocar(self):
        print("🥁 La Batería está golpeando un 'ritmo de rock'.")

# --- Uso ---
banda = [Guitarra("Eléctrica"), Piano(), Bateria()]

print("\n--- Concierto de Instrumentos ---")
for inst in banda:
    inst.tocar() # Polimorfismo: cada objeto ejecuta su propia versión de tocar()