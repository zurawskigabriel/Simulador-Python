from Fila import Fila
from Rede import Rede
from Evento import Evento
from GeradorDeNumerosPseudoAleatorios import GeradorDeNumerosPseudoAleatorios


class FilaDestino:
    def __init__(self, destino: Fila, probabilidade: float):
        self.destino = destino
        self.probabilidade = probabilidade

    def __lt__(self, other):
        return self.probabilidade < other.probabilidade


class EventoRede:
    contadorGlobal = 0

    def __init__(self, tipo: str, tempo: float, fila: Fila, destino: Fila = None):
        self.id = EventoRede.contadorGlobal
        EventoRede.contadorGlobal += 1
        self.tipo = tipo
        self.tempo = tempo
        self.fila = fila
        self.destino = destino

    def __lt__(self, other):
        return self.tempo < other.tempo


class AmbienteRede:
    def __init__(self, filas: list[Fila], redes: list[Rede], numerosAleatorios: list[float] | GeradorDeNumerosPseudoAleatorios, parada: int):
        self.filas: dict[str, Fila] = {fila.nome: fila for fila in filas}
        self.eventos: list[EventoRede] = []
        self.eventosIniciais: list[EventoRede] = []

        if isinstance(numerosAleatorios, list):
            self.numerosAleatorios = numerosAleatorios.copy()
            self.parada = len(numerosAleatorios)
            self.tipoAleatorio = "lista"
        else:
            self.numerosAleatorios = numerosAleatorios
            self.parada = parada
            self.tipoAleatorio = "gerador"

        self.numerosUsados = 0
        self.tempo = 0.0
        self.ultimoEvento = 0.0
        self.tempoAcumulado = 0.0

        self.destinos: dict[str, list[FilaDestino]] = {}
        for fila in filas:
            self.destinos[fila.nome] = []

        for rede in redes:
            if rede.nomeDaRedeDeOrigem in self.filas and rede.nomeDaRedeDeDestino in self.filas:
                destino = FilaDestino(
                    self.filas[rede.nomeDaRedeDeDestino],
                    rede.probabilidadeDeRoteamento
                )
                self.destinos[rede.nomeDaRedeDeOrigem].append(destino)

        for lista_destinos in self.destinos.values():
            lista_destinos.sort()

        for fila in filas:
            if fila.primeiraChegada > 0:
                self.agendarChegadaInicial(fila, fila.primeiraChegada)

    def temNumeroAleatorio(self) -> bool:
        if self.numerosUsados >= self.parada:
            return False

        if isinstance(self.numerosAleatorios, list):
            return len(self.numerosAleatorios) > 0
        else:
            return True

    def proximoNumeroAleatorio(self) -> float:
        if self.numerosUsados >= self.parada:
            return None

        if isinstance(self.numerosAleatorios, list):
            if len(self.numerosAleatorios) > 0:
                self.numerosUsados += 1
                return self.numerosAleatorios.pop(0)
            return None
        else:
            self.numerosUsados += 1
            return self.numerosAleatorios.GerarProximoAleatorio()

    def proximoNumeroAleatorioBase(self, minimo: float, maximo: float) -> float:
        numeroAleatorio = self.proximoNumeroAleatorio()
        if numeroAleatorio is None:
            return None
        return minimo + (maximo - minimo) * numeroAleatorio

    def obterDestino(self, nomeFila: str) -> Fila:
        destinos = self.destinos.get(nomeFila, [])

        if not destinos:
            return None

        if len(destinos) == 1 and destinos[0].probabilidade >= 1.0:
            return destinos[0].destino

        indiceProbabilistico = self.proximoNumeroAleatorio()
        if indiceProbabilistico is None:
            return None

        indiceTmp = indiceProbabilistico
        for dest in destinos:
            if indiceTmp <= dest.probabilidade:
                return dest.destino
            indiceTmp -= dest.probabilidade

        return None

    def contabilizarTempo(self):
        for nomeFila, fila in self.filas.items():
            populacao = fila.clientesAtualmenteNaFila

            subtotal = fila.tempoDeExecucaoPorClientesNaFila[populacao]

            subtotal += self.tempo - self.ultimoEvento

            fila.tempoDeExecucaoPorClientesNaFila[populacao] = subtotal

        self.ultimoEvento = self.tempo

    def agendarChegada(self, fila: Fila):
        delay = self.proximoNumeroAleatorioBase(
            fila.variacaoNoTempoDeChegada[0],
            fila.variacaoNoTempoDeChegada[1]
        )

        if delay is None:
            return None

        evento = EventoRede("chegada", self.tempo + delay, fila)
        self.eventos.append(evento)
        self.eventos.sort()
        return evento

    def agendarChegadaInicial(self, fila: Fila, delay: float):
        evento = EventoRede("chegada", self.tempo + delay, fila)
        self.eventos.append(evento)
        self.eventosIniciais.append(evento)
        self.eventos.sort()
        return evento

    def agendarSaida(self, fila: Fila, destino: Fila):
        delay = self.proximoNumeroAleatorioBase(
            fila.variacaoNoTempoDeSaida[0],
            fila.variacaoNoTempoDeSaida[1]
        )

        if delay is None:
            return None

        evento = EventoRede("saida", self.tempo + delay, fila, destino)
        self.eventos.append(evento)
        self.eventos.sort()
        return evento

    def chegada(self, fila: Fila, veioDaRua: bool):
        self.contabilizarTempo()

        if fila.capacidade < 0 or fila.clientesAtualmenteNaFila < fila.capacidade:
            fila.clientesAtualmenteNaFila += 1

            if fila.clientesAtualmenteNaFila <= fila.numeroDeServidores:
                destino = self.obterDestino(fila.nome)
                self.agendarSaida(fila, destino)
        else:
            fila.clientesPerdidos += 1

        if veioDaRua:
            self.agendarChegada(fila)

    def saida(self, fila: Fila, destino: Fila):
        self.contabilizarTempo()

        fila.clientesAtualmenteNaFila -= 1

        if fila.clientesAtualmenteNaFila >= fila.numeroDeServidores:
            novoDestino = self.obterDestino(fila.nome)
            self.agendarSaida(fila, novoDestino)

        if destino is not None:
            self.chegada(destino, False)

    def executarProximoEvento(self):
        if not self.eventos:
            return

        evento = self.eventos.pop(0)
        self.ultimoEvento = self.tempo
        self.tempo = evento.tempo

        if evento.tipo == "chegada":
            self.chegada(evento.fila, True)
        elif evento.tipo == "saida":
            self.saida(evento.fila, evento.destino)

    def simular(self):
        while self.temNumeroAleatorio() and self.eventos:
            self.executarProximoEvento()

        print(f"→ Total de números aleatórios usados: {self.numerosUsados}/{self.parada}")

    def reset(self):
        self.eventos.clear()
        self.tempoAcumulado += self.tempo
        self.tempo = 0.0
        self.ultimoEvento = 0.0

        for fila in self.filas.values():
            fila.clientesAtualmenteNaFila = 0

        self.eventos = self.eventosIniciais.copy()

    def gerarRelatorio(self):
        """Gera relatório completo da simulação"""
        print("\n" + "="*60)
        print("  RELATÓRIO DE SIMULAÇÃO")
        print("="*60)

        for nomeFila, fila in self.filas.items():
            print("\n" + "-"*60)
            print(f"FILA: {nomeFila}")
            print(f"Configuração: G/G/{fila.numeroDeServidores}", end="")

            if fila.capacidade < 0 or fila.capacidade == 99999:
                print(" (capacidade ilimitada)")
            else:
                print(f"/{fila.capacidade}")

            if fila.variacaoNoTempoDeChegada[0] >= 0:
                print(f"  • Intervalo entre chegadas: [{fila.variacaoNoTempoDeChegada[0]:.1f}, {fila.variacaoNoTempoDeChegada[1]:.1f}]")

            print(f"  • Tempo de atendimento: [{fila.variacaoNoTempoDeSaida[0]:.1f}, {fila.variacaoNoTempoDeSaida[1]:.1f}]")
            print("-"*60)
            print(f"{'Estado':>10} {'Tempo':>15} {'Probabilidade':>20}")
            print("-"*60)

            estadosComTempo = []
            for estado in range(len(fila.tempoDeExecucaoPorClientesNaFila)):
                tempo = fila.tempoDeExecucaoPorClientesNaFila[estado]
                if tempo > 0:
                    estadosComTempo.append((estado, tempo))

            estadosComTempo.sort(key=lambda x: x[0])

            tempoTotal = self.tempo + self.tempoAcumulado
            for estado, tempo in estadosComTempo:
                probabilidade = (tempo / tempoTotal) * 100 if tempoTotal > 0 else 0
                print(f"{estado:>10} {tempo:>15.4f} {probabilidade:>19.2f}%")

            print("-"*60)
            print(f"Total de perdas (clientes rejeitados): {fila.clientesPerdidos}")

        print("\n" + "="*60)
        print(f"TEMPO TOTAL DE SIMULAÇÃO: {self.tempo + self.tempoAcumulado:.4f}")
        print("="*60 + "\n")
