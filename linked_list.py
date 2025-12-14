# Definición del Nodo
class NodoCancion:
    def __init__(self, nombre):
        self.nombre = nombre
        self.siguiente = None

# Definición de la Lista Enlazada
class ReproductorMusica:
    def __init__(self):
        self.cabeza = None

    def agregar_cancion(self, nombre):
        nuevo_nodo = NodoCancion(nombre)
        if not self.cabeza:
            self.cabeza = nuevo_nodo
            return
        
        # Recorremos hasta el final para agregar
        actual = self.cabeza
        while actual.siguiente:
            actual = actual.siguiente
        actual.siguiente = nuevo_nodo

    def insertar_siguiente(self, cancion_actual_nombre, nueva_cancion_nombre):
        """
        Inserta una canción después de una específica.
        Esta es la ventaja frente a un arreglo: no movemos memoria,
        solo cambiamos punteros.
        """
        actual = self.cabeza
        while actual:
            if actual.nombre == cancion_actual_nombre:
                nuevo_nodo = NodoCancion(nueva_cancion_nombre)
                # El nuevo apunta al siguiente del actual
                nuevo_nodo.siguiente = actual.siguiente
                # El actual apunta al nuevo
                actual.siguiente = nuevo_nodo
                print(f"Agregada '{nueva_cancion_nombre}' después de '{cancion_actual_nombre}'.")
                return
            actual = actual.siguiente
        print("Canción de referencia no encontrada.")

    def mostrar_lista(self):
        print("--- Playlist Actual ---")
        actual = self.cabeza
        while actual:
            print(f"[{actual.nombre}] -> ", end="")
            actual = actual.siguiente
        print("Fin")

# --- Prueba del Código ---
playlist = ReproductorMusica()
playlist.agregar_cancion("Canción 1")
playlist.agregar_cancion("Canción 3")

# Insertamos la 2 en medio de la 1 y la 3 dinámicamente
playlist.insertar_siguiente("Canción 1", "Canción 2") 

playlist.mostrar_lista()