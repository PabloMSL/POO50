class Estudiante:
    def __init__(self, nombre, edad, nota1, nota2, nota3, nota4):
        self.nombre = nombre
        self.edad = edad
        self.notas = [nota1, nota2, nota3, nota4]
    def calcular_promedio(self):
        return sum(self.notas) / len(self.notas)
juan = Estudiante("Juan", 20, 85, 90, 78, 92)
maria = Estudiante("Maria", 22, 88, 76, 95, 89)
print("Estudiantes:")
print(f"{juan.nombre} tiene un promedio de: {juan.calcular_promedio()}")
print(f"{maria.nombre} tiene un promedio de: {maria.calcular_promedio()}")