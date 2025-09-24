class ListaTareas:
    def __init__(self):
        self.tareas = []

    def agregar_tarea(self, tarea):
        self.tareas.append(tarea)
        print(f'Tarea "{tarea}" agregada.')

    def mostrar_tareas(self):
        if not self.tareas:
            print("No hay tareas en la lista.")
        else:
            print("Tareas:")
            for idx, tarea in enumerate(self.tareas, start=1):
                print(f"{idx}. {tarea}")

    def eliminar_tarea(self, indice):
        if 0 <= indice < len(self.tareas):
            tarea_eliminada = self.tareas.pop(indice)
            print(f'Tarea "{tarea_eliminada}" eliminada.')
        else:
            print("Índice inválido.")
    def marcar_como_completada(self, indice):
        if 0 <= indice < len(self.tareas):
            tarea_completada = self.tareas[indice]
            self.tareas[indice] = f"{tarea_completada} (completada)"
            print(f'Tarea "{tarea_completada}" marcada como completada.')
        else:
            print("Índice inválido.")
lista = ListaTareas()
lista.agregar_tarea("Comprar leche")
lista.agregar_tarea("Estudiar para el examen")
lista.agregar_tarea("Llamar a mamá")
lista.agregar_tarea("Hacer ejercicio")
lista.mostrar_tareas()
lista.marcar_como_completada(0)
lista.mostrar_tareas()
lista.eliminar_tarea(1)
lista.mostrar_tareas()
lista.eliminar_tarea(5)  # Índice inválido