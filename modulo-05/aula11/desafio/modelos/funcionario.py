class Funcionario:
    def __init__(self, nome, salario, departamento):
        self.nome = nome
        self.salario = salario
        self.departamento = departamento
        
    def exibir_dados(self):
        print(f"Nome: {self.nome} | Salário: R${self.salario:.2f} | Departamento: {self.departamento}")