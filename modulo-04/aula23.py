import sqlite3

conexao = sqlite3.connect("bancos/estudos.db")
cursor = conexao.cursor()
cursor.execute("PRAGMA foreign_keys = ON")

menu = 10
while True:
    menu = int(input("""
========================
        Aula 23
========================    

1. Exercicio 1
2. Exercicio 2
3. Exercicio 3
4. Desafio  
5. Sair  
                                   
Opção escolhida: """))
    
    if menu == 1:
        CT1 = """
            CREATE TABLE IF NOT EXISTS categorias(
                id INT PRIMARY KEY,
                nome TEXT
            )
        """
        
        CT2 = """
            CREATE TABLE IF NOT EXISTS produtos(
                id INT PRIMARY KEY,
                nome TEXT,
                preco REAL,
                categoria_id INTEGER,
                FOREIGN KEY (categoria_id)
                REFERENCES categorias(id)
            )
        """
        
        cursor.execute(CT1)
        cursor.execute(CT2)
        
        insert_ct1 = """
            INSERT INTO categorias (id, nome) VALUES
            (1, 'Eletrônicos'),
            (2, 'Roupas'),
            (3, 'Alimentos');
        """
        
        insert_ct2 = """
            INSERT INTO produtos (id, nome, preco, categoria_id) VALUES
            (1, 'Notebook', 3500.00, 1),
            (2, 'Smartphone', 2200.00, 1),
            (3, 'Camiseta', 79.90, 2),
            (4, 'Calça Jeans', 149.90, 2),
            (5, 'Arroz 5kg', 32.50, 3);
        """
        
        cursor.execute(insert_ct1)
        cursor.execute(insert_ct2)
        conexao.commit()
        
        sql_produtos = """
            SELECT * FROM produtos
        """
        
        cursor.execute(sql_produtos)
        data_pr = cursor.fetchall()
        
        for id_pr, nome_pr, preco_pr, categoria_id_pr in data_pr:
            print(f"Id: {id_pr} | Nome: {nome_pr} | Preço: {preco_pr} | Categoria: {categoria_id_pr}")
        
#======================================================================================================   
    elif menu == 2:
        try:
            sql_error = """
                INSERT INTO produtos (id, nome, preco, categoria_id) VALUES
                (6, 'Fone', 60.00, 99)
            """
            
            cursor.execute(sql_error)
            
        except sqlite3.IntegrityError as erro:
            print(f"Erro: Categoria não existe. {erro}")
#======================================================================================================
    elif menu == 3:

        CT1_teste = """
            CREATE TABLE IF NOT EXISTS categorias_teste(
                id INT PRIMARY KEY,
                nome TEXT
            )
        """

        CT2_teste = """
            CREATE TABLE IF NOT EXISTS produtos_teste(
                id INT PRIMARY KEY,
                nome TEXT,
                preco REAL,
                categoria_id INTEGER,
                FOREIGN KEY (categoria_id)
                REFERENCES categorias_teste(id)
                ON DELETE CASCADE
            )
        """

        cursor.execute(CT1_teste)
        cursor.execute(CT2_teste)

        insert_cat_teste = """
            INSERT INTO categorias_teste (id, nome) VALUES
            (1, 'Eletrônicos'),
            (2, 'Roupas'),
            (3, 'Alimentos');
        """

        insert_prod_teste = """
            INSERT INTO produtos_teste (id, nome, preco, categoria_id) VALUES
            (1, 'Notebook', 3500.00, 1),
            (2, 'Smartphone', 2200.00, 1),
            (3, 'Camiseta', 79.90, 2),
            (4, 'Calça Jeans', 149.90, 2),
            (5, 'Arroz 5kg', 32.50, 3);
        """

        cursor.execute(insert_cat_teste)
        cursor.execute(insert_prod_teste)
        conexao.commit()

        print("==== Produtos ANTES da exclusão ====")
        cursor.execute("SELECT * FROM produtos_teste")
        data_antes = cursor.fetchall()

        for id_pr, nome_pr, preco_pr, categoria_id_pr in data_antes:
            print(f"Id: {id_pr} | Nome: {nome_pr} | Preço: {preco_pr} | Categoria: {categoria_id_pr}")

        cursor.execute("DELETE FROM categorias_teste WHERE id = 1")
        conexao.commit()

        print("\n==== Produtos DEPOIS da exclusão da categoria 1 ====")
        cursor.execute("SELECT * FROM produtos_teste")
        data_depois = cursor.fetchall()

        for id_pr, nome_pr, preco_pr, categoria_id_pr in data_depois:
            print(f"Id: {id_pr} | Nome: {nome_pr} | Preço: {preco_pr} | Categoria: {categoria_id_pr}")
