def atividade_01():
    class Cachorro:
        def fazer_som(self):
            print("AU-AU")
            
    class Gato:
        def fazer_som(self):
            print("MIAU")
            
    class Passaro:
        def fazer_som(self):
            print("PIU")
    
    cachorro = Cachorro()
    gato = Gato()
    passaro = Passaro()
            
    objetos = [cachorro, gato, passaro]
    
    for objeto in objetos:
        objeto.fazer_som()
        
def atividade_02():
    class Retangulo:
        def __init__(self, largura, altura):
            self.largura = largura
            self.altura = altura
            
        def calcular_area(self):
            return self.largura * self.altura
            
    class Quadrado:
        def __init__(self, lado):
            self.lado = lado
            
        def calcular_area(self):
            return self.lado * self.lado
        
    class Circulo:
        def __init__(self, raio):
            self.raio = raio
            
        def calcular_area(self):
            return 3.14159 * (self.raio * self.raio)
    
    retangulo = Retangulo(5, 3)
    quadrado = Quadrado(8)
    circulo = Circulo(6)
    
    medida = [retangulo, quadrado, circulo]
    
    for medidas in medida:
        print(medidas.calcular_area())
        
def atividade_03():
    class Funcionario:
        def __init__(self, nome, salario):
            self.nome = nome
            self.salario = salario
            
        def calcular_bonus(self):
            return self.salario * 0.05
        
    class Gerente(Funcionario):
        def __init__(self, nome, salario):
            super().__init__(nome, salario)
            
            
        def calcular_bonus(self):
            return self.salario * 0.20
        
    class Desenvolvedor(Funcionario):
        def __init__(self, nome, salario):
            super().__init__(nome, salario)
            
        def calcular_bonus(self):
            return self.salario * 0.10
       
    # === Criação de objetos ===
    func1 = Funcionario("Carlos Lima", 3000)
    func2 = Funcionario("Marina Costa", 2500)
    gerente1 = Gerente("Ana Souza", 8000)
    gerente2 = Gerente("Paulo Mendes", 10000)
    dev1 = Desenvolvedor("Bruno Alves", 6000)
    dev2 = Desenvolvedor("Diego Rocha", 4500)

    # === Lista com todos ===
    funcionarios = [func1, func2, gerente1, gerente2, dev1, dev2]

    # === Exibir nome e bônus ===
    for funcionario in funcionarios:
        print(f"{funcionario.nome} | Bônus: R$ {funcionario.calcular_bonus():.2f}")
        
def desafio():
    class CartaoCredito:
        def processar_pagamento(self, valor):
            print(f"Pagamento de R${valor:.2f} via cartão de credito executado com successo")
            
    class Pix:
        def processar_pagamento(self, valor):
            print(f"Pagamento de R${valor:.2f} via pix executado com successo")
            
    class Boleto:
        def processar_pagamento(self, valor):
            print(f"Pagamento de R${valor:.2f} via boleto executado com successo")
        
    # === Criação de objetos ===
    cartao = CartaoCredito()
    pix = Pix()
    boleto = Boleto()

    # === Lista com todos ===
    pagamentos = [cartao, pix, boleto]

    # === Processar o mesmo valor em cada forma de pagamento ===
    for pagamento in pagamentos:
        pagamento.processar_pagamento(150)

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
