import sqlite3

conexao = sqlite3.connect("bancos/estudos.db")
cursor = conexao.cursor()
menu = 10
while True:
    menu = int(input("""
========================
        Aula 25
========================    

1. Exercicio 1
2. Exercicio 2
3. Exercicio 3
4. Desafio  
5. Sair  
                                   
Opção escolhida: """))
    
    if menu == 1:
        #criar tabela
        CTH = """
            CREATE TABLE IF NOT EXISTS historico_novos_usuarios(
                id INTEGER PRIMARY KEY,
                usuario_id INTEGER,
                nome TEXT,
                acao TEXT
            )
        """
        
        cursor.execute(CTH)
        
        #criar trigger after insert
        CTRI = """
            CREATE TRIGGER IF NOT EXISTS insert_historico
            AFTER INSERT ON usuarios
            BEGIN
                INSERT INTO historico_novos_usuarios (usuario_id, nome, acao)
                VALUES(NEW.id, NEW.nome, 'CADASTRO');
            END;
        """
        cursor.execute(CTRI)
        
        CIU = """
            INSERT INTO usuarios (nome, idade, email)
            VALUES (?, ?, ?)
        """
        user_nome = input("Digite o nome do usuário a ser cadastrado: ")
        user_idade = int(input("Digite a idade do usuário: "))
        user_email = input("digite o email do usuário: ")
        
        cursor.execute(CIU, (user_nome, user_idade, user_email,))
        conexao.commit()
        
        sql_history = """
            SELECT usuario_id, nome, acao 
            FROM historico_novos_usuarios
        """
        
        cursor.execute(sql_history)
        data_history = cursor.fetchall()
        
        for usuario_id_history, nome_history, acao_history in data_history:
            print(f"Id de usuarios: {usuario_id_history} | Nome: {nome_history} | Ação: {acao_history}")
#===============================================================================================================
    elif menu == 2:
        CTHI = """
            CREATE TABLE IF NOT EXISTS historico_idade(
                id INTEGER PRIMARY KEY,
                usuario_id INTEGER,
                idade_anterior INTEGER,
                idade_nova INTEGER
            )
        """
        cursor.execute(CTHI)
#----------------------------------------------------------------------
        
        CTRHI = """
            CREATE TRIGGER IF NOT EXISTS insert_historico_idade
            AFTER UPDATE ON usuarios
            WHEN OLD.idade != NEW.idade
            BEGIN
                INSERT INTO historico_idade (usuario_id, idade_anterior, idade_nova)
                VALUES (NEW.id, OLD.idade, NEW.idade);
            END;    
            
        """
        cursor.execute(CTRHI)
        conexao.commit()
#---------------------------------------------------------------------- 
        sql_upd = """
            UPDATE usuarios
            SET idade = idade + 1
            WHERE id = 3
        """
        
        cursor.execute(sql_upd)
        conexao.commit()
#----------------------------------------------------------------------
        sql_hi = """
            SELECT id, usuario_id, idade_anterior, idade_nova
            FROM historico_idade
        """
        
        cursor.execute(sql_hi)
        data_hi = cursor.fetchall()
        
        for id_hi, usuario_id_hi, idade_anterior_hi, idade_nova_hi in data_hi:
            print(f"Id: {id_hi} | Id de usuário: {usuario_id_hi} | Idade anterior: {idade_anterior_hi} | Idade nova: {idade_nova_hi}")        
#===============================================================================================================
    elif menu == 3:
        CTHE = """
            CREATE TABLE IF NOT EXISTS historico_exclusoes(
                id INTEGER PRIMARY KEY,
                usuario_id INTEGER,
                nome TEXT,
                acao TEXT
            )
        """
        cursor.execute(CTHE)
#---------------------------------------------------------------------------------------------
        CTRHE = """
            CREATE TRIGGER IF NOT EXISTS delete_historico_exclusoes
            AFTER DELETE ON usuarios
            BEGIN
                INSERT INTO historico_exclusoes (usuario_id, nome, acao)
                VALUES(OLD.id, OLD.nome, 'EXCLUSÃO');
            END;
        """
        
        cursor.execute(CTRHE)
        conexao.commit()
#---------------------------------------------------------------------------------------------
        CIUHE = """
            INSERT INTO usuarios (nome, idade, email)
            VALUES (?, ?, ?)
        """
        user_nome_test = input("Digite o nome do usuário a ser cadastrado: ")
        user_idade_test = int(input("Digite a idade do usuário: "))
        user_email_test = input("digite o email do usuário: ")
                
        cursor.execute(CIUHE, (user_nome_test, user_idade_test, user_email_test,))
        conexao.commit()