#======================================================================================================
    elif menu == 4:
        CD = """
            CREATE TABLE IF NOT EXISTS departamento(
                id INTEGER PRIMARY KEY,
                nome TEXT
            )
        """
        CF = """
            CREATE TABLE IF NOT EXISTS funcionarios(
                id INTEGER PRIMARY KEY,
                nome TEXT,
                salario REAL,
                departamento_id INTEGER,
                FOREIGN KEY (departamento_id)
                REFERENCES departamento(id)
            )
        """
        
        cursor.execute(CD)
        cursor.execute(CF)
        
        insert_dep = """
            INSERT INTO departamento (id, nome) VALUES
            (1, 'Tecnologia'),
            (2, 'Recursos Humanos'),
            (3, 'Financeiro');
        """

        insert_func = """
            INSERT INTO funcionarios (id, nome, salario, departamento_id) VALUES
            (1, 'Carlos Silva', 6500.00, 1),
            (2, 'Fernanda Souza', 5800.00, 1),
            (3, 'Juliana Costa', 4200.00, 2),
            (4, 'Ricardo Alves', 4500.00, 2),
            (5, 'Patrícia Lima', 7200.00, 3);
        """
        
        cursor.execute(insert_dep)
        cursor.execute(insert_func)
        conexao.commit()
        
        sql_DF = """
            SELECT funcionarios.nome, funcionarios.salario, departamento.nome
            FROM funcionarios
            JOIN departamento
            ON funcionarios.departamento_id = departamento.id
            GROUP BY funcionarios.id
            ORDER BY departamento.id ASC
        """
        
        cursor.execute(sql_DF)
        data_DF = cursor.fetchall()
        
        for nome_df, salario_df, depnome_df in data_DF:
            print(f"Funcionário: {nome_df} | Salário: {salario_df} | Departamento: {depnome_df}")
            
        try:
            idDep_select = int(input("Digite o id de um departamento para inserir o funcionário: "))
            
            insert_newFunc = """
                INSERT INTO funcionarios (id, nome, salario, departamento_id) VALUES
                    (6, 'Kauan R. Martins', 6500.00, ?)
            """
            
            cursor.execute(insert_newFunc, (idDep_select,))
            conexao.commit()
            
        except sqlite3.IntegrityError as erro:
            print(f"Erro: Departamento não existe. {erro}")
            
        
        sql_DF = """
                    SELECT funcionarios.nome, funcionarios.salario, departamento.nome
                    FROM funcionarios
                    JOIN departamento
                    ON funcionarios.departamento_id = departamento.id
                    GROUP BY funcionarios.id
                    ORDER BY departamento.id ASC
                """
                
        cursor.execute(sql_DF)
        data_DF = cursor.fetchall()
                
        for nome_df, salario_df, depnome_df in data_DF:
            print(f"Funcionário: {nome_df} | Salário: {salario_df} | Departamento: {depnome_df}")
        
        
#======================================================================================================
    elif menu == 5:
        print("Encerrando programa")
        break

cursor.close()
conexao.close()