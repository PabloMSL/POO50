class Circulo:
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return 3.1416 * (self.radio ** 2)

    def perimetro(self):
        return 2 * 3.1416 * self.radio
    def comparar_area(self, otro_circulo):
        if self.area() > otro_circulo.area():
            return "El primer círculo tiene un área mayor."
        elif self.area() < otro_circulo.area():
            return "El segundo círculo tiene un área mayor."
        else:
            return "Ambos círculos tienen la misma área."
circulo1 = Circulo(5)
print("Área del círculo 1:", circulo1.area())
print("Perímetro del círculo 1:", circulo1.perimetro())
circulo2 = Circulo(3)
print("Área del círculo 2:", circulo2.area())
print("Perímetro del círculo 2:", circulo2.perimetro())
print(circulo1.comparar_area(circulo2))