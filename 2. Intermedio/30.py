class Habilidad:
    """Representa una habilidad o ataque."""
    def __init__(self, nombre: str, dano: int):
        self.nombre = nombre
        self.dano = dano

class Item:
    """Representa un objeto que otorga un beneficio."""
    def __init__(self, nombre: str, exp_boost: int):
        self.nombre = nombre
        self.exp_boost = exp_boost

class Personaje:
    """Representa un personaje jugable o enemigo."""
    def __init__(self, nombre: str, vida: int):
        self.nombre = nombre
        self.vida = vida
        self.experiencia = 0
        self.habilidades = []
        self.inventario = []

    def atacar(self, objetivo, habilidad: Habilidad):
        dano_total = habilidad.dano
        objetivo.vida -= dano_total
        print(f"⚔️ {self.nombre} usa {habilidad.nombre} en {objetivo.nombre} y causa {dano_total} daño.")
        
        if objetivo.vida <= 0:
            print(f"{objetivo.nombre} ha sido derrotado.")
            self.ganar_experiencia(50)

    def ganar_experiencia(self, exp_base: int):
        total_exp = exp_base
        for item in self.inventario:
            total_exp += item.exp_boost
        
        self.experiencia += total_exp
        print(f"✨ {self.nombre} gana {total_exp} EXP. Total: {self.experiencia}")

# --- Uso ---
print("\n--- Juego RPG Básico ---")
heroe = Personaje("Guerrero", 100)
enemigo = Personaje("Goblin", 30)

heroe.habilidades.append(Habilidad("Golpe Fuerte", 25))
heroe.inventario.append(Item("Amuleto EXP", 10))

print(f"Vida del Enemigo: {enemigo.vida}")
heroe.atacar(enemigo, heroe.habilidades[0])

# El segundo ataque lo derrota
heroe.atacar(enemigo, heroe.habilidades[0])