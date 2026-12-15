class Aluno:
    def __init__(self, nome, nota):
        self.nome = nome
        self.nota = nota
        
    def exibir_dados(self):
        print(f"Nome: {self.nome} | Nota: {self.nota}")