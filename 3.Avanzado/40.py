class Usuario:
    """Usuario básico con sistema de amistad y privacidad."""
    def __init__(self, nombre: str, privado: bool = False):
        self.nombre = nombre
        self.es_privado = privado
        self.amigos = []

    def puede_ver(self, otro_usuario):
        return not self.es_privado or otro_usuario in self.amigos

class Notificacion:
    """Un mensaje para un usuario."""
    def __init__(self, texto: str):
        self.texto = texto

class Grupo:
    """Un espacio social con miembros."""
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.miembros = []

    def agregar_miembro(self, usuario: Usuario):
        self.miembros.append(usuario)
        print(f"📣 {usuario.nombre} se unió al grupo '{self.nombre}'.")

class Mensaje:
    """Un mensaje directo entre usuarios."""
    def __init__(self, emisor: Usuario, receptor: Usuario, texto: str):
        self.emisor = emisor
        self.receptor = receptor
        self.texto = texto

    def enviar(self):
        # Lógica de privacidad simple
        if self.receptor.puede_ver(self.emisor):
            print(f"✉️ MENSAJE de {self.emisor.nombre} a {self.receptor.nombre}: '{self.texto}'")
            return True
        else:
            print(f"🚫 Mensaje bloqueado. {self.receptor.nombre} es privado y no son amigos.")
            return False

# --- Uso ---
print("\n--- Red Social Avanzada ---")
u_publico = Usuario("Gala")
u_privado = Usuario("Hugo", privado=True)

g = Grupo("Desarrolladores POO")
g.agregar_miembro(u_publico)

# Intento de mensaje directo sin ser amigo
m1 = Mensaje(u_publico, u_privado, "¿Me aceptas?")
m1.enviar()

# Hacerse amigo y reintentar
u_privado.amigos.append(u_publico)
m2 = Mensaje(u_publico, u_privado, "Ahora somos amigos, ¿me ves?")
m2.enviar()

notif = Notificacion("Tienes un nuevo mensaje!")
print(f"🔔 Notificación para Gala: {notif.texto}")