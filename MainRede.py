import sys
from LeitorYML import LeitorYML
from SimuladorRede import AmbienteRede
from GeradorDeNumerosPseudoAleatorios import GeradorDeNumerosPseudoAleatorios
from Fila import Fila
from Rede import Rede

def clonarFilas(filas: list[Fila]) -> list[Fila]:
    novasFilas = []
    for fila in filas:
        novaFila = Fila(
            nome=fila.nome,
            primeiraChegada=fila.primeiraChegada,
            numeroDeServidores=fila.numeroDeServidores,
            capacidade=fila.capacidade,
            variacaoNoTempoDeChegada=fila.variacaoNoTempoDeChegada,
            variacaoNoTempoDeSaida=fila.variacaoNoTempoDeSaida
        )
        novasFilas.append(novaFila)
    return novasFilas

def main():
    print("\n" + "="*60)
    print("  SIMULADOR DE REDES DE FILAS")
    print("="*60)

    if len(sys.argv) < 2:
        print("\n[ERRO] Arquivo de configuração não especificado!")
        print("\nUso correto:")
        print("  python MainRede.py <arquivo_modelo.yml>")
        print("\nExemplo:")
        print("  python MainRede.py CasosDeTeste\\T1.yml")
        sys.exit(1)

    arquivoModelo = sys.argv[1]

    print(f"\n[INFO] Carregando configuração: {arquivoModelo}")

    listaDeChegadas, listaDeFilasOriginal, listaDeRedes, numerosAleatoriosEstaticos, numerosAleatoriosPorSemente, sementes = LeitorYML().LerArquivo(arquivoModelo, debug=False)

    if not sementes:
        repeticoes = 1
    else:
        repeticoes = len(sementes)

    ambiente = None

    for i in range(repeticoes):
        simulacao = i + 1
        print(f"\n[SIMULAÇÃO #{simulacao}]")

        listaDeFilas = clonarFilas(listaDeFilasOriginal)

        if not sementes:
            print("→ Usando números aleatórios fornecidos no arquivo")
            numerosParaSimulacao = numerosAleatoriosEstaticos.copy()
            ambiente = AmbienteRede(listaDeFilas, listaDeRedes, numerosParaSimulacao, len(numerosParaSimulacao))
        else:
            print(f"→ Gerando números aleatórios (semente: {sementes[i]})")
            gerador = GeradorDeNumerosPseudoAleatorios()
            gerador.semente = sementes[i]
            gerador.ultimoGerado = sementes[i]
            ambiente = AmbienteRede(listaDeFilas, listaDeRedes, gerador, numerosAleatoriosPorSemente)

        print("→ Executando simulação...")
        ambiente.simular()
        print("→ Simulação concluída!")

    if ambiente:
        ambiente.gerarRelatorio()


if __name__ == "__main__":
    main()
