def atividade_01():
    try:
        num1 = int(input("Digite o primeiro número: "))
        num2 = int(input("Digite o segundo número: "))
        
        resultado = num1 + num2
        
        print(f"\nPrimeiro número: {num1}\nSegundo número: {num2}\nResultado da soma: {resultado}")
    except ValueError:
        print("Erro: digite somente números.")
        
def atividade_02(num1, num2):
    try:
        if not isinstance(num1, (int,float)) or not isinstance(num2, (int,float)):
            raise TypeError("Os dois valores precisam ser números.")
            
        if num1 == 0 or num2 == 0:
            raise ZeroDivisionError("Nenhum dos números pode ser 0")
        
        resultado = num1 / num2
            
    except ZeroDivisionError as erro:
        print(f"Erro de divisão: {erro}")
    
    except TypeError as erro:
        print(f"Erro de tipo: {erro}")
        
    else:
        print(f"O resultado da conta é: {resultado:.2f}")
        
    finally:
        print("Operação encerrada")
        
def atividade_03():
    class Usuario:
        def __init__(self, nome, idade):
            self.nome = nome
            self.idade = idade
            
        def validar_idade(self):
            if self.idade < 0:
                raise ValueError("Idade não pode ser negativa")
            
    usuario = Usuario("a",-1)
    
    try:
        if not usuario.validar_idade():
            print(f"||Nome: {usuario.nome}\n||Idade: {usuario.idade}")
    except ValueError as erro:
        print(f"Erro: {erro}")
        
def desafio():
    class ContaBancaria:
        def __init__(self, titular, saldo):
            if saldo < 0:
                raise ValueError("O saldo inicial não pode ser negativo")
            self.titular = titular
            self.saldo = saldo
            
        def consultar_saldo(self):
            print(f"O saldo do títular {self.titular} é: {self.saldo} ")
            
        def depositar(self,valor):
            if valor > 0:
                self.saldo+= valor
            else:
                raise ValueError("valor precisa ser maior que 0")
                
                
        def sacar(self, valor_sacar):
            if valor_sacar <= 0:
                raise ValueError("valor precisa ser maior que 0")
            elif valor_sacar > self.saldo:
                raise ValueError("Saldo insuficiente")
            else:
                self.saldo -= valor_sacar 
                
    # === Criação de objetos válidos ===
    conta1 = ContaBancaria("Ana Souza", 1000)
    conta2 = ContaBancaria("Carlos Lima", 500)

    # === Criação de conta com saldo inicial inválido ===
    try:
        conta3 = ContaBancaria("Bruno Alves", -100)   # inválido: saldo negativo
        print("Conta criada com sucesso")
    except ValueError as erro:
        print(f"Erro: {erro}")

    try:
        conta4 = ContaBancaria("Marina Costa", 0)     # válido: zero é permitido
        print("Conta criada com sucesso")
    except ValueError as erro:
        print(f"Erro: {erro}")

    # === Consulta inicial ===
    conta1.consultar_saldo()
    conta2.consultar_saldo()

    # === Depósitos ===
    try:
        conta1.depositar(250)       # válido
        print("Depósito realizado com sucesso")
    except ValueError as erro:
        print(f"Erro: {erro}")

    try:
        conta2.depositar(-50)       # inválido: negativo
        print("Depósito realizado com sucesso")
    except ValueError as erro:
        print(f"Erro: {erro}")

    try:
        conta2.depositar(0)         # inválido: zero
        print("Depósito realizado com sucesso")
    except ValueError as erro:
        print(f"Erro: {erro}")

    try:
        conta2.depositar("abc")     # inválido: não é número
        print("Depósito realizado com sucesso")
    except ValueError as erro:
        print(f"Erro: {erro}")
    except TypeError as erro:
        print(f"Erro de tipo: {erro}")

    # === Saques ===
    try:
        conta1.sacar(300)           # válido
        print("Saque realizado com sucesso")
    except ValueError as erro:
        print(f"Erro: {erro}")

    try:
        conta2.sacar(0)             # inválido: zero
        print("Saque realizado com sucesso")
    except ValueError as erro:
        print(f"Erro: {erro}")

    try:
        conta2.sacar(900)           # inválido: maior que o saldo
        print("Saque realizado com sucesso")
    except ValueError as erro:
        print(f"Erro: {erro}")

    # === Consulta final ===
    conta1.consultar_saldo()
    conta2.consultar_saldo()
        
while True:
    menu = int(input("""
========================
        Aula 12
========================    

1. Exercicio 1
2. Exercicio 2
3. Exercicio 3
4. Desafio  
5. Sair  
                                   
Opção escolhida: """))
    
    if menu == 1:
        atividade_01()
    elif menu == 2:
        atividade_02(8, 5)
    elif menu == 3:
        atividade_03()
    elif menu == 4:
        desafio()
    elif menu == 5:
        print("Encerrando programa")
        break
