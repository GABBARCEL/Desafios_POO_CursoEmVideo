

class Funcionario:
    empresa = "Empresa Genérica LTDA"
    def __init__(self, nome, setor, cargo):
        self.nome = nome
        self.setor = setor
        self.cargo = cargo

    def apresentacao(self):
        return f"Olá, sou {self.nome} e sou {self.cargo} do setor de {self.setor} da empresa"

c1 = Funcionario("Gabriel", "TI", "Programador Júnior")
c2 = Funcionario("Thiago", "TI", "Programador Pleno")

print(c1.apresentacao())
print(c2.apresentacao())