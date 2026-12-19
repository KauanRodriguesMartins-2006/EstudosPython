def atividade_01():
    with open("dados.txt", "w", encoding= "utf-8") as arquivo:
        arquivo.write("Olá como vai ?\n")
        arquivo.write("Meu nome é kauan\n")
        arquivo.write("Odeio quando colocam religião no meio de uma conversa sem necessidade\n")
        
    with open("dados.txt", "r", encoding= "utf-8") as arquivo:
        conteudo = arquivo.read()
        print(conteudo)
        
def atividade_02():
    class Gerenciador:
        def __enter__(self):
            print("Entrando no contexto")
            return self
        
        def __exit__(self, exc_type, exc, tb):
            print("Saindo do contexto")
            
    with Gerenciador():
        print("Executando operação")

def atividade_03():
    try:
        class Gerenciador:
            def __enter__(self):
                print("Entrando no contexto")
                return self
                
            def __exit__(self, exc_type, exc, tb):
                print("Saindo do contexto")
                    
        with Gerenciador():
            print("Executando operação")
            raise ValueError("Erro de valor")
    except ValueError as erro:
        print(f"Erro: {erro}")
        
def desafio():
    class GerenciadorArquivo:
        def __init__(self, arquivo, modo):
            self.arquivo = arquivo
            self.modo = modo
            
        def __enter__(self):
            self.arquivo = open(self.arquivo, self.modo, encoding= "utf-8")
            print("Arquivo aberto\n")
            return self.arquivo
        
        def __exit__(self, exc_type, exc, tb):
            self.arquivo.close()
            print("Arquivo fechado")
            
    # === Criação e leitura de arquivo ===
    try:
        with GerenciadorArquivo("registro.txt", "w") as f:
            f.write("Olá teste de arquivo01\n")
            f.write("Espero que funcione")
            
        with GerenciadorArquivo("registro.txt", "r") as f:
            conteudo = f.read()
            print(conteudo)
            raise ValueError("Erro de valor")
    except ValueError as erro:
        print(f"Erro: {erro}")
    
    
    
    

while True:  
    menu = int(input("""
========================
        Aula 13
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
