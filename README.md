# Grupo

- Gabriel Zurawski de Souza

# Simulador de Redes de Filas em Python

Este projeto é uma implementação em Python de um simulador de redes de filas, para a disciplina de Simulações e Métodos Analíticos.

## Descrição

O simulador utiliza **simulação por eventos discretos** para modelar sistemas de filas complexos, incluindo:

- **Múltiplas filas** em rede com roteamento probabilístico
- **Sistemas G/G/c/K** (chegadas gerais, atendimento geral, c servidores, capacidade K)
- **Roteamento entre filas** com probabilidades configuráveis
- **Geração de números pseudo-aleatórios** via método congruente linear
- **Configuração via arquivos YAML**

## Estrutura do Projeto

### Arquivos Principais

- **`MainRede.py`**: Ponto de entrada do simulador de redes
- **`SimuladorRede.py`**: Implementação do ambiente de simulação de redes
- **`Fila.py`**: Classe que representa uma fila individual
- **`Rede.py`**: Classe que representa conexões de roteamento entre filas
- **`Evento.py`**: Classe que representa eventos discretos
- **`LeitorYML.py`**: Leitor de arquivos de configuração YAML, nos mesmos moldes do simulador em Java.
- **`GeradorDeNumerosPseudoAleatorios.py`**: Gerador congruente linear, desenvolvido nos primeiros módulos.

## Como Usar

### Executar uma Simulação

```bash
python MainRede.py <arquivo_modelo.yml>
```

Exemplo de execução com o modelo descrito para o T1:
```bash
python MainRede.py CasosDeTeste\T1.yml
```

### Formato do Arquivo de Configuração (YAML)

Esse projeto é capaz de ler a descrição do modelo a ser simulado, de um arquivo .yml, da mesma forma como no simulador de redes fornecido na disciplina em Java. Portanto, qualquer arquivo .yml que é lido pelo simulador em Java, pode ser lido também por esse simulador em python.
```yaml
!PARAMETERS

# Chegadas iniciais (tempo da primeira chegada para cada fila)
arrivals:
   Q1: 2.0

# Configuração das filas
queues:
  Q1:
      servers: 1              # Número de servidores
      capacity: 99999         # Capacidade máxima
      minArrival: 2.0         # Tempo mínimo entre chegadas
      maxArrival: 4.0         # Tempo máximo entre chegadas
      minService: 1.0         # Tempo mínimo de atendimento
      maxService: 2.0         # Tempo máximo de atendimento
  Q2:
      servers: 2
      capacity: 5
      minService: 4.0
      maxService: 6.0

# Roteamento entre filas
network:
-  source: Q1
   target: Q2
   probability: 0.8         # 80% dos clientes vão de Q1 para Q2
-  source: Q1
   target: Q3
   probability: 0.2         # 20% dos clientes vão de Q1 para Q3

# Números aleatórios estáticos (para testes reproduzíveis)
rndnumbers:
- 0.23878083983436227
- 0.9134932646993548
# ... mais números ...

# OU usar gerador com sementes
# rndnumbersPerSeed: 100000
# seeds:
# - 1
```

## Critério de Parada

O simulador implementa um controle preciso de parada baseado no consumo de números aleatórios:

- **Com lista estática de números (`rndnumbers`)**: A simulação para automaticamente quando todos os números da lista forem consumidos
- **Com gerador de números (`seeds`)**: O parâmetro `rndnumbersPerSeed` define quantos números aleatórios serão gerados e consumidos antes de parar

Exemplo com gerador:
```yaml
# Define que a simulação deve parar após consumir 100000 números aleatórios
rndnumbersPerSeed: 100000

seeds:
- 12345
```

### Simulação por Eventos Discretos

O simulador mantém uma **fila de eventos** ordenada por tempo e processa cada evento sequencialmente:

1. **Evento de Chegada**:
   - Cliente entra na fila (se houver espaço)
   - Se servidor disponível, agenda evento de saída
   - Agenda próxima chegada externa (se aplicável)

2. **Evento de Saída**:
   - Cliente sai da fila
   - Se há clientes esperando, agenda próxima saída
   - Cliente é roteado para outra fila (se configurado)

### Roteamento Probabilístico

O roteamento entre filas usa números aleatórios para escolher o destino:
- Cada fila pode ter múltiplos destinos com probabilidades associadas
- A soma das probabilidades pode ser menor que 1.0 (cliente pode sair do sistema)
- Implementado com busca linear ponderada

### Contabilização de Estatísticas

Para cada fila, o simulador registra:
- **Tempo em cada estado** (número de clientes na fila)
- **Probabilidade de cada estado** (% do tempo total)
- **Número de clientes perdidos** (quando fila está cheia)

## Dependências

- Python 3.8+
- PyYAML
- pandas (para geração de números aleatórios)

Instalar dependências:
```bash
pip install pyyaml pandas
```

## Limitações

- Capacidade "infinita" é implementada como 99999 (limitação prática)
- Gerador de números aleatórios usa parâmetros fixos (Numerical Recipes)
- O simulador desse projeto, não é capaz de realizar a simulação com diferentes sementes como o simulador em Java.

