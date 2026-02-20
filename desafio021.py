# Crie uma classe Caneta, que simula o funcionamento de uma caneta colorida, podendo escrever frases na cor relativa

class Caneta:
    def __init__(self, cor):
        self.cor = cor.lower()
        self.cap = True

    def destampar(self):
        if self.cap == True:
            self.cap = False
        else:
            print(f"A caneta {self.cor} já está sem a tampa!")

    def tampar(self):
        if self.cap == False:
            self.cap = True
        else:
            print(f"A caneta {self.cor} já está tampada!")

    def escrever(self, mensage):
        if self.cap == True:
            print(f"A caneta {self.cor} está tampada!")
        else:
            if self.cor == "vermelho" or self.cor == "vermelha":
                print(f"\033[31m{mensage}\033[0m")
            elif self.cor == "azul":
                print(f"\033[34m{mensage}\033[0m")
            elif self.cor == "verde":
                print(f"\033[32m{mensage}\033[0m")
            else:
                print("Erro ao atribuir a cor a caneta. Porfavor, escolha entre vermelho,verde e azul")

    def quebrarLinha(self, linhas):
        for l in range(1,linhas):
            print("\n")

c_vermelha = Caneta("vermelha")
ManoelGomes = Caneta("azul")
c_verde = Caneta("verde")

c_vermelha.destampar()
c_verde.destampar()
ManoelGomes.destampar()


c_vermelha.escrever("Hello, world!")
c_vermelha.quebrarLinha(2)
c_verde.escrever("Hello, world!")
ManoelGomes.escrever("Hello, world!")