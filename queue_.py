from collections import deque

class CallCenter:
    def __init__(self):
        # 'deque' está optimizada para agregar y quitar de ambos extremos
        self.fila_de_llamadas = deque()

    def recibir_llamada(self, cliente):
        self.fila_de_llamadas.append(cliente)
        print(f"Entrante: Cliente {cliente} en espera.")

    def atender_siguiente(self):
        if self.fila_de_llamadas:
            # popleft() elimina y devuelve el PRIMER elemento (FIFO)
            cliente_atendido = self.fila_de_llamadas.popleft()
            print(f">> Atendiendo a: {cliente_atendido}.")
        else:
            print("No hay llamadas en espera.")

# --- Prueba del Código ---
soporte = CallCenter()
soporte.recibir_llamada("Juan")
soporte.recibir_llamada("Maria")
soporte.atender_siguiente()  # Atiende a Juan
soporte.atender_siguiente()  # Atiende a Maria