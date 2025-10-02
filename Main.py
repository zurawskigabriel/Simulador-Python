from LeitorYML import LeitorYML
from Simulador import Simulador
from Fila import Fila
from GeradorDeNumerosPseudoAleatorios import GeradorDeNumerosPseudoAleatorios

def main():

    listaDeChegadas, listaDeFilas, listaDeRedes, numerosAleatoriosEstaticos, numerosAleatoriosPorSemente, sementes = LeitorYML().LerArquivo("CasosDeTeste/M4_2.yml", debug=True)

    geradorDeNumerosPseudoAleatorios = GeradorDeNumerosPseudoAleatorios()

    Simulador(
        numerosAleatorios = numerosAleatoriosEstaticos,
        parada = numerosAleatoriosPorSemente,
        fila = listaDeFilas[0],
    ).Simular()

if __name__ == "__main__":
    main()