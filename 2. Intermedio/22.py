class Usuario:
    """Clase base para cualquier usuario del sistema."""
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.permisos = ["ver_perfil"]

    def mostrar_permisos(self):
        print(f"{self.nombre} tiene permisos: {', '.join(self.permisos)}")

class Cliente(Usuario):
    """Usuario básico con acceso limitado."""
    def __init__(self, nombre: str):
        super().__init__(nombre)
        self.permisos.append("comprar")

class Moderador(Usuario):
    """Usuario con capacidad de moderación."""
    def __init__(self, nombre: str):
        super().__init__(nombre)
        self.permisos.extend(["editar_contenido", "eliminar_comentarios"])

class Administrador(Usuario):
    """Usuario con control total del sistema."""
    def __init__(self, nombre: str):
        super().__init__(nombre)
        # El administrador hereda los permisos base y añade el control total
        self.permisos.extend(["gestionar_usuarios", "configurar_sistema"])

# --- Uso ---
u_admin = Administrador("Alice")
u_cliente = Cliente("Bob")
u_mod = Moderador("Charlie")

print("\n--- Sistema de Usuarios y Permisos ---")
u_admin.mostrar_permisos()
u_cliente.mostrar_permisos()
u_mod.mostrar_permisos()