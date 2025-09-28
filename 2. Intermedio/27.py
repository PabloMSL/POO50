class Usuario:
    """Representa un usuario con su lista de seguidos."""
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.seguidos = []

    def seguir(self, otro_usuario):
        if otro_usuario not in self.seguidos:
            self.seguidos.append(otro_usuario)
            print(f"{self.nombre} sigue a {otro_usuario.nombre}.")

class Publicacion:
    """Representa una publicación con likes y comentarios."""
    def __init__(self, contenido: str, autor: Usuario):
        self.contenido = contenido
        self.autor = autor
        self.likes = 0
        self.comentarios = []

    def dar_like(self):
        self.likes += 1

    def agregar_comentario(self, comentario: str, autor: Usuario):
        self.comentarios.append({"autor": autor.nombre, "texto": comentario})

    def mostrar(self):
        print(f"\n[POST de {self.autor.nombre}] Likes: {self.likes}")
        print(f" > {self.contenido}")
        if self.comentarios:
            print("  Comentarios:")
            for c in self.comentarios:
                print(f"  - {c['autor']}: {c['texto']}")

# --- Uso ---
print("\n--- Red Social Básica ---")
u1 = Usuario("Laura")
u2 = Usuario("Miguel")

u1.seguir(u2)

post = Publicacion("¡Hola mundo de POO!", u1)
post.dar_like()
post.dar_like()
post.agregar_comentario("Buen post!", u2)

post.mostrar()
u1.mostrar_permisos() # Muestra a quién sigue