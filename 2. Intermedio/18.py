from abc import ABC, abstractmethod
class Forma(ABC):
    def __init__(self, nombre: str):
        self.nombre = nombre
        
    @abstractmethod
    def calcular_area(self) -> float:
        pass
    @abstractmethod
    def calcular_perimetro(self) -> float:
        pass       
    def describir(self):
        print(f"Soy una Forma Geométrica: {self.nombre}")
class Poligono(Forma):
    """
    Clase intermedia abstracta para formas con lados rectos (Polígonos).
    Hereda de Forma.
    """
    def __init__(self, nombre: str, lados: list[float]):
        super().__init__(nombre)
        # Los lados se almacenan como una lista de longitudes
        self.lados = lados
        
    def calcular_perimetro(self) -> float:
        """
        Implementación común del perímetro para cualquier polígono:
        La suma de todos sus lados.
        """
        return sum(self.lados)
class Triangulo(Poligono):
    """
    Representa un Triángulo. Hereda de Poligono.
    Se calcula el área simple (base * altura / 2).
    """
    def __init__(self, base: float, altura: float, lado2: float, lado3: float):
        # Lados es una lista [base, lado2, lado3]
        super().__init__("Triángulo", lados=[base, lado2, lado3])
        self.base = base
        self.altura = altura

    def calcular_area(self) -> float:
        """Cálculo del área del triángulo."""
        return (self.base * self.altura) / 2
class Cuadrado(Poligono):
    """
    Representa un Cuadrado. Hereda de Poligono.
    """
    def __init__(self, lado: float):
        # Un cuadrado tiene 4 lados iguales
        super().__init__("Cuadrado", lados=[lado, lado, lado, lado])
        self.lado = lado

    def calcular_area(self) -> float:
        """Cálculo del área del cuadrado (lado * lado)."""
        return self.lado ** 2
        
    # calcular_perimetro se hereda ya implementado de Poligono (suma de lados)


class Pentagono(Poligono):
    """
    Representa un Pentágono regular (lados iguales). Hereda de Poligono.
    Usa una aproximación simple para el área.
    """
    def __init__(self, lado: float, apotema: float):
        # Un pentágono tiene 5 lados iguales
        super().__init__("Pentágono Regular", lados=[lado] * 5)
        self.lado = lado
        self.apotema = apotema

    def calcular_area(self) -> float:
        """Cálculo del área de un polígono regular: (Perímetro * Apotema) / 2."""
        perimetro = self.calcular_perimetro()
        return (perimetro * self.apotema) / 2


# --- Ejemplo de Uso (Demostración de la Jerarquía) ---
print("--- Creando Formas Geométricas ---")

# Triángulo: lados 3, 4, 5. Base 4, Altura 3.
t = Triangulo(base=4, altura=3, lado2=3, lado3=5)
# Cuadrado: lado 6
c = Cuadrado(lado=6)
# Pentágono: lado 5, apotema 3.44
p = Pentagono(lado=5, apotema=3.44)

print("\n--- Resultados (Polimorfismo) ---")

# Una lista de Formas/Polígonos
formas = [t, c, p]

for forma in formas:
    print("-" * 35)
    forma.describir()
    
    # Se llama al mismo método, pero la lógica es específica para cada forma
    area = forma.calcular_area()
    perimetro = forma.calcular_perimetro()
    
    print(f"Área: {area:.2f}")
    print(f"Perímetro: {perimetro:.2f}")

print("-" * 35)