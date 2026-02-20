#Crie a classe Livro, que ira simular a passagem de páginas de um livro, considerando também se o usuário chegou ao fim da leitura

class Livro:
    def __init__(self, name, pages):
        self.name = name
        self.pages = pages
        self.currentPage = 1

    def __str__(self):
        return f"Nome do livro: {self.name} | Número de páginas: {self.pages}\nVocê está na página {self.currentPage}"

    def showPageCurrent(self):
        return self.currentPage

    def nextPage(self, numberOfPage):
        for p in range(self.currentPage, (self.currentPage + numberOfPage)):
            self.currentPage += 1
            print(f" Pág{self.currentPage} >", end="")
        print(f" Você avançou {numberOfPage} páginas, agora você está na página {self.currentPage}")

GMT = Livro("Game of Thrones", 5)
GMT.nextPage(5)
print("Página atual:",  GMT.showPageCurrent())
GMT.nextPage(5)
print("Página atual:",  GMT.showPageCurrent())