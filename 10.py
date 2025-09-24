class Contacto:
    def __init__(self, nombre, telefono, email):
        self.nombre = nombre
        self.telefono = telefono
        self.email = email
    def __str__(self):
        return f"Nombre: {self.nombre}, Teléfono: {self.telefono}, Email: {self.email}"
    
class Agenda(Contacto):
    def __init__(self):
        self.contactos = []
    def agregar_contacto(self, contacto):
        self.contactos.append(contacto)
    def mostrar_contactos(self):
        for contacto in self.contactos:
            print(contacto)
    def buscar_contacto(self, nombre):
        for contacto in self.contactos:
            if contacto.nombre == nombre:
                return contacto
        return "Contacto no encontrado"
    def eliminar_contacto(self, nombre):
        for contacto in self.contactos:
            if contacto.nombre == nombre:
                self.contactos.remove(contacto)
                return f"Contacto {nombre} eliminado"
        return "Contacto no encontrado"
agenda = Agenda()
while True:
    print("\nMenú de la Agenda")
    print("1. Agregar contacto")
    print("2. Mostrar contactos")
    print("3. Buscar contacto")
    print("4. Eliminar contacto")
    print("5. Salir")
    opcion = input("Seleccione una opción: ")
    
    if opcion == "1":
        nombre = input("Nombre: ")
        telefono = input("Teléfono: ")
        email = input("Email: ")
        nuevo_contacto = Contacto(nombre, telefono, email)
        agenda.agregar_contacto(nuevo_contacto)
        print("Contacto agregado.")
    
    elif opcion == "2":
        print("\nContactos en la agenda:")
        agenda.mostrar_contactos()
    
    elif opcion == "3":
        nombre = input("Ingrese el nombre del contacto a buscar: ")
        resultado = agenda.buscar_contacto(nombre)
        print(resultado)
    
    elif opcion == "4":
        nombre = input("Ingrese el nombre del contacto a eliminar: ")
        resultado = agenda.eliminar_contacto(nombre)
        print(resultado)
    
    elif opcion == "5":
        print("Saliendo de la agenda.")
        break
    
    else:
        print("Opción no válida. Intente de nuevo.")