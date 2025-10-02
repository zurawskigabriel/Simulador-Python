from Fila import Fila
from Evento import Evento
from GeradorDeNumerosPseudoAleatorios import GeradorDeNumerosPseudoAleatorios

class Simulador:
    def __init__(self, numerosAleatorios: list[float] | GeradorDeNumerosPseudoAleatorios, fila: Fila, parada: int, verboso: bool = False):
        self.numerosAleatorios = numerosAleatorios
        self.fila = fila
        if isinstance(numerosAleatorios, list):
            self.parada = len(numerosAleatorios)
        else:
            self.parada = parada
        self.verboso: bool = verboso

        self.eventos: list[Evento] = []
        self.eventos.append(Evento("chegada", fila.primeiraChegada))
        self.tempoTotalDaExecucao: float = 0.0
        self.numerosUsados: int = 0
        self.debug : list[str] = []
        self.debug.append('Evento | Fila | Tempo | ' + ' | '.join([f'{i}' for i in range(self.fila.Capacidade() + 1)]))

    def Simular(self):
        while self.numerosUsados < self.parada:
            if self.numerosUsados == 0: proximoEvento = Evento("        ", 0.0) # apenas para printar a primeira linha do debug
            self.debug.append(f'{proximoEvento.tipo} | {self.fila.ClientesAtualmenteNaFila()} | {self.tempoTotalDaExecucao} | ' + ' | '.join([f'{self.fila.tempoDeExecucaoPorClientesNaFila[i]:.2f}' for i in range(self.fila.Capacidade() + 1)]))
            proximoEvento = self.ProximoEvento()
            if proximoEvento.tipo == "chegada":
                self.ProcessaEventoDeChegada(proximoEvento)
            elif proximoEvento.tipo == "saida":
                self.ProcessaEventoDeSaida(proximoEvento)
            # elif proximoEvento.tipo == "passagem":
            #     self.ProcessaEventoDePassagem(proximoEvento)

        self.GerarRelatorio()

    def ProcessaEventoDeChegada(self, evento):
        self.AcumulaTempoTotalDeExecucao(evento)

        if self.fila.ClientesAtualmenteNaFila() < self.fila.Capacidade():
            self.fila.ClienteEntra(self.tempoTotalDaExecucao)
            if self.fila.ClientesAtualmenteNaFila() <= self.fila.NumeroDeServidores():
                self.eventos.append(Evento("saida", self.tempoTotalDaExecucao + self.EstimaTempo("saida")))
        else:
            self.fila.PerdeCliente()

        if isinstance(self.numerosAleatorios, list) and len(self.numerosAleatorios) > 0: # Isso é uma verificação para o cenário de números estáticos, que podem acabar no evento criado logo acima
            self.eventos.append(Evento("chegada", self.tempoTotalDaExecucao + self.EstimaTempo("chegada")))

        evento.executado = True

    def ProcessaEventoDeSaida(self, evento):
        self.AcumulaTempoTotalDeExecucao(evento)
        self.fila.ClienteSai(self.tempoTotalDaExecucao)
        if self.fila.ClientesAtualmenteNaFila() >= self.fila.NumeroDeServidores():
            self.eventos.append(Evento("saida", self.tempoTotalDaExecucao + self.EstimaTempo("saida")))

        evento.executado = True

    # def ProcessaEventoDePassagem(self, evento):
    #     pass

    def ProximoEvento(self):
        if not self.eventos: return None
        return min((e for e in self.eventos if not e.executado), key=lambda e: e.tempo)

    def AcumulaTempoTotalDeExecucao(self, evento):
        tempoDecorrido = evento.tempo - self.tempoTotalDaExecucao
        self.tempoTotalDaExecucao += tempoDecorrido

    def EstimaTempo(self, tipo: str):
        if tipo == "chegada":
            inicio = self.fila.variacaoNoTempoDeChegada[0]
            fim    = self.fila.variacaoNoTempoDeChegada[1]
            return (fim - inicio) * self.ProximoNumeroAleatorio() + inicio
        elif tipo == "saida":
            inicio = self.fila.variacaoNoTempoDeSaida[0]
            fim    = self.fila.variacaoNoTempoDeSaida[1]
            return (fim - inicio) * self.ProximoNumeroAleatorio() + inicio

    def ProximoNumeroAleatorio(self):
        if isinstance(self.numerosAleatorios, list):
            if len(self.numerosAleatorios) > 0:
                self.numerosUsados += 1
                return self.numerosAleatorios.pop(0)

        if isinstance(self.numerosAleatorios, GeradorDeNumerosPseudoAleatorios):
            numero = self.numerosAleatorios.GerarProximoAleatorio()
            self.numerosUsados += 1
            return numero

        return None

    def GerarRelatorio(self):
        print('\n--- Relatório Final ---')
        print("Parâmetros da Simulação:")
        print(f'  Parada: {self.parada}')
        print(f'  Número de Servidores: {self.fila.NumeroDeServidores()}')
        print(f'  Tamanho da Fila: {self.fila.Capacidade()}')
        print(f'  Variação no Tempo de Chegada: {self.fila.variacaoNoTempoDeChegada}')
        print(f'  Variação no Tempo de Saída: {self.fila.variacaoNoTempoDeSaida}')
        print(f'Tempo total de execução: {self.tempoTotalDaExecucao}')
        print(f'Número de perdas: {self.fila.clientesPerdidos}')
        print(f'Tempo de execução por posições ocupadas na fila:')
        for i in range(0, len(self.fila.tempoDeExecucaoPorClientesNaFila)):
            print(f'  Posições ocupadas {i}: {self.fila.tempoDeExecucaoPorClientesNaFila[i]}')

        # dividir cada tempo pelo tempo total de execução para obter a porcentagem
        print(f'Porcentagem do tempo de execução por posições ocupadas na fila:')
        for i in range(0, len(self.fila.tempoDeExecucaoPorClientesNaFila)):
            porcentagem = (self.fila.tempoDeExecucaoPorClientesNaFila[i] / self.tempoTotalDaExecucao) * 100 if self.tempoTotalDaExecucao > 0 else 0
            print(f'  Posições ocupadas {i}: {porcentagem:.2f}%')

        if self.verboso:
            print('\n--- Tabela de Eventos ---')
            for linha in self.debug:
                print(linha)