import pandas as pd
import math
import tqdm

class GeradorDeNumerosPseudoAleatorios():
    def __init__(self, semente: int, a: int, c: int, m: int):
        self.semente = semente
        self.a = a
        self.c = c
        self.m = m

        self.ultimoGerado = semente

    def __init__(self):
        # Parâmetros padrão do "Numerical Recipes"
        self.semente = 7
        self.a = 1664525
        self.c = 1013904223
        self.m = 4294967296  # 2^32

        self.ultimoGerado = self.semente

    def GerarAleatorios(self, n):
        ultimoGerado = self.semente
        numeros = pd.DataFrame(columns=["i", 'Número Gerado', 'Número Normalizado'])

        for i in range(0, n):
            ultimoGerado = (self.a * ultimoGerado + self.c) % self.m
            numeros = pd.concat([numeros, pd.DataFrame({'i': [i], 'Número Gerado': [ultimoGerado], 'Número Normalizado': [ultimoGerado / self.m]})], ignore_index=True)

        numeros.plot(x='i', y='Número Normalizado', kind='scatter')

        return numeros

    def GerarProximoAleatorio(self):
        self.ultimoGerado = (self.a * self.ultimoGerado + self.c) % self.m
        return self.ultimoGerado / self.m

    def ObterFatoresPrimos(numero: int) -> set:
        """
        Calcula os fatores primos de um determinado número.
        Retorna um conjunto (set) com os fatores.
        """
        fatores = set()
        divisor = 2

        # Reduz o número por seus fatores de 2
        while numero % divisor == 0:
            fatores.add(divisor)
            numero //= divisor

        # Agora testa divisores ímpares
        divisor = 3
        while divisor * divisor <= numero:
            while numero % divisor == 0:
                fatores.add(divisor)
                numero //= divisor
            divisor += 2

        # Se o número restante for primo e maior que 2
        if numero > 2:
            fatores.add(numero)

        return fatores

    def EncontrarParesHullDobell(moduloM: int, numPares: int) -> list[tuple[int, int]]:
        """
        Procura exaustivamente por pares (a, c) que satisfazem o Teorema de Hull-Dobell
        para um dado módulo M, resultando em um Gerador Linear Congruencial de período máximo.

        Args:
            moduloM (int): O módulo 'M' do gerador.
            numPares (int): O número de pares (a, c) a serem encontrados.
                            Se for 0, procura por todos os pares possíveis.

        Returns:
            list[tuple[int, int]]: Uma lista de tuplas, onde cada tupla é um par (a, c) válido.
        """
        if moduloM <= 1:
            print("O módulo M deve ser maior que 1.")
            return []

        paresEncontrados = []

        # Pré-calcula os fatores primos de M para otimização
        fatoresPrimosDeM = ObterFatoresPrimos(moduloM)
        print(f"Módulo M = {moduloM}")
        print(f"Fatores primos de M: {fatoresPrimosDeM if fatoresPrimosDeM else 'Nenhum'}\n")

        # A barra de progresso irá iterar de 0 a M-1
        # O desc é a descrição que aparece ao lado da barra
        for a in tqdm(range(moduloM), desc=f"Procurando pares (a,c) para M={moduloM}"):
            # Condição 2 e 3 (dependem apenas de 'a')
            aMenosUm = a - 1

            # --- Verificação da Condição 3 ---
            # Se M é múltiplo de 4, a-1 também deve ser.
            if moduloM % 4 == 0 and aMenosUm % 4 != 0:
                continue # Falhou, vai para o próximo 'a'

            # --- Verificação da Condição 2 ---
            # a-1 deve ser divisível por todos os fatores primos de M
            condicao2Satisfeita = True
            for fator in fatoresPrimosDeM:
                if aMenosUm % fator != 0:
                    condicao2Satisfeita = False
                    break # Se falhar para um fator, não precisa testar os outros

            if not condicao2Satisfeita:
                continue # Falhou, vai para o próximo 'a'

            # Se 'a' passou nas condições, agora testamos 'c'
            for c in range(moduloM):
                # --- Verificação da Condição 1 ---
                # mdc(c, M) deve ser 1
                if math.gcd(c, moduloM) == 1:
                    # Se chegou aqui, o par (a, c) é válido!
                    paresEncontrados.append((a, c))

                    # Se já encontramos o número de pares desejado (e não é 0)
                    if numPares != 0 and len(paresEncontrados) >= numPares:
                        print(f"\nBusca concluída. {len(paresEncontrados)} pares encontrados.")
                        return paresEncontrados

        print(f"\nBusca concluída. {len(paresEncontrados)} pares encontrados.")
        return paresEncontrados

