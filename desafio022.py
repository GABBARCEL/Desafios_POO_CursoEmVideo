# Crie a classe ControleRemoto, onde vamos simular o funcionamento de um controle simples (canal, volume e liga/desliga)

class ControleRemoto:
    def __init__(self):
        self.channel = 1
        self.volume = 1
        self.estado = False

    def ligarDesligar(self):
        if self.estado == False:
            self.estado = True
        else:
            self.estado = False

    def nextChannel(self):
        if self.estado == False:
            print("Você não pode utilizar a TV enquanto ela estiver desligada!")
        else:
            if self.channel < 5:
                self.channel += 1
            elif self.channel >= 5:
                self.channel = 1

    def previusChannel(self):
        if self.estado == False:
            print("Você não pode utilizar a TV enquanto ela estiver desligada!")
        else:
            if self.channel > 1:
                self.channel -= 1
            elif self.channel <= 1:
                self.channel = 5

    def volumeUp(self):
        if self.estado == False:
            print("Você não pode utilizar a TV enquanto ela estiver desligada!")
        else:
            if self.volume < 5:
                self.volume += 1
            else:
                print("Volume máximo!")

    def volumeDown(self):
        if self.estado == False:
            print("Você não pode utilizar a TV enquanto ela estiver desligada!")
        else:
            if self.volume > 1:
                self.volume -= 1
            else:
                print("Volume mínimo!")

Televisao = ControleRemoto()

while True:
    print(f"    Televisão está ligada: {Televisao.estado}")
    print(f"    Volume: {Televisao.volume}")
    print(f"    canal: {Televisao.channel}")
    print("Lista de comandos:\n> : Próximo canal\n< : Canal anterior\n- : Diminuir volume\n+ : Aumentar o volume")


    entry = input("Digite o seu comando (digite sair para sair): ")
    print("\n" * 20)

    if entry.lower() == "sair":
            print("Até logo!")
            break
    else:
        if entry not in "@><+-":
            print("Valor digitado não é válido!")
        else:
            if entry == "@":
                Televisao.ligarDesligar()
            elif entry == ">":
                Televisao.nextChannel()
            elif entry == "<":
                Televisao.previusChannel()
            elif entry == "+":
                Televisao.volumeUp()
            elif entry == "-":
                Televisao.volumeDown()