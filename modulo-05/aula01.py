while True:
    menu = int(input("""
========================
        Aula 08
========================    

1. Exercicio 1
2. Exercicio 2
3. Exercicio 3
4. Desafio  
5. Sair  
                                   
Opção escolhida: """))
    
    if menu == 1:
        class Pessoa:
            def __init__(self, nome, idade, cidade):
                self.nome = nome
                self.idade = idade
                self.cidade = cidade
                
        pessoa1 = Pessoa("Kauan", 20, "Camaçari")
        pessoa2 = Pessoa("Lucia", 21, "Salvador")
        
        print(f"Nome: {pessoa1.nome} | Idade: {pessoa1.idade} | Cidade: {pessoa1.cidade}")
        print(f"Nome: {pessoa2.nome} | Idade: {pessoa2.idade} | Cidade: {pessoa2.cidade}")
        
    elif menu == 2:
        class Produto:
            def __init__(self, nome, preco, estoque):
                self.nome = nome
                self.preco = preco
                self.estoque = estoque
                
        produto1 = Produto("Mouse", 45.99, 56)
        produto2 = Produto("Teclado", 84.99, 32)
        produto3 = Produto("Notebook", 2256.89, 20)
        
        print(f"Nome: {produto1.nome} | Preço: {produto1.preco} | Estoque: {produto1.estoque}")
        print(f"Nome: {produto2.nome} | Preço: {produto2.preco} | Estoque: {produto2.estoque}")
        print(f"Nome: {produto3.nome} | Preço: {produto3.preco} | Estoque: {produto3.estoque}")
        
        produto3.preco = 1865.99
        produto1.estoque = 48
        print("\n====== Pós alteração ======\n")
        
        print(f"Nome: {produto1.nome} | Preço: {produto1.preco} | Estoque: {produto1.estoque}")
        print(f"Nome: {produto2.nome} | Preço: {produto2.preco} | Estoque: {produto2.estoque}")
        print(f"Nome: {produto3.nome} | Preço: {produto3.preco} | Estoque: {produto3.estoque}")
        
        
    elif menu == 3:
        class Funcionario:
            def __init__(self, nome, cargo, salario):
                self.nome = nome
                self.cargo = cargo
                self.salario = salario
                
        funcionario1 = Funcionario("Daniel", "Desenvolvedor sênior", 16375.00)
        funcionario2 = Funcionario("Kauan", "Desenvolvedor sênior", 15480.00)
        
        print(f"Nome: {funcionario1.nome} | Cargo: {funcionario1.cargo} | Salário: R${funcionario1.salario:.2f}")
        print(f"Nome: {funcionario2.nome} | Cargo: {funcionario2.cargo} | Salário: R${funcionario2.salario:.2f}")
        
        funcionario2.salario = 16200.00
        
        print("\n====== Pós alteração ======\n")
        
        print(f"Nome: {funcionario1.nome} | Cargo: {funcionario1.cargo} | Salário: R${funcionario1.salario:.2f}")
        print(f"Nome: {funcionario2.nome} | Cargo: {funcionario2.cargo} | Salário: R${funcionario2.salario:.2f}")
        
    elif menu == 4:
        class ContaBancaria:
            def __init__(self, titular, numero_conta, saldo):
                self.titular = titular
                self.numero_conta = numero_conta
                self.saldo = saldo
                
        CB1 = ContaBancaria("Kauan", 4736251, 35589.78)
        CB2 = ContaBancaria("Daniel", 8293761, 38328.95)
        
        print(f"Nome: {CB1.titular} | Número da conta: {CB1.numero_conta} | Saldo: R${CB1.saldo:.2f}")
        print(f"Nome: {CB2.titular} | Número da conta: {CB2.numero_conta} | Saldo: R${CB2.saldo:.2f}")
        CB2.saldo = 36556.97
        
        print("\n====== Pós alteração ======\n")
        
        print(f"Nome: {CB1.titular} | Número da conta: {CB1.numero_conta} | Saldo: R${CB1.saldo:.2f}")
        print(f"Nome: {CB2.titular} | Número da conta: {CB2.numero_conta} | Saldo: R${CB2.saldo:.2f}")

    elif menu == 5:
        print("Encerrando programa")
        break
