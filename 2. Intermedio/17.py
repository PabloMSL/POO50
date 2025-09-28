from abc import ABC, abstractmethod

class Empleado(ABC):
    """
    Clase base abstracta para cualquier tipo de empleado.
    Define el contrato que deben seguir todas las clases hijas (el método calcular_salario).
    """
    def __init__(self, nombre: str, salario_base: float):
        """
        Inicializa un empleado con nombre y un salario base.
        :param nombre: Nombre del empleado.
        :param salario_base: Salario de referencia (anual, mensual, por hora, etc.).
        """
        self.nombre = nombre
        self.salario_base = salario_base

    @abstractmethod
    def calcular_salario(self) -> float:
        """
        Método abstracto. Debe ser implementado por las clases hijas.
        Calcula el salario total según el tipo de empleado.
        """
        pass

    def describir(self):
        """Muestra la información básica del empleado."""
        print(f"Empleado: {self.nombre}")


# ----------------------------------------------------------------------
# CLASES HIJAS (Implementan el polimorfismo)
# ----------------------------------------------------------------------

class EmpleadoTiempoCompleto(Empleado):
    """
    Empleado que trabaja a tiempo completo.
    El salario se calcula como el salario base más una bonificación.
    """
    def __init__(self, nombre: str, salario_anual: float, bonificacion: float):
        super().__init__(nombre, salario_base=salario_anual)
        self.bonificacion = bonificacion

    def calcular_salario(self) -> float:
        """
        Cálculo: Salario Anual + Bonificación.
        """
        salario_total = self.salario_base + self.bonificacion
        return salario_total

    def describir(self):
        super().describir()
        print(f"Tipo: Tiempo Completo | Bonificación: ${self.bonificacion:.2f}")


class EmpleadoMedioTiempo(Empleado):
    """
    Empleado que trabaja a medio tiempo.
    El salario se calcula por horas trabajadas.
    """
    def __init__(self, nombre: str, tarifa_por_hora: float, horas_trabajadas: int):
        super().__init__(nombre, salario_base=tarifa_por_hora)
        self.horas_trabajadas = horas_trabajadas

    def calcular_salario(self) -> float:
        """
        Cálculo: Tarifa por Hora * Horas Trabajadas.
        """
        salario_total = self.salario_base * self.horas_trabajadas
        return salario_total

    def describir(self):
        super().describir()
        print(f"Tipo: Medio Tiempo | Horas Trabajadas: {self.horas_trabajadas}")


# --- Ejemplo de Uso (Demostrando Polimorfismo) ---
print("--- Creación de Empleados ---")

empleado_tc = EmpleadoTiempoCompleto(
    nombre="Ana Torres",
    salario_anual=50000.00,
    bonificacion=3000.00
)

empleado_mt = EmpleadoMedioTiempo(
    nombre="Carlos Ruiz",
    tarifa_por_hora=15.00,
    horas_trabajadas=80
)

print("\n--- Describiendo y Calculando Salarios ---")

# Lista de empleados, todos tratados como el tipo base (Empleado)
personal = [empleado_tc, empleado_mt]

for emp in personal:
    print("-" * 30)
    emp.describir()
    # POLIMORFISMO: Se llama al mismo método, pero cada clase ejecuta su propia lógica
    salario = emp.calcular_salario()
    print(f"Salario Calculado: ${salario:.2f}")

print("-" * 30)