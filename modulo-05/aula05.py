def Atividade01():
    class Pessoa:
        def __init__(self, nome, idade, cpf):
            self.nome = nome
            self._idade = idade
            self.__cpf = cpf
            
        def exibir_informação(self):
                print(f"Nome: {self.nome} | Idade: {self._idade} | Cpf: {self.__cpf}")

    # === Criação de objeto ===
    pessoa1 = Pessoa("a", 20, "123.856.977-21")
    pessoa2 = Pessoa("b", 25, "751.657.555-58")
    # === Print de objeto ===
    pessoa1.exibir_informação()
    pessoa2.exibir_informação()
    
def Atividade02():
    class Produto:
        def __init__(self, nome, preco, estoque):
            self.nome = nome
            self.__preco = preco
            self.__estoque = estoque
            
        def consultar_preco(self):
           print(f"O preço deste produto é: {self.__preco}")
    
        def consultar_estoque(self):
            print(f"A quantidade de itens disponíveis é: {self.__estoque}")
            
        def alterar_preco(self, novo_preco):
            if novo_preco > 0:
                self.__preco = novo_preco
            else:
                print("Preço precisar ser maior que 0")
                
        def adicionar_estoque(self, quantidade):
            if quantidade >= 0:
                self.__estoque += quantidade
            else:
                print("Quantidade a ser adicionada no estoque precisar ser positiva")
        
        def __str__(self):
            return f"Nome:{self.nome} | Preço: R${self.__preco:.2f} | Estoque: {self.__estoque}"
    
    # === Criação de objeto ===
    produto1 = Produto("Tv", 1588.99, 55)
    produto2 = Produto("Micro-ondas", 459.99, 62)
    # === Print de objeto ===
    print(produto1)
    print(produto2)
    # === Teste de metodos ===
    produto1.consultar_preco()
    produto2.consultar_estoque()
    
    produto2.alterar_preco(389.79) 
    produto1.adicionar_estoque(78)     
    # === Print de objeto ===    
    print(produto1)
    print(produto2)   
    
def Atividade03():
    class Funcionario:
        def __init__(self, nome, cargo, salario):
            self.nome = nome
            self._cargo = cargo
            self.__salario = salario
            
        def consultar_salario(self):
            print(f"O salário do funcionario é: {self.__salario} ")
            
        def aumentar_salario(self, aumento):
            if aumento > 0:
                self.__salario += aumento
            else:
                print("Aumento precisa ser maior que 0")
                
        def exibir_informação(self):
            print(f"Nome: {self.nome} | Cargo: {self._cargo} | Salário: {self.__salario}") 
            
    # === Criação de objeto ===
    func1 = Funcionario("Ana Souza", "Desenvolvedora", 4500.00)
    func2 = Funcionario("Carlos Lima", "Analista de Dados", 3800.00)

    # === Exibir informações ===
    func1.exibir_informação()
    func2.exibir_informação()
    print("\n")
    # === Teste de métodos ===
    func1.consultar_salario()

    func1.aumentar_salario(500)    # aumento válido
    func2.aumentar_salario(-100)   # inválido: deve mostrar a mensagem de erro

    # === Exibir informações depois dos testes ===
    func1.exibir_informação()
    func2.exibir_informação()  
    
def desafio():
    class ContaBancaria:
        def __init__(self, titular, saldo):
            self.titular = titular
            self.__saldo = saldo
            
        def consultar_saldo(self):
            print(f"O saldo do títular {self.titular} é: {self.__saldo} ")
            
        def depositar(self,valor):
            if valor > 0:
                self.__saldo+= valor
            else:
                print("valor precisa ser maior que 0")
                
        def sacar(self, valor_sacar):
            if valor_sacar <= 0:
                print("Valor precisa ser maior que 0")
            elif valor_sacar > self.__saldo:
                print("Saldo insuficiente")
            else:
                self.__saldo -= valor_sacar
                
    # === Criação de objeto ===
    conta1 = ContaBancaria("Ana Souza", 1000)
    conta2 = ContaBancaria("Carlos Lima", 500)

    # === Consulta inicial ===
    conta1.consultar_saldo()
    conta2.consultar_saldo()

    # === Teste de depósito ===
    conta1.depositar(250)      # válido
    conta2.depositar(100)      # válido
    conta2.depositar(-50)      # inválido: negativo
    conta2.depositar(0)        # inválido: zero

    # === Teste de saque ===
    conta1.sacar(300)          # válido
    conta2.sacar(200)          # válido
    conta2.sacar(0)            # inválido: zero
    conta2.sacar(-20)          # inválido: negativo
    conta2.sacar(900)          # inválido: maior que o saldo

    # === Consulta final ===
    conta1.consultar_saldo()
    conta2.consultar_saldo()
    
while True:
    menu = int(input("""
========================
        Aula 05
========================    

1. Exercicio 1
2. Exercicio 2
3. Exercicio 3
4. Desafio  
5. Sair  
                                   
Opção escolhida: """))
    
    if menu == 1:
        Atividade01()
    elif menu == 2:
        Atividade02()
    elif menu == 3:
        Atividade03()
    elif menu == 4:
        desafio()
    elif menu == 5:
        print("Encerrando programa")
        break
