class mascota:
    def __init__(self, nombre, edad, especie):
        self.nombre = nombre
        self.edad = edad
        self.especie = especie
    def presentarse(self):
        print(f"Hola, mi nombre es {self.nombre}, tengo {self.edad} años y soy un(a) {self.especie}.")
loro = mascota("Loro", 3, "Ave")
gato = mascota("Gato", 2, "Felino")
hamster = mascota("Hamster", 1, "Roedor")
loro.presentarse()
gato.presentarse()
hamster.presentarse()