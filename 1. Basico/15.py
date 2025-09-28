class Semaforo:
    """
    Clase simplificada para gestionar los estados de un semáforo de tráfico.
    Se enfoca solo en la secuencia de cambio de estados.
    """
    
    # Definimos los estados posibles
    ROJO = "Rojo"
    AMARILLO = "Amarillo"
    VERDE = "Verde"
    
    def __init__(self):
        """
        Inicializa el semáforo, comenzando por convención en Rojo.
        """
        # El estado inicial siempre es Rojo
        self.estado_actual = self.ROJO
        print(f"Semáforo inicializado en: {self.estado_actual}")

    def cambiar_estado(self) -> str:
        """
        Cambia el semáforo al siguiente estado en el ciclo:
        ROJO -> VERDE -> AMARILLO -> ROJO
        
        :return: El nuevo estado del semáforo.
        """
        
        if self.estado_actual == self.ROJO:
            # Si está en Rojo, pasa a Verde
            self.estado_actual = self.VERDE
            
        elif self.estado_actual == self.VERDE:
            # Si está en Verde, pasa a Amarillo
            self.estado_actual = self.AMARILLO
            
        elif self.estado_actual == self.AMARILLO:
            # Si está en Amarillo, vuelve a Rojo
            self.estado_actual = self.ROJO
            
        # Devolvemos y mostramos el nuevo estado
        print(f"Estado cambiado a: {self.estado_actual}")
        return self.estado_actual

# --- Ejemplo de Uso Simple ---
print("\n--- Secuencia de Cambios ---")
mi_semaforo = Semaforo()

print("\nCiclo 1:")
mi_semaforo.cambiar_estado()  # Rojo -> **Verde**
mi_semaforo.cambiar_estado()  # Verde -> **Amarillo**
mi_semaforo.cambiar_estado()  # Amarillo -> **Rojo**

print("\nCiclo 2:")
mi_semaforo.cambiar_estado()  # Rojo -> **Verde**
mi_semaforo.cambiar_estado()  # Verde -> **Amarillo**