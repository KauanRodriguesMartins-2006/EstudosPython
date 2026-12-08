def atividade01():
    class Pessoa:
        def __init__(self, nome, idade):
            self.__nome = nome
            self.__idade = idade
            
        def get_nome(self):
            return self.__nome
        
        def get_idade(self):
            return self.__idade
        
        def set_idade(self, nova_idade):
            if nova_idade > 0:
                self.__idade = nova_idade
            else:
                print("A nova idade precisa ser maior que 0")
            
    # === Criação de objeto === 
    pessoa1 = Pessoa("A", 19)
    pessoa2 = Pessoa("B", 20)
    # === Consultas e alterações ===
    print(pessoa1.get_nome())
    print(pessoa1.get_idade())
    print(pessoa2.get_nome())
    print(pessoa2.get_idade())
    
    pessoa2.set_idade(21)
    
    # === Print de objeto ===
    print("\nAlterações")
    print(pessoa2.get_nome())
    print(pessoa2.get_idade())
    
    pessoa1.set_idade(20)
    # === Print de objeto ===
    print("\nAlterações")
    print(pessoa1.get_nome())
    print(pessoa1.get_idade())
    
def atividade02():
    class Produto:
        def __init__(self,nome, preco):
            self.__nome = nome
            self.__preco = preco
            
        @property
        def nome(self):
            return self.__nome
                
        @property
        def preco(self):
            return self.__preco
                
        @preco.setter
        def preco(self, novo_preco):
            if novo_preco > 0:
                self.__preco = novo_preco
            else:
                print("O novo preço precisa ser maior que 0")
    
    # === Criação de objeto === 
    produto1 = Produto("A", 75.79)
    produto2 = Produto("B", 45.99)
    # === Consultas e alterações ===
    print(produto1.nome)
    print(produto1.preco)
    print(produto2.nome)
    print(produto2.preco)
    
    produto2.preco = 21
    
    # === Print de objeto ===
    print("\nAlterações")
    print(produto2.nome)
    print(produto2.preco)
    
    produto1.preco = 20
    # === Print de objeto ===
    print("\nAlterações")
    print(produto1.nome)
    print(produto1.preco)
    
def atividade03():
    class Funcionario:
        def __init__(self, nome, salario):
            self.__nome = nome
            self.__salario = salario
            
        @property
        def nome(self):
            return self.__nome
                        
        @property
        def salario(self):
            return self.__salario
                        
        @salario.setter
        def salario(self, novo_salario):
            if novo_salario > 0:
                self.__salario = novo_salario
            else:
                print("O novo salário precisa ser maior que 0")
                
    # === Criação de objeto ===
    func1 = Funcionario("Ana Souza", 3500.00)
    func2 = Funcionario("Carlos Lima", 2800.50)

    # === Consultas antes das alterações ===
    print(func1.nome)
    print(func1.salario)
    print(func2.nome)
    print(func2.salario)

    # === Alteração válida ===
    func2.salario = 3000

    print("\nAlterações")
    print(func2.nome)
    print(func2.salario)

    # === Alterações inválidas ===
    func1.salario = -100    
    func1.salario = 0       

    print("\nAlterações")
    print(func1.nome)
    print(func1.salario)    

    # === Alteração válida ===
    func1.salario = 4000

    print("\nAlterações")
    print(func1.nome)
    print(func1.salario)
                
def desafio():
    class ContaBancaria:
        def __init__(self, titular, saldo):
            self.__titular = titular
            self.__saldo = saldo
          
        @property
        def titular(self):
            return self.__titular
                                
        @property
        def saldo(self):
            return self.__saldo
                                
        @saldo.setter
        def saldo(self, novo_saldo):
            if novo_saldo >= 0:
                self.__saldo = novo_saldo
            else:
                print("O novo saldo precisa ser maior ou igual a 0")
                
    # === Criação de objeto ===
    conta1 = ContaBancaria("Ana Souza", 1000)
    conta2 = ContaBancaria("Carlos Lima", 500)

    # === Consultas ===
    print(conta1.titular)
    print(conta1.saldo)
    print(conta2.titular)
    print(conta2.saldo)

    # === Alteração válida na conta1 ===
    conta1.saldo = 1500

    print("\nAlterações na conta1")
    print(conta1.titular)
    print(conta1.saldo)
    print(conta2.titular)
    print(conta2.saldo)     

    # === Alteração inválida na conta2 ===
    conta2.saldo = -50     

    print("\nAlterações na conta2")
    print(conta2.titular)
    print(conta2.saldo)     

    # === Alteração válida na conta2 ===
    conta2.saldo = 0

    print("\nAlterações na conta2")
    print(conta2.titular)
    print(conta2.saldo)
    print(conta1.titular)
    print(conta1.saldo)     
        
while True:
    menu = int(input("""
========================
        Aula 06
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
