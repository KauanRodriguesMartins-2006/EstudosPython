class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco
        
    def exibir_dados(self):
        print(f"Nome: {self.nome} | Preço: R${self.preco:.2f}")     