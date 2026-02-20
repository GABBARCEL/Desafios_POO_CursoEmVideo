from rich import box, print

class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def etiqueta(self):
        listaRetorno = {"nome" : self.nome, "Preço": self.preco}
        print(f"{listaRetorno["nome"]}\n{listaRetorno['Preço']}")


iphone17 = Produto("Iphone 17", 15000.00)
notebook = Produto("Asus Vivobook G15", 1980.90)

iphone17.etiqueta()
notebook.etiqueta()
