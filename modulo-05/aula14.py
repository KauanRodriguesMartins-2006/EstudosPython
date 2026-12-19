def atividade_01():
    frutas = ["Maçã", "Banana", "Uva", "Morango", "Manga"]
    
    iterar = iter(frutas)
    
    print(next(iterar))
    print(next(iterar))
    print(next(iterar))
     
    print("\n=== Elementos restantes ===")
    
    for i in iterar:
        print(i)

def atividade_02():
#     Atividade 2 — Criando um iterador personalizado
# Crie uma classe chamada Contador.

# Ela deverá:
# - Receber um número limite no construtor.
# - Começar a contagem em 1.
# - Implementar __iter__().
# - Implementar __next__().
# - Retornar os números até alcançar o limite.
# - Gerar StopIteration quando terminar.
    class Contador:
        def __init__(self, limite):
            self.numero = 0
            self.limite = limite
            
        def __iter__(self):
            return self
        
        def __next__(self):
            if self.numero < self.limite:
                self.numero += 1
                return self.numero
            raise StopIteration("Problema com a iteração do objeto")
        
    try:
        contador = Contador(5)
        
        print(next(contador))
        print(next(contador))
        print(next(contador))
        print(next(contador))
        print(next(contador))
        print(next(contador))
        
    except StopIteration as error:
        print(f"Erro: {error}")
        
def atividade_03():
    def gerar_pares(limite):
        for n in range(limite):
            if n % 2 == 0:
                yield n
                
    for par in gerar_pares(70):
        print(par)
        
def desafio():
    class GeradorNumeros:
        def __init__(self, inicial, final):
            self.inicial = inicial
            self.final = final
            
        def gerar(self):
            selecao = int(input("1. Número pares\n2. Números ímpares\nEscolha: "))
            print("\n=== Números ===")
        
            if selecao == 1:
                for n in range(self.inicial, self.final +1):
                     if n % 2 == 0:
                        yield n
            elif selecao == 2:
                for n in range(self.inicial, self.final +1):
                    if n % 2 == 1:
                        yield n
                        
    gerador = GeradorNumeros(2, 59)
    
    for num in gerador.gerar():
        print(num)
                                            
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
