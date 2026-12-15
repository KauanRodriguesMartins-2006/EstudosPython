from atividade_01.produto import Produto
from atividade_02.aluno import Aluno
from atividade_02.professor import Professor
from atividade_03.modelos.cliente import Clientes
from atividade_03.modelos.produto import Produtos
from desafio.modelos.funcionario import Funcionario
from desafio.modelos.departamento import Departamento


def atividade_01():
    p1 = Produto("Leite liquido", 6.49)
    p2 = Produto("Café", 8.50)
    
    p1.exibir_dados()
    p2.exibir_dados()
    
def atividade_02():
    # === Criação de objetos ===
    aluno1 = Aluno("Ana Souza", 8.5)
    aluno2 = Aluno("Carlos Lima", 7.0)
    professor1 = Professor("Marina Costa", "Matemática")
    professor2 = Professor("Paulo Mendes", "Programação")

    # === Exibir dados ===
    print("Alunos")
    aluno1.exibir_dados()
    aluno2.exibir_dados()
    print("\nProfessores")
    professor1.exibir_dados()
    professor2.exibir_dados()
    
def atividade_03():
# === Criação de objetos ===
    cliente1 = Clientes("Ana Souza", "ana@email.com")
    cliente2 = Clientes("Carlos Lima", "carlos@email.com")
    produto1 = Produtos("Tv", 1588.99)
    produto2 = Produtos("Micro-ondas", 459.99)

    # === Exibir dados ===
    cliente1.exibir_dados()
    cliente2.exibir_dados()
    produto1.exibir_dados()
    produto2.exibir_dados()
    
def desafio():
    # === Criação de objetos ===
    dep1 = Departamento("TI")
    dep2 = Departamento("RH")

    func1 = Funcionario("Ana Souza", 4500, dep1)
    func2 = Funcionario("Carlos Lima", 3800, dep2)

    # === Exibir dados ===
    dep1.exibir_dados()
    dep2.exibir_dados()

    func1.exibir_dados()
    func2.exibir_dados()

while True:
    menu = int(input("""
========================
        Aula 11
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


