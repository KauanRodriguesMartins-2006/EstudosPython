while True:
    menu = int(input("""
========================
        Aula 02
========================    

1. Exercicio 1
2. Exercicio 2
3. Exercicio 3
4. Desafio  
5. Sair  
                                   
Opção escolhida: """))
    
    if menu == 1:
        class Pessoa:
            def __init__(self, nome, idade):
                self.nome = nome
                self.idade = idade
                
            def apresentar(self):
                print(f"Olá meu nome é {self.nome}.")
                
            def aniversario(self):
                self.idade += 1
                
        pessoa1 = Pessoa("Kauan", 20)
        pessoa2 = Pessoa("Lucia", 21)
        
        print(f"Nome: {pessoa1.nome} | Idade: {pessoa1.idade} ")
        print(f"Nome: {pessoa2.nome} | Idade: {pessoa2.idade} ")
        print('=================')
        pessoa1.apresentar()
        pessoa1.aniversario()
        pessoa2.apresentar()
        print("\n====== Pós alteração ======\n")
        print(f"Nome: {pessoa1.nome} | Idade: {pessoa1.idade} ")
        print(f"Nome: {pessoa2.nome} | Idade: {pessoa2.idade} ")
        
    elif menu == 2:
        class Calculadora:
            def somar(self, num1, num2):
                return num1 + num2
            
            def subtrair(self, num1, num2):
                return num1 - num2
            
            def multiplicar(self, num1, num2):
                return num1 * num2
            
            def dividir(self, num1, num2):
                try:
                    return num1 / num2
                except ZeroDivisionError:
                    print("Não se pode dividir por 0")
                    
        calc = Calculadora()
        
        print(calc.somar(754, 827))
        print(calc.subtrair(8555, 1581))
        print(calc.multiplicar(50, 23))
        print(f"{calc.dividir(78, 14):.2f}")
        
    
    elif menu == 3:
        class Produto:
            def __init__(self, nome, preco, estoque):
                self.nome = nome
                self.preco = preco
                self.estoque = estoque
                
            def exibir_informacoes(self):
                print(f"\nNome: {self.nome} | Preço: R${self.preco:.2f} | Estoque: {self.estoque}")
                
            def adicionar_estoque(self, quantidade):
                self.estoque += quantidade
            
            def vender(self, quantidade):
                if self.estoque == 0:
                    print("item não disponivel em estoque")
                    return 
                if quantidade > self.estoque:
                        print(f"Estoque insuficiente. Disponível:{self.estoque}")
                        return
                else:
                    self.estoque -= quantidade
                    
        p1 = Produto("Teclado", 120.50, 10)
        p2 = Produto("Mouse", 45.90, 0)

        p1.exibir_informacoes()
        p2.exibir_informacoes()

        p1.adicionar_estoque(5)
        p2.adicionar_estoque(3)
        print("\n====== Pós alteração ======")
        p1.exibir_informacoes()
        p2.exibir_informacoes()

        p1.vender(4)
        p2.vender(3)
        print("\n====== Pós alteração ======")
        p1.exibir_informacoes()
        p2.exibir_informacoes()

        p2.vender(2) 
        print("\n====== Pós alteração ======")  
        p2.exibir_informacoes()
                
            
    elif menu == 4:
        class ContaBancaria:
            def __init__(self, titular, numero_conta, saldo):
                self.titular = titular
                self.numero_conta = numero_conta
                self.saldo = saldo
                
            def consultar_saldo(self):
                print(f"O saldo da conta é: {self.saldo}")
                
            def depositar(self, valor):
                if valor <= 0:
                    print("Não se pode depositar 0 ou um valor menor")
                    return
                self.saldo += valor

            def sacar(self, valor):
                if valor <= 0:
                    print("Não se pode sacar 0 ou um valor menor")
                    return
                if valor > self.saldo:
                    print(f"Saldo insuficiente. Disponível: R${self.saldo:.2f}")
                    return
                self.saldo -= valor
                    
        def titulo(texto):
            print(f"\n{'=' * 40}\n{texto}\n{'=' * 40}")


        conta1 = ContaBancaria("Ana", "001", 500)
        conta2 = ContaBancaria("Bruno", "002", 0)

        titulo("1. Saldo inicial")
        conta1.consultar_saldo()
        conta2.consultar_saldo()

        titulo("2. Depósitos (Ana +200 | Bruno +100)")
        conta1.depositar(200)
        conta2.depositar(100)
        conta1.consultar_saldo()
        conta2.consultar_saldo()

        titulo("3. Saques (Ana -150 | Bruno -30)")
        conta1.sacar(150)
        conta2.sacar(30)
        conta1.consultar_saldo()
        conta2.consultar_saldo()

        titulo("4. Saque maior que o saldo (Bruno -1000)")
        conta2.sacar(1000)
        conta2.consultar_saldo()

        titulo("5. Valores inválidos (Ana: depósito 0 e saque -50)")
        conta1.depositar(0)
        conta1.sacar(-50)
        conta1.consultar_saldo()

        titulo("6. Saldos finais (cada conta é independente)")
        conta1.consultar_saldo()
        conta2.consultar_saldo()
            
    elif menu == 5:
        print("Encerrando programa")
        break
