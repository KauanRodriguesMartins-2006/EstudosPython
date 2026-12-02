def atividade1():
    class Funcionario:
        empresa = 'Arch Tech'
        
        def __init__(self, nome, salario):
            self.nome = nome
            self.salario = salario
                    
        def __str__(self):
            return f"Nome: {self.nome} | Empresa: {self.empresa} | Salário: R${self.salario:.2f}"
                
        def __repr__(self):
            return f"Funcionario(nome={self.nome!r}, empresa={self.empresa!r}, salario={self.salario})"


    print("\n======= Parte 1 ======")
    funcionario1 = Funcionario("A", 8558.00)
    funcionario2 = Funcionario("B", 4896.00)
    funcionario3 = Funcionario("C", 12569.00)

    print(funcionario1)
    print(funcionario2)
    print(funcionario3)
    print("\n======= Parte 2 ======")
    print(funcionario1)
    print(funcionario2)
    print(funcionario3)

def atividade2():
    class Produto:
        categoria_padrao = 'Eletrônicos'
        
        def __init__(self, nome, preco, estoque):
            self.nome = nome
            self.preco = preco
                                
        def __str__(self):
            return f"Nome: {self.nome} | Preço: R${self.preco:.2f} | Categoria: {self.categoria_padrao}"
        
        def __repr__(self):
            return f"Produto(nome={self.nome!r}, categoria={self.categoria_padrao!r}, preco={self.preco})"
    

    print("\n======= Parte 1 ======")
    p1 = Produto("Teclado", 120.50, 10)
    p2 = Produto("Mouse", 45.90, 6)
    p3 = Produto("Monitor", 239.79, 8)
    
    print(p1)
    print(p2)
    print(p3)
    print("\n======= Parte 2 ======")
    print(p1)
    print(p2)
    print(p3)
    
def atividade3():
    class Aluno:
        escola = 'Carpe Diem'
        
        def __init__(self, nome, nota):
            self.nome = nome
            self.nota = nota
                                
        def __str__(self):
            return f"Nome: {self.nome} | Nota: R${self.nota} | Escola: {self.escola}"
        
        def __repr__(self):
            return f"Aluno(nome={self.nome!r}, nota={self.nota}, escola={self.escola!r})"
    

    print("\n======= Parte 1 ======")
    a1 = Aluno("A", 9.8)
    a2 = Aluno("B", 8.7)
    a3 = Aluno("C", 4.9)
    
    print(a1)
    print(a2)
    print(a3)
    print("\n======= Parte 2 ======")
    a1.escola = "Outra Escola"
    print(a1)
    print(a2)
    print(a3)
    
def atividade4():
    class Veiculo:
        quantidade_rodas = 4
        
        def __init__(self, marca, ano, modelo):
            self.marca = marca
            self.ano = ano  
            self.modelo = modelo
            
        def __str__(self):
            return f"Marca: {self.marca} | Ano: R${self.ano} | Modelo: {self.modelo} | Quantidade de rodas: {self.quantidade_rodas}"
                
        def __repr__(self):
            return f"Veiculo(marca={self.marca!r}, ano={self.ano}, modelo={self.modelo!r}, quantidade_rodas={self.quantidade_rodas})"
        
    print("\n======= Parte 1 ======")
    c1 = Veiculo("Toyota", 2020, "Corolla")
    c2 = Veiculo("Honda", 2018, "Civic")
    c3 = Veiculo("Volkswagen", 2022, "Gol")
        
    print(c1)
    print(c2)
    print(c3)
    c3.quantidade_rodas = 2
    print("\n======= Parte 2 ======")
    print(c1)
    print(c2)
    print(c3)
           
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
        atividade1()
    elif menu == 2:
        atividade2()
    elif menu == 3:
        atividade3()
    elif menu == 4:
        atividade4()
    elif menu == 5:
        print("Encerrando programa")
        break
