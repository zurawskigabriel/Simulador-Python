import yaml
from Fila import Fila
from Rede import Rede

class LeitorYML:
    def LerArquivo(self, caminho: str, debug: bool = False):
        listaDeChegadas: list[float] = []
        listaDeFilas: list[Fila] = []
        listaDeRedes: list[Rede] = []
        numerosAleatoriosEstaticos: list[float] = []
        numerosAleatoriosPorSemente: int = 0
        sementes: list[int] = []

        try:
            with open(caminho, 'r', encoding='utf-8') as arquivo:
                conteudo = arquivo.read()

                conteudo = conteudo.replace('!PARAMETERS', '')

                dados = yaml.safe_load(conteudo)

                if 'arrivals' in dados:
                    if isinstance(dados['arrivals'], dict):
                        listaDeChegadas = list(dados['arrivals'].values())
                    else:
                        listaDeChegadas = dados['arrivals']

                if 'queues' in dados:
                    for nome_fila, fila_data in dados['queues'].items():
                        primeira_chegada = fila_data.get('firstArrival', 0.0)
                        if nome_fila in dados.get('arrivals', {}):
                            primeira_chegada = dados['arrivals'][nome_fila]

                        variacao_chegada = (
                            fila_data.get('minArrival', -1),
                            fila_data.get('maxArrival', -1)
                        )

                        variacao_saida = (
                            fila_data.get('minService', 0.0),
                            fila_data.get('maxService', 0.0)
                        )

                        capacidade = fila_data.get('capacity')
                        if capacidade is None:
                            capacidade = 999999

                        fila = Fila(
                            nome=nome_fila,
                            primeiraChegada=primeira_chegada,
                            numeroDeServidores=fila_data.get('servers', 1),
                            capacidade=capacidade,
                            variacaoNoTempoDeChegada=variacao_chegada,
                            variacaoNoTempoDeSaida=variacao_saida
                        )
                        listaDeFilas.append(fila)

                if 'network' in dados and dados['network'] is not None:
                    for rede_data in dados['network']:
                        rede = Rede(
                            nomeDaRedeDeOrigem=rede_data['source'],
                            nomeDaRedeDeDestino=rede_data['target'],
                            probabilidadeDeRoteamento=rede_data['probability']
                        )
                        listaDeRedes.append(rede)

                if 'rndnumbers' in dados and dados['rndnumbers'] is not None:
                    numerosAleatoriosEstaticos = dados['rndnumbers']

                if 'rndnumbersPerSeed' in dados and dados['rndnumbersPerSeed'] is not None:
                    numerosAleatoriosPorSemente = dados['rndnumbersPerSeed']

                if 'seeds' in dados and dados['seeds'] is not None:
                    sementes = dados['seeds']

        except FileNotFoundError:
            print(f"Erro: Arquivo '{caminho}' não encontrado.")
        except yaml.YAMLError as e:
            print(f"Erro ao ler arquivo YML: {e}")
        except KeyError as e:
            print(f"Erro: Chave não encontrada no arquivo YML: {e}")
        except Exception as e:
            print(f"Erro inesperado: {e}")

        if debug:
            print("=== Dados Extraídos do Arquivo YML ===\n")

            print(f"Chegadas: {listaDeChegadas}\n")

            print(f"Filas encontradas: {len(listaDeFilas)}")
            for i, fila in enumerate(listaDeFilas):
                print(f"  Fila {i+1}:")
                print(f"    Nome: {fila.nome}")
                print(f"    Primeira Chegada: {fila.primeiraChegada}")
                print(f"    Servidores: {fila.numeroDeServidores}")
                print(f"    Capacidade: {fila.capacidade}")
                print(f"    Variação Tempo Chegada: {fila.variacaoNoTempoDeChegada}")
                print(f"    Variação Tempo Saída: {fila.variacaoNoTempoDeSaida}")
            print()

            print(f"Redes encontradas: {len(listaDeRedes)}")
            for i, rede in enumerate(listaDeRedes):
                print(f"  Rede {i+1}:")
                print(f"    Origem: {rede.nomeDaRedeDeOrigem}")
                print(f"    Destino: {rede.nomeDaRedeDeDestino}")
                print(f"    Probabilidade: {rede.probabilidadeDeRoteamento}")
            print()

            print(f"Números Aleatórios Estáticos: {numerosAleatoriosEstaticos}\n")

            print(f"Números Aleatórios por Semente: {numerosAleatoriosPorSemente}\n")

            print(f"Sementes: {sementes}\n")

            print("=== Fim da Verificação ===")

        return listaDeChegadas, listaDeFilas, listaDeRedes, numerosAleatoriosEstaticos, numerosAleatoriosPorSemente, sementes