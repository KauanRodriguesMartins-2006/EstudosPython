class Professor:
    def __init__(self, nome, materia):
        self.nome = nome
        self.materia = materia
        
    def exibir_dados(self):
        print(f"Nome: {self.nome} | Matéria: {self.materia}")