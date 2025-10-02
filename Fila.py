class Fila:
    def __init__(self, nome: str, primeiraChegada: float, numeroDeServidores: int, capacidade: int, variacaoNoTempoDeChegada: tuple, variacaoNoTempoDeSaida: tuple):
        self.nome = nome
        self.primeiraChegada = primeiraChegada
        self.numeroDeServidores = numeroDeServidores
        self.capacidade = capacidade
        self.variacaoNoTempoDeChegada = variacaoNoTempoDeChegada
        self.variacaoNoTempoDeSaida = variacaoNoTempoDeSaida

        self.clientesAtualmenteNaFila = 0
        self.clientesPerdidos = 0
        self.tempoDeExecucaoPorClientesNaFila: list[float] = []
        for i in range(0, capacidade + 1): self.tempoDeExecucaoPorClientesNaFila.append(0.0)

    def ClientesAtualmenteNaFila(self):
        return self.clientesAtualmenteNaFila

    def Capacidade(self):
        return self.capacidade

    def NumeroDeServidores(self):
        return self.numeroDeServidores

    def PerdeCliente(self):
        self.clientesPerdidos += 1

    def ClienteEntra(self, tempoTotalDaExecucao: float):
        tempo = tempoTotalDaExecucao - sum(self.tempoDeExecucaoPorClientesNaFila)
        self.tempoDeExecucaoPorClientesNaFila[self.ClientesAtualmenteNaFila()] += tempo
        self.clientesAtualmenteNaFila += 1

    def ClienteSai(self, tempoTotalDaExecucao: float):
        tempo = tempoTotalDaExecucao - sum(self.tempoDeExecucaoPorClientesNaFila)
        self.tempoDeExecucaoPorClientesNaFila[self.ClientesAtualmenteNaFila()] += tempo
        self.clientesAtualmenteNaFila -= 1