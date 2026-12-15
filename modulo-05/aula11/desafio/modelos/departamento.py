class Departamento:
    def __init__(self, nome):
        self.nome = nome
        
    def exibir_dados(self):
        print(f"Nome: {self.nome}")
        
    def __str__(self):
        return self.nome