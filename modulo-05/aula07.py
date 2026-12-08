def atividade01():
    class Animal:
        def __init__(self, nome):
            self.nome = nome
            
        def som(self):
            print("Som de cachorro")

    class Cachorro(Animal):
        def __init__(self, nome):
            super().__init__(nome)
            
        def som(self):
            super().som()
            print("AU-AU")
            
    cachorro = Cachorro("Aladin")
    cachorro.som()
   
def atividade02():
    class Veiculo:
        def __init__(self, marca, modelo):
            self.marca = marca
            self.modelo = modelo
            
        def exibir_informacoes(self):
            print(f"\nMarca: {self.marca} | Modelo: {self.modelo}")
            
    class Carro(Veiculo):
        def __init__(self, marca, modelo, quantidade_portas):
            super().__init__(marca, modelo)
            self.quantidade_portas = quantidade_portas
            
        def exibir_informacoes(self):
            super().exibir_informacoes()
            print(f"Quantidade de portas: {self.quantidade_portas}")
            
    carro1 = Carro("Honda", "Civic", 4)
    carro1.exibir_informacoes()
    carro2 = Carro("Honda", "HR-V", 4)
    carro2.exibir_informacoes()
    
def atividade03():
    class Funcionario:
        def __init__(self, nome, salario):
            self.nome = nome
            self.salario = salario
            
        def calcular_bonus(self):
            return self.salario * 0.10
        
        def __str__(self):
            return f"\nNome: {self.nome} | Salário: {self.salario}"
        
    class Gerente(Funcionario):
        def __init__(self, nome, salario, departamento):
            super().__init__(nome, salario)
            self.departamento = departamento
            
        def calcular_bonus(self):
            super().calcular_bonus()
            return self.salario * 0.20
        
        def __str__(self):
            return f"{super().__str__()} | Departamento: {self.departamento}"
            
    funcionario = Funcionario("F", 12.500)
    gerente = Gerente("G", 27.586, "TI")
    
    print(funcionario)
    print(funcionario.calcular_bonus())
    print("=== Gerente ===")
    print(gerente)
    print(gerente.calcular_bonus())
            
def desafio():
    class Funcionario:
        def __init__(self, nome, salario):
            self.nome = nome
            self.salario = salario

        def __str__(self):
            return f"Nome: {self.nome} | Salário: {self.salario}"

        def apresentar_informacoes(self):
            print(self)


    class Gerente(Funcionario):
        def __init__(self, nome, salario, departamento):
            super().__init__(nome, salario)
            self.departamento = departamento

        def __str__(self):
            return f"{super().__str__()} | Departamento: {self.departamento}"


    class Desenvolvedor(Funcionario):
        def __init__(self, nome, salario, linguagem):
            super().__init__(nome, salario)
            self.linguagem = linguagem

        def __str__(self):
            return f"{super().__str__()} | Linguagem de programação: {self.linguagem}"


    # === Criação de objetos ===
    func = Funcionario("Carlos Lima", 3000)
    gerente = Gerente("Ana Souza", 8000, "TI")
    dev = Desenvolvedor("Bruno Alves", 6000, "Python")

    # === Exibir informações ===
    func.apresentar_informacoes()
    gerente.apresentar_informacoes()
    dev.apresentar_informacoes()

while True:
    menu = int(input("""
========================
        Aula 07
========================    

1. Exercicio 1
2. Exercicio 2
3. Exercicio 3
4. Desafio  
5. Sair  
                                   
Opção escolhida: """))
    
    if menu == 1:
        atividade01()
    elif menu == 2:
        atividade02()
    elif menu == 3:
        atividade03()
    elif menu == 4:
        desafio()
    elif menu == 5:
        print("Encerrando programa")
        break
