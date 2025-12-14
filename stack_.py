class EditorTexto:
    def __init__(self):
        # En Python, una lista común [] actúa como Pila
        self.historial_cambios = []

    def escribir(self, texto):
        self.historial_cambios.append(texto)
        print(f"Escribiendo: '{texto}'")

    def deshacer(self):
        if self.historial_cambios:
            # .pop() elimina y devuelve el último elemento (LIFO)
            accion_revertida = self.historial_cambios.pop()
            print(f"<< Deshaciendo: se borró '{accion_revertida}'")
        else:
            print("Nada que deshacer.")

# --- Prueba del Código ---
editor = EditorTexto()
editor.escribir("Hola")
editor.escribir("Mundo")
editor.deshacer()  # Borra "Mundo"
editor.deshacer()  # Borra "Hola"