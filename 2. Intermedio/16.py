class Vehiculo:
    """
    Clase base que representa cualquier vehículo.
    Contiene características comunes a todos los vehículos.
    """
    def __init__(self, color: str, ruedas: int):
        """
        Inicializa un vehículo.
        :param color: El color del vehículo.
        :param ruedas: El número de ruedas del vehículo.
        """
        self.color = color
        self.ruedas = ruedas

    def describir(self):
        """
        Muestra una descripción básica del vehículo.
        """
        print(f"Soy un vehículo de color {self.color} y tengo {self.ruedas} ruedas.")
        
    def arrancar(self):
        """
        Método común para iniciar el movimiento.
        """
        print("El vehículo ha arrancado su movimiento.")


# ----------------------------------------------------------------------
# CLASES HIJAS (Heredan de Vehiculo)
# ----------------------------------------------------------------------

class Carro(Vehiculo):
    """
    Representa un carro (automóvil).
    Añade la característica específica de puertas.
    """
    def __init__(self, color: str, puertas: int):
        # Llama al constructor de la clase base (Vehiculo)
        super().__init__(color, ruedas=4)
        self.puertas = puertas
        
    def describir(self):
        """Sobrescribe la descripción para añadir información específica."""
        print(f"Soy un **Carro** {self.color} con {self.ruedas} ruedas y {self.puertas} puertas.")
        
    def tocar_bocina(self):
        print("¡BEEP BEEP! (Carro)")


class Motocicleta(Vehiculo):
    """
    Representa una motocicleta.
    Añade la característica específica del tipo de motor.
    """
    def __init__(self, color: str, tipo_motor: str):
        # Llama al constructor de la clase base (Vehiculo)
        super().__init__(color, ruedas=2)
        self.tipo_motor = tipo_motor
        
    def describir(self):
        """Sobrescribe la descripción para añadir información específica."""
        print(f"Soy una **Motocicleta** {self.color} con {self.ruedas} ruedas y motor {self.tipo_motor}.")
        
    def hacer_caballito(self):
        print("La motocicleta está haciendo un caballito (wheelie).")


class Bicicleta(Vehiculo):
    """
    Representa una bicicleta (no motorizada).
    Añade la característica específica del tipo de bicicleta.
    """
    def __init__(self, color: str, tipo_bici: str):
        # Llama al constructor de la clase base (Vehiculo)
        super().__init__(color, ruedas=2)
        self.tipo_bici = tipo_bici
        
    def describir(self):
        """Sobrescribe la descripción para añadir información específica."""
        print(f"Soy una **Bicicleta** {self.color} {self.tipo_bici} y no tengo motor.")
        
    def sonar_campana(self):
        print("¡Ring Ring! (Bicicleta)")


# --- Ejemplo de Uso (Demostrando Herencia y Polimorfismo) ---
print("--- Creación de Objetos ---")

mi_carro = Carro(color="Rojo", puertas=5)
mi_moto = Motocicleta(color="Negra", tipo_motor="4 Tiempos")
mi_bici = Bicicleta(color="Azul", tipo_bici="Montaña")

print("\n--- Descripción de los Vehículos ---")
mi_carro.describir()
mi_moto.describir()
mi_bici.describir()

print("\n--- Demostración de Herencia y Métodos Específicos ---")

# Herencia: Todos tienen el método 'arrancar()' de la clase base
print("Todos pueden 'arrancar':")
mi_carro.arrancar()
mi_moto.arrancar()

# Métodos específicos: Solo la Bicicleta tiene 'sonar_campana()'
print("\nAcciones específicas:")
mi_carro.tocar_bocina()
mi_moto.hacer_caballito()
mi_bici.sonar_campana()