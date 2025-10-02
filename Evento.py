class Evento:
    def __init__(self, tipo: str, tempo: float, fila=None, destino=None):
        self.tipo = tipo
        self.tempo = tempo
        self.fila = fila
        self.destino = destino
        self.executado = False