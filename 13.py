class temperatura:
    def __init__ (self, celsius):
        self.celsius = celsius
    def a_kelvin (self):
        return self.valor + 273.15
    def a_fahrenheit (self):
        return (self.valor * 9/5) + 32
    def a_celsius (self, fahrenheit):
        return (fahrenheit - 32) * 5/9
temp = temperatura(25)
print("Temperatura en Kelvin:", temp.a_kelvin())
print("Temperatura en Fahrenheit:", temp.a_fahrenheit())
print("Temperatura en Celsius desde Fahrenheit 77:", temp.a_celsius(77))