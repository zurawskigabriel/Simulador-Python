class Rede:
    def __init__(self, nomeDaRedeDeOrigem: str, nomeDaRedeDeDestino: str, probabilidadeDeRoteamento: float):
        self.nomeDaRedeDeOrigem = nomeDaRedeDeOrigem
        self.nomeDaRedeDeDestino = nomeDaRedeDeDestino
        self.probabilidadeDeRoteamento = probabilidadeDeRoteamento