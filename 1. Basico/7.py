class ContadorTexto:
    def __init__(self, texto):
        self.texto = texto
        self.contador = 0

    def contar_palabras(self):
        self.contador = len(self.texto.split())
        return self.contador
    def contar_caracteres(self):
        self.contador = len(self.texto)
        return self.contador
    def contar_vocales(self):
        vocales = 'aeiouAEIOU'
        self.contador = sum(1 for char in self.texto if char in vocales)
        return self.contador
    def contar_consonantes(self):
        vocales = 'aeiouAEIOU'
        self.contador = sum(1 for char in self.texto if char.isalpha() and char not in vocales)
        return self.contador
texto = "Hola, este es un ejemplo de texto para contar palabras, caracteres, vocales y consonantes."
print("Texto de ejemplo:")
print(texto)
contador = ContadorTexto(texto) 
print("Número de palabras:", contador.contar_palabras())
print("Número de caracteres:", contador.contar_caracteres())
print("Número de vocales:", contador.contar_vocales())
print("Número de consonantes:", contador.contar_consonantes())
print("Suma total de conteos:", contador.suma_total())