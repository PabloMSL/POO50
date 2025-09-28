class Reloj:
    def __init__(self, Horas, Minutos, Segundos):
        self.Horas = Horas
        self.Minutos = Minutos
        self.Segundos = Segundos
    def mostrar_hora(self):
        return f"{self.Horas}:{self.Minutos}:{self.Segundos}"
    def avanzar_tiempo(self, segundos):
        self.Segundos += segundos
        if self.Segundos >= 60:
            self.Minutos += self.Segundos // 60
            self.Segundos = self.Segundos % 60
        if self.Minutos >= 60:
            self.Horas += self.Minutos // 60
            self.Minutos = self.Minutos % 60
        if self.Horas >= 24:
            self.Horas = self.Horas % 24
    def mostrar_24h(self):
        return f"{self.Horas:02}:{self.Minutos:02}:{self.Segundos:02}"
    def mostrar_12h(self):
        periodo = "AM"
        horas_12 = self.Horas
        if self.Horas >= 12:
            periodo = "PM"
            if self.Horas > 12:
                horas_12 = self.Horas - 12
        if horas_12 == 0:
            horas_12 = 12
        return f"{horas_12:02}:{self.Minutos:02}:{self.Segundos:02} {periodo}"
reloj1 = Reloj(23, 59, 50)
print("Hora inicial:", reloj1.mostrar_hora())
reloj1.avanzar_tiempo(20)
print("Hora después de avanzar 20 segundos:", reloj1.mostrar_24h())
print("Hora en formato 12 horas:", reloj1.mostrar_12h())
reloj2 = Reloj(10, 30, 45)
print("Hora inicial:", reloj2.mostrar_hora())
reloj2.avanzar_tiempo(5000)
print("Hora después de avanzar 5000 segundos:", reloj2.mostrar_24h())
print("Hora en formato 12 horas:", reloj2.mostrar_12h())
