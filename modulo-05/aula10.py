def atividade_01():
    class Aluno:
        def __init__(self, nome, nota):
            self.nome = nome
            self.nota = nota
            
        def exibir_dados(self):
            print(f"Nome: {self.nome} | Nota: {self.nota}")
            
        def aumentar_valor(self, valor):
            if valor > 0 and (self.nota + valor) <= 10:
                self.nota += valor
            else:
                print("Valor inválido: precisa ser maior que 0 e a nota não pode passar de 10")
                
    aluno1 = Aluno("Ana Souza", 7.5)
    aluno2 = Aluno("Carlos Lima", 9.0)

    print("Antes")
    aluno1.exibir_dados()
    aluno2.exibir_dados()

    aluno1.aumentar_valor(1.5)   
    aluno2.aumentar_valor(2)     
    aluno2.aumentar_valor(-1)    
    aluno2.aumentar_valor(1)     

    print("\nDepois")
    aluno1.exibir_dados()
    aluno2.exibir_dados()
                
def atividade_02():
    class Funcionario:
        empresa = 'Empresa A'
        
        def __init__(self, nome):
            self.nome = nome
            
        @classmethod
        def alterar_empresa(cls, nova_empresa):
            cls.empresa = nova_empresa
            
    func1 = Funcionario("Ana Souza")
    func2 = Funcionario("Carlos Lima")

    
    print("Antes")
    print(f"{func1.nome} trabalha na {func1.empresa}")
    print(f"{func2.nome} trabalha na {func2.empresa}")

    Funcionario.alterar_empresa("Empresa B")

    print("\nDepois")
    print(f"{func1.nome} trabalha na {func1.empresa}")
    print(f"{func2.nome} trabalha na {func2.empresa}")
            
def atividade_03():
    class Matematica:
        @staticmethod
        def dobro(num):
            return num *2
        
        @staticmethod
        def quadrado(num):
            return num * num
        
        @staticmethod
        def eh_par(num):
            if num % 2 == 0:
                print("É par")
            else:
                print("É ímpar")
                
    print("Dobro")
    dobro = Matematica.dobro(8)
    print(dobro,"\n")
    
    print("Quadrado")
    quadrado = Matematica.quadrado(7)
    print(quadrado,"\n")            
              
    print("É par ?")
    eh_par = Matematica.eh_par(8945621)
    print(eh_par,"\n")     
    
def desafio():
    class Funcionario:
        empresa = 'Tech Solutions'       
        
        def __init__(self, nome, salario):
            self.nome = nome
            self.salario = salario
            
        def exibir_dados(self):
            print(f"Nome: {self.nome} | Salário: {self.salario} | Empresa: {self.empresa}")
            
        @classmethod
        def alterar_empresa(cls, nova_empresa):
            cls.empresa = nova_empresa
            
        @staticmethod
        def salario_valido(salario):
            return salario > 0
        
    # === Criação de objetos ===
    func1 = Funcionario("Ana Souza", 4500)
    func2 = Funcionario("Carlos Lima", 3800)

    # === Dados antes da alteração ===
    print("Antes")
    func1.exibir_dados()
    func2.exibir_dados()

    # === Alteração da empresa pelo método de classe ===
    Funcionario.alterar_empresa("Nova Tech")

    # === Dados depois da alteração ===
    print("\nDepois")
    func1.exibir_dados()
    func2.exibir_dados()

    # === Teste do método estático ===
    print("\nSalário válido?")
    print(Funcionario.salario_valido(2500))   
    print(Funcionario.salario_valido(-500))   
    
    
while True:
    menu = int(input("""
========================
        Aula 10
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
        atividade_02()
    elif menu == 3:
        atividade_03()
    elif menu == 4:
        desafio()
    elif menu == 5:
        print("Encerrando programa")
        break
