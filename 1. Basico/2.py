class calculadora:
    def __init__(self, numero1, numero2):
        self.numero1 = numero1
        self.numero2 = numero2

    def sumar(self):
        return self.numero1 + self.numero2

    def restar(self):
        return self.numero1 - self.numero2

    def multiplicar(self):
        return self.numero1 * self.numero2

    def dividir(self):
        if self.numero2 != 0:
            return self.numero1 / self.numero2
        else:
            return "Error: División por cero no permitida"
par1 = calculadora(10, 5)
print("Suma:", par1.sumar())
print("Resta:", par1.restar())
print("Multiplicación:", par1.multiplicar())
print("División:", par1.dividir())
par2 = calculadora(20, 0)
print("Suma:", par2.sumar())
print("Resta:", par2.restar())
print("Multiplicación:", par2.multiplicar())
print("División:", par2.dividir())
