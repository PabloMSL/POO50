class Libro:
    def __init__(self, titulo, autor, isbn, estado):
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.estado = estado  # "disponible" o "prestado"
    def prestar(self):
        if self.estado == "disponible":
            self.estado = "prestado"
            return f"El libro '{self.titulo}' ha sido prestado."
        else:
            return f"El libro '{self.titulo}' no está disponible para préstamo."
    def devolver(self):
        if self.estado == "prestado":
            self.estado = "disponible"
            return f"El libro '{self.titulo}' ha sido devuelto."
        else:
            return f"El libro '{self.titulo}' no estaba prestado."
libro1 = Libro("1984", "George Orwell", "1234567890", "disponible")
libro2 = Libro("Cien Años de Soledad", "Gabriel García Márquez", "0987654321", "prestado")
print(libro1.prestar())
print(libro1.devolver())
print(libro2.prestar())
print(libro2.devolver())