# Crie uma classe Gamer, onde podemos cadastrar nome, nick e os jogos favoritos de uma pessoa. Crie também um método que permita mostrar a ficha desse gamer.

class Gamer:
    def __init__(self, nome, nick):
        self.nome = nome
        self.nick = nick
        self.jogosFavoritos = []

    def addFavorites(self, game):
        self.jogosFavoritos.append(game)
        self.jogosFavoritos.sort()

    def showGamer(self):
        print(f"Nome: {self.nome}")
        print(f"Nickname: {self.nick}")
        print("Jogos favoritos:")
        for g in self.jogosFavoritos:
            print(f"    {g}")

Gabriel = Gamer("Gabriel", "Kenoz0s")
Gabriel.addFavorites("ULTRAKILL")
Gabriel.addFavorites("Minecraft")
Gabriel.addFavorites("Osu!")
Gabriel.addFavorites("Hollow Knight")
Gabriel.addFavorites("Hollow Knight: Silksong")
Gabriel.showGamer()