#---------------------------------------------------------------------------------------------

        DUHE = """
            DELETE FROM usuarios
            WHERE id = (
                SELECT id 
                FROM usuarios
                ORDER BY id DESC
                LIMIT 1
            )
        """
        cursor.execute(DUHE)
        conexao.commit()
#---------------------------------------------------------------------------------------------
        sql_DHE = """
            SELECT usuario_id, nome, acao
            FROM historico_exclusoes
        """
        
        cursor.execute(sql_DHE)
        data_HE = cursor.fetchall()
        
        for usuarios_id_HE, nome_HE, acao_HE in data_HE:
            print(f"Id do usuário: {usuarios_id_HE} | Nome: {nome_HE} | Ação: {acao_HE}")
        
#===============================================================================================================
    elif menu == 4:
        CTAU = """
            CREATE TABLE IF NOT EXISTS auditoria_usuarios(
                id INTEGER PRIMARY KEY,
                usuario_id INTEGER,
                nome TEXT,
                acao TEXT
            )
        """
        
        cursor.execute(CTAU)
#---------------------------------------------------------------------------------------------
        CTRAUI = """
            CREATE TRIGGER IF NOT EXISTS insert_au
            AFTER INSERT ON usuarios
            BEGIN
                INSERT INTO auditoria_usuarios (usuario_id, nome, acao)
                VALUES (NEW.id, NEW.nome, 'INSERT');
            END;
        """
        CTRAUU = """
            CREATE TRIGGER IF NOT EXISTS update_au
            AFTER UPDATE ON usuarios
            BEGIN
                INSERT INTO auditoria_usuarios (usuario_id, nome, acao)
                VALUES (OLD.id, NEW.nome, 'UPDATE');
            END;
        """
        CTRAUD = """
            CREATE TRIGGER IF NOT EXISTS delete_au
            AFTER DELETE ON usuarios
            BEGIN
                INSERT INTO auditoria_usuarios (usuario_id, nome, acao)
                VALUES (OLD.id, OLD.nome, 'DELETE');
            END;
        """
        
        cursor.execute(CTRAUI)
        cursor.execute(CTRAUU)
        cursor.execute(CTRAUD)
        conexao.commit()
#---------------------------------------------------------------------------------------------
        sql_iau = """
            INSERT INTO usuarios (nome, idade, email)
            VALUES (?, ?, ?)
        """
        
        user_nome_au = input("Digite o nome do usuário a ser cadastrado: ")
        user_idade_au = int(input("Digite a idade do usuário: "))
        user_email_au = input("digite o email do usuário: ")
                        
        cursor.execute(sql_iau, (user_nome_au, user_idade_au, user_email_au,))
        conexao.commit()
#---------------------------------------------------------------------------------------------       
        sql_sau = """
            SELECT usuario_id, nome, acao
            FROM auditoria_usuarios 
        """
        
        cursor.execute(sql_sau)
        data_sau = cursor.fetchall()
                
        for usuarios_id_sau, nome_sau, acao_sau in data_sau:
            print(f"\nId do usuário: {usuarios_id_sau} | Nome: {nome_sau} | Ação: {acao_sau}") 
#---------------------------------------------------------------------------------------------
        sql_uau = """
            UPDATE usuarios
            SET idade = 800
            WHERE id = (
                SELECT id 
                FROM usuarios
                ORDER BY id DESC
                LIMIT 1
            )
        """
        cursor.execute(sql_uau)
        conexao.commit()
        
#---------------------------------------------------------------------------------------------       
        sql_sau = """
             SELECT usuario_id, nome, acao
            FROM auditoria_usuarios 
        """
        
        cursor.execute(sql_sau)
        data_sau = cursor.fetchall()
                
        for usuarios_id_sau, nome_sau, acao_sau in data_sau:
            print(f"\nId do usuário: {usuarios_id_sau} | Nome: {nome_sau} | Ação: {acao_sau}") 
#---------------------------------------------------------------------------------------------

        sql_dau = """
            DELETE FROM usuarios
            WHERE id = (
                SELECT id 
                FROM usuarios
                ORDER BY id DESC
                LIMIT 1
            )
        """
        
        cursor.execute(sql_dau)
        conexao.commit()
#---------------------------------------------------------------------------------------------
        sql_sau = """
             SELECT usuario_id, nome, acao
            FROM auditoria_usuarios 
        """
        
        cursor.execute(sql_sau)
        data_sau = cursor.fetchall()
        
        for usuarios_id_sau, nome_sau, acao_sau in data_sau:
            print(f"\nId do usuário: {usuarios_id_sau} | Nome: {nome_sau} | Ação: {acao_sau}") 
        
#===============================================================================================   
    elif menu == 5:
        print("Encerrando programa")
        break

cursor.close()
conexao.close()