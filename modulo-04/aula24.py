import sqlite3

conexao = sqlite3.connect("bancos/estudos.db")
cursor = conexao.cursor()
menu = 10
while True:
    menu = int(input("""
========================
        Aula 24
========================    

1. Exercicio 1
2. Exercicio 2
3. Exercicio 3
4. Desafio  
5. Sair  
                                   
Opção escolhida: """))
    
    if menu == 1:
        # sql_CV = """
        #     CREATE VIEW view_usuarios_pedidos AS
        #     SELECT usuarios.nome, pedidos.produto
        #     FROM usuarios
        #     JOIN pedidos
        #     ON usuarios.id = pedidos.usuario_id
        # """
        
        # cursor.execute(sql_CV)
        
        sql = """
            SELECT * FROM view_usuarios_pedidos
        """
        
        cursor.execute(sql)
        data_CV = cursor.fetchall()
        
        for i in data_CV:
            print(i)
        
    elif menu == 2:
        # sql_LJCV = """
        #     CREATE VIEW view_usuarios_pedidos_completos AS
        #     SELECT usuarios.nome, pedidos.produto
        #     FROM usuarios
        #     LEFT JOIN pedidos
        #     ON usuarios.id = pedidos.usuario_id
        # """
        
        # cursor.execute(sql_LJCV)
        
        sql_LJ = """
            SELECT * FROM view_usuarios_pedidos_completos
        """
        
        cursor.execute(sql_LJ)
        data_LJCV = cursor.fetchall()
        
        for i in data_LJCV:
            print(i)
        
    elif menu == 3:
        # sql_VC = """
        #     CREATE VIEW view_total_pedidos AS
        #     SELECT usuarios.nome, COUNT(pedidos.id) AS quantidade
        #     FROM usuarios
        #     LEFT JOIN pedidos
        #     ON usuarios.id = pedidos.usuario_id
        #     GROUP BY usuarios.id
        # """
        
        # cursor.execute(sql_VC)
        
        sql_SVC = """
            SELECT * FROM view_total_pedidos
        """
        
        cursor.execute(sql_SVC)
        data_SVC = cursor.fetchall()
        
        for i in data_SVC:
            print(i)
        
        
    elif menu == 4:
        sql_VW = """
            SELECT * FROM view_total_pedidos
            WHERE quantidade >= 1
        """
        
        cursor.execute(sql_VW)
        data_VW = cursor.fetchall()
        
        for i in data_VW:
            print(i)
        
    elif menu == 5:
        print("Encerrando programa")
        break

cursor.close()
conexao.close()