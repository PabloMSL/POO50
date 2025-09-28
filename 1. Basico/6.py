class Rectangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura

    def perimetro(self):
        return 2 * (self.base + self.altura)
    
    def es_cuadrado(self):
        return self.base == self.altura
rect1 = Rectangulo(4, 5)
print("Área del rectángulo:", rect1.area())
print("Perímetro del rectángulo:", rect1.perimetro())
print("¿Es un cuadrado?", rect1.es_cuadrado())
rect2 = Rectangulo(6, 6)
print("Área del rectángulo:", rect2.area())
print("Perímetro del rectángulo:", rect2.perimetro())
print("¿Es un cuadrado?", rect2.es_cuadrado())