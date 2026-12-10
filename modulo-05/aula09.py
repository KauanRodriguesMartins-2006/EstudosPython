def atividade_01():
    class Processador:
        def __init__(self, modelo):
            self.modelo = modelo
            
    class MemoriaRam:
        def __init__(self, capacidade):
            self.capacidade = capacidade
            
    class Computador:
        def __init__(self, processador, memoria):
            self.processador = processador
            self.memoria = memoria
            
    processador = Processador("Intel Core i5")
    memoria = MemoriaRam("16 GB de RAM")
    computador = Computador(processador, memoria)
    
    print(computador.processador.modelo)
    print(computador.memoria.capacidade)
    
def atividade_02():
    class Livro:
        def __init__(self, titulo, autor):
            self.titulo = titulo
            self.autor = autor
            
        def __str__(self):
            return f"Título: {self.titulo} | Autor: {self.autor}"
            
    class Biblioteca:
        def __init__(self, livros):
            self.livros = livros
            
        def listas_livros(self):
            for livro in self.livros:
                print(livro)

    livros = [
        Livro("Dom Casmurro", "Machado de Assis"),
        Livro("Grande Sertão: Veredas", "João Guimarães Rosa"),
        Livro("A Hora da Estrela", "Clarice Lispector"),
        Livro("Capitães da Areia", "Jorge Amado"),
        Livro("Torto Arado", "Itamar Vieira Junior"),
    ]
    
    biblioteca = Biblioteca(livros)
    biblioteca.listas_livros()
    
def atividade_03():
    class Produto:
        def __init__(self, nome, preco):
            self.nome = nome
            self.preco = preco
            
        def __str__(self):
            return f"Nome: {self.nome} | Preço: {self.preco}"
        
    class Pedido:
        def __init__(self, produtos):
            self.produtos = produtos
            
        def listas_produtos(self):
            for produto in self.produtos:
                print(produto)
                
        def calcular_total(self):
            return sum(produto.preco for produto in self.produtos)  
        
    pedido = Pedido([
        Produto("Café", 18.5),
        Produto("Pão de queijo", 6.0),
        Produto("Suco", 9.9),
    ])
    
    pedido.listas_produtos()
    print(f"Total: R${pedido.calcular_total():.2f}")
    
def desafio():
    class Processador:
        def __init__(self, modelo):
            self.modelo = modelo
            
        def exibir_informacoes(self):
            print(f"Processador: {self.modelo}")
        
    class MemoriaRam:
        def __init__(self, capacidade):
            self.capacidade = capacidade
            
        def exibir_informacoes(self):
            print(f"Memória RAM: {self.capacidade}")
       
    class Armazenamento:
        def __init__(self, capacidade):
            self.capacidade = capacidade
            
        def exibir_informacoes(self):
            print(f"Armazenamento: {self.capacidade}")
        
    class Computador:
        def __init__(self, processador, memoria, armazenamento):
            self.processador = processador
            self.memoria = memoria
            self.armazenamento = armazenamento
            
        def exibir_configuracoes(self):
            self.processador.exibir_informacoes()
            self.memoria.exibir_informacoes()
            self.armazenamento.exibir_informacoes()
            
        def ligar(self):
            print("Ligando o computador...")
            self.exibir_configuracoes()
        
    pc_estudos = Computador(
    Processador("Intel Core i3-12100"),
    MemoriaRam("8 GB"),
    Armazenamento("256 GB SSD")
    )

    # Computador 2: mais potente, para jogos
    pc_gamer = Computador(
        Processador("AMD Ryzen 7 5700X"),
        MemoriaRam("32 GB"),
        Armazenamento("2 TB SSD")
    )

    print("=== PC de Estudos ===")
    pc_estudos.exibir_configuracoes()
    print()
    pc_estudos.ligar()

    print("\n=== PC Gamer ===")
    pc_gamer.exibir_configuracoes()
    print()
    pc_gamer.ligar()
    
while True:
    menu = int(input("""
========================
        Aula 09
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
