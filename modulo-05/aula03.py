while True:
    menu = int(input("""
========================
        Aula 03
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
                
            def __str__(self):
                return f"Nome: {self.nome} | Idade: {self.idade} | Cidade: {self.cidade}"
                        
        pessoa1 = Pessoa("Kauan", 20, "Camaçari")
        pessoa2 = Pessoa("Lucia", 21, "Salvador")
        
        print(pessoa1)
        print(pessoa2)
        
    elif menu == 2:
        class Produto:
            def __init__(self, nome, preco, estoque):
                self.nome = nome
                self.preco = preco
                self.estoque = estoque
                        
            def __str__(self):
                return f"Nome: {self.nome} | Preço: R${self.preco:.2f} | Estoque: {self.estoque}"
                        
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
        
        print(p1)
        print(p2)
        
        p1.vender(3)
        p2.adicionar_estoque(5)
        print("\n====== Pós alteração ======")
        print(p1)
        print(p2)
        
    elif menu == 3:
        class Funcionario:
            def __init__(self, nome, cargo, salario):
                self.nome = nome
                self.cargo = cargo
                self.salario = salario
                
            def __str__(self):
                return f"Nome: {self.nome} | Cargo: {self.cargo} | Salário: R${self.salario:.2f}"
            
            def __repr__(self):
                return f"Funcionario(nome={self.nome!r}, cargo={self.cargo!r}, salario={self.salario})"
                            
        funcionario1 = Funcionario("Daniel", "Desenvolvedor sênior", 16375.00)
        funcionario2 = Funcionario("Kauan", "Desenvolvedor sênior", 15480.00)
        
        print("=== str ===")
        print(funcionario1)
        print(funcionario2)
        print("=== repr ===")
        print(repr(funcionario1))
        print(repr(funcionario2))
        
    elif menu == 4:
        class Livro:
            def __init__(self, titulo, autor, ano, disponivel):
                self.titulo = titulo
                self.autor = autor
                self.ano = ano
                self.disponivel = disponivel
                
            def __str__(self):
                return f"Título: {self.titulo} | Autor: {self.autor} | Ano: {self.ano} | Disponível: {self.disponivel}"
            
            def __repr__(self):
                return f"Livro(Título={self.titulo!r}, Autor={self.autor!r}, Ano={self.ano}, Disponível: {self.disponivel!r})"
            
            def emprestar(self):
                if self.disponivel == "disponível":
                    self.disponivel = "indisponível"
                else:
                    print("O livro esta indisponível")
                    return
                
            def devolver(self):
                if self.disponivel == "indisponível":
                    self.disponivel = "disponível"
                else:
                    print("O livro esta disponível")
                    return
                
        livro1 = Livro("Dom Casmurro", "Machado de Assis", 1899, "disponível")
        livro2 = Livro("O Cortiço", "Aluísio Azevedo", 1890, "indisponível")

        print("--- Empréstimo ---")
        livro1.emprestar()
        print(livro1)

        livro2.emprestar()   

        print("--- Devolução ---")
        livro2.devolver()
        print(livro2)

        livro1.devolver()    

        print("--- print() x repr() ---")
        print(livro1)         
        print(repr(livro1))  
                
            
    elif menu == 5:
        print("Encerrando programa")
        break
