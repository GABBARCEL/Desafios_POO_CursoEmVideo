class Churrasco:
    def __init__(self, nome, quantidade):
        self.nome = nome
        self.quantidade = quantidade

    def analisar(self):
        precoCarne = 82.40
        quantidadeCarne = (400 * self.quantidade) / 1000
        custoTotal = quantidadeCarne * precoCarne
        custoPorPessoa = custoTotal / self.quantidade

        print(f"Analisando {self.nome} com {self.quantidade}amigos\nCada pessoa comerá 0.4Kg e cada Kg custa R${precoCarne}\nSerá assado {quantidadeCarne}Kg de carne\nO custo total será de R${custoTotal:.2f}\nCada um deve contribuir com R${custoPorPessoa:.2f}")


c1 = Churrasco("Churras dos guri", 15)
c1.analisar()