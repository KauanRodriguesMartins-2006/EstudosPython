import re
import sqlite3
from datetime import datetime, timedelta

conexao = sqlite3.connect("teste01.db")
cursor = conexao.cursor()
cursor.execute("PRAGMA foreign_keys = ON") 

def criar_tabelas ():
    sql_tables = """
        CREATE TABLE IF NOT EXISTS clientes(
            id INTEGER PRIMARY KEY,
            nome TEXT,
            idade INTEGER,
            email TEXT UNIQUE,
            endereco TEXT,
            status TEXT
        );
        
        CREATE TABLE IF NOT EXISTS produtos(
            id INTEGER PRIMARY KEY,
            codigo TEXT UNIQUE,
            nome TEXT,
            preco REAL,
            categoria TEXT,
            estoque INTEGER,
            status TEXT
        );
        
        CREATE TABLE IF NOT EXISTS pedidos(
            id INTEGER PRIMARY KEY,
            cliente_id INTEGER,
            status TEXT,
            data_requisicao TEXT,
            data_prevista_entrega TEXT,
            data_entrega TEXT, 
            FOREIGN KEY (cliente_id)
            REFERENCES clientes(id)
        );
        
        CREATE TABLE IF NOT EXISTS itens_pedido(
            id INTEGER PRIMARY KEY,
            pedido_id INTEGER,
            produto_id INTEGER,
            quantidade INTEGER,
            valor_unitario REAL,
            valor_total REAL,
            FOREIGN KEY (pedido_id)
            REFERENCES pedidos(id),
            FOREIGN KEY (produto_id)
            REFERENCES produtos(id)
        );
        
        CREATE TABLE IF NOT EXISTS historico(
            id INTEGER PRIMARY KEY,
            acao TEXT,
            tabela TEXT,
            registro_id INTEGER,
            data_hora TEXT
        );
    """
    
    cursor.executescript(sql_tables)
    
def registrar_historico(acao, tabela, registro_id):
    agora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")  # noqa: DTZ005

    IH = """
            INSERT INTO historico (acao, tabela, registro_id, data_hora)
            VALUES(?, ?, ?, ?);
    """
        
    cursor.execute(IH, (acao, tabela, registro_id, agora,))
    conexao.commit()
    
def ler_opcao(texto):
    try:
        return int(input(texto))
    except ValueError:
        print("Digite apenas números")
        return None
    
    
#++++++++++++++++++++++++++++++++++++++++++++++++++++
#                    CLIENTES
#++++++++++++++++++++++++++++++++++++++++++++++++++++   
def validar_email(email):
    padrao = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return bool(re.match(padrao, email))

def pedir_texto(mensagem):
    while True:
        valor = input(mensagem).strip()
        if valor != "":
            return valor         
        print("Este campo é obrigatório.")

def cadastrar_clientes ():
    nome_cliente = pedir_texto("Digite o nome do cliente: ").title()
#///////////////////////////////////////////////////////////////////////

    while True:
        try:
            idade_cliente = int(input("Digite a idade do cliente (min: 16 e max: 99): "))
        except ValueError:
            print("Digite a idade utilizando caracteres numericos")
            continue
        
        if 16 <= idade_cliente < 100:
            break
        
        print("idade precisa ser entre 16 a 99")
            
#///////////////////////////////////////////////////////////////////////
    while True:
        email_cliente = pedir_texto("Digite o email do cliente: ").lower()
        if validar_email(email_cliente):
            break
        else:
            print("Email invalido!! (ex de email valido: ufndca@gmail.com)")
            
    endereco_cliente = pedir_texto("Digite o endereço do cliente: ").title()
    
    cursor.execute("SELECT id, status FROM clientes WHERE email = ?", (email_cliente,))
    resultado = cursor.fetchone()

    if resultado is None:
        sql_iC = """
            INSERT INTO clientes(nome, idade, email, endereco, status)
            VALUES(?, ?, ?, ?, 'ATIVO');
        """
                        
        cursor.execute(sql_iC, (nome_cliente, idade_cliente, email_cliente, endereco_cliente,))
        id_novo = cursor.lastrowid
        registrar_historico("CADASTRO", "clientes", id_novo)
        conexao.commit()
        print("cliente cadastrado com sucesso")
        
    elif resultado[1] == "ATIVO":
        print("Este email já esta cadastrado")
    else:
        id_existente = resultado[0]
        print("Este e-mail pertence a um cliente removido.")

        reativar = input("Deseja reativar o cliente com os dados que você digitou (s/n)?: ").strip().lower()

        if reativar == 's':
            cursor.execute("""
                UPDATE clientes
                SET nome = ?, idade = ?, endereco = ?, status = 'ATIVO'
                WHERE id = ?
            """, (nome_cliente, idade_cliente, endereco_cliente, id_existente))
            conexao.commit()

            registrar_historico("REATIVACAO", "clientes", id_existente)
            registrar_historico("ATUALIZACAO", "clientes", id_existente)
            print("Cliente reativado e atualizado com sucesso!")
        else:
            print("Cadastro cancelado.")
        
        
#CCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCC
def listar_clientes ():
    while True:
        LC = int(input("""
====================================
        Listagem de clientes
====================================
1. Clientes ativos
2. Clientes removidos
3. Todos
4. Retornar      
                       
Opção escolhida: """))
        
        if LC == 1:
            sql_on = """
                SELECT * FROM clientes WHERE status = ?
            """
            cursor.execute(sql_on, ("ATIVO",))
            data_on = cursor.fetchall()
            
            if not data_on:
                print("nenhum registro encontrado")
            else:
                for id_on, nome_on, idade_on, email_on, endereco_on, status_on in data_on:
                    print(f"Id: {id_on} | Nome: {nome_on} | Idade: {idade_on} | Email: {email_on} | Endereço: {endereco_on} | Status: {status_on}")
        
        elif LC == 2:
            sql_off = """
                SELECT * FROM clientes WHERE status = ?
            """
            cursor.execute(sql_off, ("REMOVIDO",))
            data_off = cursor.fetchall()
                        
            if not data_off:
                print("nenhum registro encontrado")
            else:
                for id_off, nome_off, idade_off, email_off, endereco_off, status_off in data_off:
                    print(f"Id: {id_off} | Nome: {nome_off} | Idade: {idade_off} | Email: {email_off} | Endereço: {endereco_off} | Status: {status_off}")
        elif LC == 3:
            sql_all = """
                SELECT * FROM clientes
            """
            cursor.execute(sql_all)
            data_all = cursor.fetchall()
                        
            if not data_all:
                print("nenhum registro encontrado")
            else:
                for id_all, nome_all, idade_all, email_all, endereco_all, status_all in data_all:
                    print(f"Id: {id_all} | Nome: {nome_all} | Idade: {idade_all} | Email: {email_all} | Endereço: {endereco_all} | Status: {status_all}")
        elif LC == 4:
            print("Retornando ao menu anterior")
            break
#CCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCC

def buscar_cliente():
    while True:
        BC = int(input("""
====================================
        Busca de cliente
====================================
1. Buscar por ID
2. Buscar por nome
3. Buscar por e-mail
4. Retornar     
                           
Opção escolhida: """))     
        
        if BC == 1:
            try:
                id_busca = int(input("Digite o id do cliente: "))
            except ValueError:
                print("Digite um número")
                continue
            
            sql_ibc = """
                SELECT id, nome, status
                FROM clientes
                WHERE id = ?
            """
            
            cursor.execute(sql_ibc, (id_busca,))
            data_ibc = cursor.fetchone()
            
            if data_ibc is None:
                print("Nenhum cliente com este id encontrado")
            else:
                id_p, nome_p, status_p = data_ibc
                print(f"Id: {id_p} | Nome: {nome_p} | Status: {status_p}")
                
        elif BC == 2:
            nome_busca = input("Digite o nome ou parte do nome de um usuário: ").title().strip()
            
            sql_nbc = """
                SELECT id, nome, status
                FROM clientes
                WHERE nome LIKE ? 
            """
            
            cursor.execute(sql_nbc, (f'%{nome_busca}%',))
            data_nbc = cursor.fetchall()
            
            if not data_nbc:
                print("Nenhum cliente com este nome encontrado")
            else:
                for id_nbc, nome_nbc, status_nbc in data_nbc:
                    print(f"Id: {id_nbc} | Nome: {nome_nbc} | Status: {status_nbc}")
        elif BC == 3:
            email_busca = input("Digite o email ou parte do email de um usuário: ").strip().lower()
            
            sql_ebc = """
                SELECT id, nome, status
                FROM clientes
                WHERE email LIKE ? 
            """
            
            cursor.execute(sql_ebc, (f'%{email_busca}%',))
            data_ebc = cursor.fetchall()
            
            if not data_ebc:
                print("Nenhum cliente com este email encontrado")
            else:
                for id_ebc, nome_ebc, status_ebc in data_ebc:
                    print(f"Id: {id_ebc} | Nome: {nome_ebc} | Status: {status_ebc}")
                            
        elif BC == 4:
            print("Retornando ao menu anterior")
            break    
#CCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCC
def atualizar_cliente():
    try:
        id_select = int(input('Digite o id do cliente: ')) 
    except ValueError:
        print("Digite um número valido")
        return
    
    sql_select = """
        SELECT id, nome, idade, email, endereco, status
        FROM clientes WHERE id = ?
    """
    
    cursor.execute(sql_select, (id_select,))
    data_upd = cursor.fetchone()
    
    if data_upd is None:
        print("Cliente não encontrado, digite um id valido")
        return
    
    if data_upd[5] != 'ATIVO':
        print("Apenas clientes ativos podem ter seus dados alterados")
        return
        
    id_cliente, nome_atual, idade_atual, email_atual, endereco_atual, status_atual = data_upd
    print(f"Id: {id_cliente} | Nome: {nome_atual} | Idade: {idade_atual} | Email: {email_atual} | Endereço: {endereco_atual} | Status: {status_atual}")
#=== Nome === 
    nome_novo = input(f"Digite o novo nome (Atual: {nome_atual}) - Enter mantém o atual: ").strip()
    
    if nome_novo == "":
        nome_novo = nome_atual
    else:
        nome_novo = nome_novo.title()
#=== Endereço ===      
    endereco_novo = input(f"Digite o novo endereco (Atual: {endereco_atual}) - Enter mantém o atual:").strip()
    
    if endereco_novo == "":
        endereco_novo = endereco_atual
    else:
        endereco_novo = endereco_novo.title()          
#=== Idade ===   
    while True:
        idade_nova = input(f"Nova idade (atual: {idade_atual}) - Enter mantém o atual: ").strip()
        
        if idade_nova == "":
            idade_nova = idade_atual
            break
        
        try:
            idade_nova = int(idade_nova)
        except ValueError:
            print("Digite a idade utilizando caracteres numericos")
            continue
        
        if 16 <= idade_nova <= 99:
            break
        
        print("A idade precisa ser entre 16 a 99.") 
#=== Email ===      
    while True:
        email_novo = input(f"Novo email (atual: {email_atual}) - Enter mantém o atual: ").strip().lower()
        
        if email_novo == "":
            email_novo = email_atual
            break
        
        if not validar_email(email_novo):
            print("Email invalido!! (ex de email valido: ufndca@gmail.com)")
            continue
        
        cursor.execute(
             "SELECT id FROM clientes WHERE email = ? AND id != ?",
             (email_novo, id_cliente)
        )
        if cursor.fetchone() is not None:
            print("Esse email já pertence a outro cliente.")
            continue
        
        break
        
 
    if nome_novo == nome_atual and endereco_novo == endereco_atual and idade_nova == idade_atual and email_novo == email_atual:
        print("Nenhuma alteração feita.")
        return
        
    sql_update1 = """
        UPDATE clientes
        SET nome = ?, endereco = ?, idade = ?, email = ?
        WHERE id = ?
    """
    
    cursor.execute(sql_update1, (nome_novo, endereco_novo, idade_nova, email_novo, id_select,))
    conexao.commit()
    registrar_historico("ATUALIZACAO", "clientes", id_cliente)
    
    
    sql_select_upd = """
        SELECT id, nome, endereco, idade, email
        FROM clientes
        WHERE id = ?
    """
    
    cursor.execute(sql_select_upd, (id_select,))
    data_supd = cursor.fetchone()
    
    id_supd, nome_supd, endereco_supd, idade_supd, email_supd = data_supd
    print(f"Id: {id_supd} | Nome: {nome_supd} | Idade: {idade_supd} | Email: {email_supd} | Endereco: {endereco_supd}")
#CCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCC
def remover_cliente():
    try:
        id_select_remove = int(input('Digite o id do cliente: ')) 
    except ValueError:
        print("Digite um número valido")
        return
    
    sql_sr = """
        SELECT id, nome, status
        FROM clientes
        WHERE id = ?
    """
    
    cursor.execute(sql_sr, (id_select_remove,))
    data_sr = cursor.fetchone()
    
    if data_sr is None:
        print("Nenhum cliente com este id encontrado")
        return
    
    if data_sr[2] != 'ATIVO':
        print("Apenas clientes ativos podem ser removidos")
        return
    
    id_re, nome_re, _status_re = data_sr
    
    sql_br = """
        SELECT COUNT(*) AS pedidos_em_andamento
        FROM pedidos
        WHERE cliente_id = ? AND status IN ('PENDENTE', 'CONFIRMADO', 'A_CAMINHO', 'ATRASADO')
    """
    cursor.execute(sql_br, (id_re,))
    qtd = cursor.fetchone()[0]
    
    if qtd > 0:
        print(f"O cliente ainda possui {qtd} pedidos em andamento e não pode ser removido")
        return
        
    nome_remove = input(f"Deseja remover o cliente {nome_re} (s/n)?: ").strip().lower()
    
    if nome_remove == 's':
        cursor.execute("""
            UPDATE clientes
            SET status = 'REMOVIDO'
            WHERE id = ?     
        """, (id_select_remove,))
        print("Cliente removido com sucesso!")
        
        conexao.commit()
        registrar_historico("REMOCAO", "clientes", id_re)
    else:
        print("Remoção cancelada")
#++++++++++++++++++++++++++++++++++++++++++++++++++++
#                    PRODUTOS                       #
#++++++++++++++++++++++++++++++++++++++++++++++++++++ 

def pedir_codigo():
    while True:
        code = input("Código (até 6 números): ").strip()
        if code.isdigit() and 1 <= len(code) <= 6:
            code = code.zfill(6)
            if code == '000000':
                print("Este código é invalido")
                continue
            break
        print("Digite de 1 a 6 números.")
    return code
def cadastrar_produto():
#=== Código ===  
    code = pedir_codigo()
        
    cursor.execute("SELECT id, nome, preco, categoria, estoque, status FROM produtos WHERE codigo = ?", (code,))
    data_ap = cursor.fetchone()       
        
    if data_ap is not None and data_ap[5] == 'REMOVIDO':
        print("Este produto esta removido. Utilize a opção de 'Reativar' para reativar o produto")
        return
#=== Nome ===   
    nome_produto = pedir_texto("Digite o nome do produto: ").title().strip()
#=== Preço ===      
    while True:
        preco_produto = input("Digite o preço(em decimal, ex: 1,75 ou 1.75): ").strip().replace(",", ".")
        try:
            preco_produto = float(preco_produto)
        except ValueError:
            print("Digite um número valido.")
            continue
        if preco_produto > 0:
            break
        print("O valor precisa ser maior que 0.")
#=== Categoria ===    
    categoria_produto = pedir_texto("Digite a categoria do produto: ").title().strip()
#=== Estoque ===     
    while True:
            try:
                estoque = int(input("Digite o estoque do produto (min: 100 e max: 500): "))
            except ValueError:
                print("Digite o estoque utilizando caracteres numericos")
                continue
                
            if 100 <= estoque < 501:
                break
                
            print("estoque precisa ser entre 100 a 500")
      
    if data_ap is None:
        sql_insert_ap = """
            INSERT INTO produtos (codigo, nome, preco, categoria, estoque, status)
            VALUES (?, ?, ?, ?, ?, ?)
        """   
                
        cursor.execute(sql_insert_ap, (code, nome_produto, preco_produto, categoria_produto, estoque, 'ATIVO',))
        conexao.commit()
        
        idP_novo = cursor.lastrowid
        registrar_historico("CADASTRO", "produtos", idP_novo)
        print("Produto cadastrado com sucesso")
    else:
        atualizar_dados = False
        id_c, nome_c, preco_c, categoria_c, estoque_c, status_c = data_ap
        diferencas = []
        
        if nome_produto != nome_c:
            diferencas.append(f"Nome: {nome_c} -> {nome_produto}")   
        if preco_produto != preco_c:
            diferencas.append(f"Preço: {preco_c} -> {preco_produto}")   
        if categoria_produto != categoria_c:
            diferencas.append(f"Categoria: {categoria_c} -> {categoria_produto}")
        
        if diferencas:
           for d in diferencas:
               print(d)
           resposta = input("Deseja atualizar os dados cadastrados (s/n)?: ").strip().lower()
           atualizar_dados = (resposta == "s")
        
        novo_estoque = estoque_c + estoque
        
        if atualizar_dados:
            sql_updAll = """
                UPDATE produtos
                SET nome = ?, preco = ?, categoria = ?,  estoque = ?
                WHERE id = ?
            """
            
            cursor.execute(sql_updAll, (nome_produto, preco_produto, categoria_produto, novo_estoque, id_c))
            registrar_historico("ATUALIZACAO", "produtos", id_c)
            registrar_historico("ENTRADA_ESTOQUE", "produtos", id_c)
        else:
            sql_updE = """
                UPDATE produtos
                SET estoque = ?
                WHERE id = ?
            """
            
            cursor.execute(sql_updE, (novo_estoque, id_c,))
            registrar_historico("ENTRADA_ESTOQUE", "produtos", id_c)
        print(f"Estoque atualizado: {estoque_c} -> {novo_estoque}")
            
        conexao.commit()
#PPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPP
def listar_produtos():
     while True:
        PC = int(input("""
====================================
        Listagem de Produtos
====================================
1. Produtos ativos
2. Produtos removidos
3. Todos
4. Retornar      
                       
Opção escolhida: """))
        
        if PC == 1:
            sql_PA = """
                SELECT * FROM produtos WHERE status = ?
            """
            cursor.execute(sql_PA, ("ATIVO",))
            data_PA = cursor.fetchall()
                        
            if not data_PA:
                print("nenhum registro encontrado")
            else:
                for id_PA, codigo_PA, nome_PA, preco_PA, categoria_PA, estoque_PA, status_PA in data_PA:
                    print(f"Id: {id_PA} | Código: {codigo_PA} | Nome: {nome_PA} | Preço: R${preco_PA:.2f} | Categoria: {categoria_PA} | Estoque: {estoque_PA} | Status: {status_PA}")
                    
        elif PC == 2:
            sql_PR = """
                    SELECT * FROM produtos WHERE status = ?
                """
            cursor.execute(sql_PR, ("REMOVIDO",))
            data_PR = cursor.fetchall()
                                    
            if not data_PR:
                print("nenhum registro encontrado")
            else:
                for id_PR, codigo_PR, nome_PR, preco_PR, categoria_PR, estoque_PR, status_PR in data_PR:
                    print(f"Id: {id_PR} | Código: {codigo_PR} | Nome: {nome_PR} | Preço: R${preco_PR:.2f} | Categoria: {categoria_PR} | Estoque: {estoque_PR} | Status: {status_PR}")
        elif PC == 3:
            sql_allP = """
                SELECT * FROM produtos
            """
            cursor.execute(sql_allP)
            data_allP = cursor.fetchall()
                                    
            if not data_allP:
                print("nenhum registro encontrado")
            else:
                for id_allP, codigo_allP, nome_allP, preco_allP, categoria_allP, estoque_allP, status_allP in data_allP:
                    print(f"Id: {id_allP} | Código: {codigo_allP} | Nome: {nome_allP} | Preço: R${preco_allP:.2f} | Categoria: {categoria_allP} | Estoque: {estoque_allP} | Status: {status_allP}")
        elif PC == 4:
            print("Retornando ao menu anterior")
            break
#PPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPP
def buscar_produtos():
    while True:
            BP = int(input("""
====================================
        Busca de produtos
====================================
1. Buscar por código
2. Buscar por nome
3. Buscar por categoria
4. Retornar     
                               
Opção escolhida: """)) 
            
            if BP == 1:
                buscar_code = pedir_codigo()

                sql_searchC = """
                    SELECT * FROM produtos
                    WHERE codigo = ?
                """
                
                cursor.execute(sql_searchC, (buscar_code,))
                data_SC = cursor.fetchone()
                
                if data_SC is None:
                    print("Nenhum registro encontrado!")
                    continue
                    
                id_SC, codigo_SC, nome_SC, preco_SC, categoria_SC, estoque_SC, status_SC = data_SC
                print(f"Id: {id_SC} | Código: {codigo_SC} | Nome: {nome_SC} | Preço: R${preco_SC:.2f} | Categoria: {categoria_SC} | Estoque: {estoque_SC} | Status: {status_SC}")
                
            elif BP == 2:
                nome_search = input("Digite o nome ou parte do nome do produto: ").title().strip()
                
                sql_searchN = """
                    SELECT * FROM produtos
                    WHERE nome LIKE ?
                """
                
                cursor.execute(sql_searchN, (f'%{nome_search}%',))
                data_SN = cursor.fetchall()
                
                if not data_SN:
                    print("Registro não encontrado!")
                    continue
                    
                for id_SN, codigo_SN, nome_SN, preco_SN, categoria_SN, estoque_SN, status_SN in data_SN:
                    print(f"Id: {id_SN} | Código: {codigo_SN} | Nome: {nome_SN} | Preço: R${preco_SN:.2f} | Categoria: {categoria_SN} | Estoque: {estoque_SN} | Status: {status_SN}")
                    
            elif BP == 3:
                cat_search = input("Digite a categoria do produto ou parte do nome da categoria: ").title().strip()
                
                sql_searchCa = """
                    SELECT * FROM produtos
                    WHERE categoria LIKE?
                """
                
                cursor.execute(sql_searchCa, (f"%{cat_search}%",))
                data_SCA = cursor.fetchall()
                
                if not data_SCA:
                    print("Registro não encontrado!")
                    continue
                
                for id_SCA, codigo_SCA, nome_SCA, preco_SCA, categoria_SCA, estoque_SCA, status_SCA in data_SCA:
                    print(f"Id: {id_SCA} | Código: {codigo_SCA} | Nome: {nome_SCA} | Preço: R${preco_SCA:.2f} | Categoria: {categoria_SCA} | Estoque: {estoque_SCA} | Status: {status_SCA}")
                
            elif BP == 4:
                print("Retornando ao menu anterior")
                break
#PPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPP
def atualizar_produtos():
    try:
        code_upd = pedir_codigo()
    except ValueError:
        print("Digite um número valido")
        return
    
    sql_PS = """
        SELECT id, codigo, nome, preco, categoria, estoque, status
        FROM produtos WHERE codigo = ?
    """
    
    cursor.execute(sql_PS, (code_upd,))
    data_product_upd = cursor.fetchone()
    
    if data_product_upd is None:
        print("Produto não encontrado, digite um código valido")
        return
    
    if data_product_upd[6] != 'ATIVO':
        print("Apenas produtos ativos podem ter seus dados alterados")
        return
        
    id_PU, codigo_PU, nome_PU, preco_PU, categoria_PU, estoque_PU, status_PU = data_product_upd
    print(f"Id: {id_PU} | Código: {codigo_PU} | Nome: {nome_PU} | Preço: R${preco_PU:.2f} | Categoria: {categoria_PU} | Estoque: {estoque_PU} | Status: {status_PU}")
#=== Nome === 
    nome_novo = input(f"Digite o novo nome (Atual: {nome_PU}) - Enter mantém o atual: ").strip()
    
    if nome_novo == "":
        nome_novo = nome_PU
    else:
        nome_novo = nome_novo.title()
#=== Preço ===   
    while True:   
        preco_novo = input(f"Digite o novo preço (Atual: R${preco_PU:.2f}) - Enter mantém o atual:").strip()
        
        if preco_novo == "":
            preco_novo = preco_PU
            break
        
        preco_novo = preco_novo.replace(",", ".")     
        
        try:
            preco_novo = float(preco_novo)
        except ValueError:
            print("Digite um número valido")
            continue
        
        if preco_novo > 0:
            break
        
        print("O valor precisa ser maior que 0")   
#=== Categoria ===   
    
    categoria_nova = input(f"digite a nova categoria (atual: {categoria_PU}) - Enter mantém o atual: ").strip()
        
    if categoria_nova == "":
        categoria_nova = categoria_PU
    else:
        categoria_nova = categoria_nova.title()

    if nome_novo == nome_PU and preco_novo == preco_PU and categoria_nova == categoria_PU :
        print("Nenhuma alteração feita.")
        return
        
    sql_product_upd1 = """
        UPDATE produtos
        SET nome = ?, preco = ?, categoria = ?
        WHERE codigo = ?
    """
    
    cursor.execute(sql_product_upd1, (nome_novo, preco_novo, categoria_nova, code_upd,))
    conexao.commit()
    registrar_historico("ATUALIZACAO", "produtos", id_PU)
    
    
    sql_select_ProductUpd = """
        SELECT id, nome, preco, categoria
        FROM produtos
        WHERE codigo = ?
    """
    
    cursor.execute(sql_select_ProductUpd, (code_upd,))
    data_spupd = cursor.fetchone()
    
    id_spupd, nome_spupd, preco_spupd, categoria_spupd = data_spupd
    print(f"Id: {id_spupd} | Nome: {nome_spupd} | Preco: R${preco_spupd:.2f} | Categoria: {categoria_spupd}")
    
#PPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPP
def remover_produtos():
    code_remove = pedir_codigo()
    
    sql_prsr = """
        SELECT id, nome, status
        FROM produtos
        WHERE codigo = ?
    """
    
    cursor.execute(sql_prsr, (code_remove,))
    data_prsr = cursor.fetchone()
    
    if data_prsr is None:
        print("Nenhum produto com este código encontrado")
        return
        
    if data_prsr[2] != 'ATIVO':
        print("Apenas produtos ativos podem ser removidos")
        return
    
    id_Pre, nome_Pre, _status_Pre = data_prsr

    produto_remove = input(f"Deseja remover o produto {nome_Pre} (s/n)?: ").strip().lower()
    
    if produto_remove == 's':
        cursor.execute("""
            UPDATE produtos
            SET status = 'REMOVIDO'
            WHERE codigo = ?     
        """, (code_remove,))
        print("Produto removido com sucesso!")
        
        conexao.commit()
        registrar_historico("REMOCAO", "produtos", id_Pre)
    else:
        print("Remoção cancelada")
#PPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPP
def reativar_produtos():
    code_reactivate = pedir_codigo()
    
    sql_prsr = """
        SELECT id, nome, status
        FROM produtos
        WHERE codigo = ?
    """
    
    cursor.execute(sql_prsr, (code_reactivate,))
    data_prsra = cursor.fetchone()
    
    if data_prsra is None:
        print("Nenhum produto com este código encontrado")
        return
        
    if data_prsra[2] != 'REMOVIDO':
        print("Apenas produtos removidos podem ser reativados")
        return
    
    id_Pra, nome_Pra, _status_Pra = data_prsra

    produto_reactivate = input(f"Deseja reativar o produto {nome_Pra} (s/n)?: ").strip().lower()
    
    if produto_reactivate == 's':
        cursor.execute("""
            UPDATE produtos
            SET status = 'ATIVO'
            WHERE codigo = ?     
        """, (code_reactivate,))
        print("Produto reativado com sucesso!")
        
        conexao.commit()
        registrar_historico("REATIVACAO", "produtos", id_Pra)
    else:
        print("Reativação cancelada")
        
#++++++++++++++++++++++++++++++++++++++++++++++++++++
#                    PEDIDOS                        #
#++++++++++++++++++++++++++++++++++++++++++++++++++++ 
def mostrar_itens(id_pedido):
    pedidos_dados = """
        SELECT pr.codigo, pr.nome, ip.quantidade, ip.valor_unitario, ip.valor_total
        FROM itens_pedido ip
        JOIN produtos pr ON pr.id = ip.produto_id
        WHERE ip.pedido_id = ?
    """
    
    cursor.execute(pedidos_dados, (id_pedido,))
    data_pd = cursor.fetchall()
                        
    for codigo_pd, nome_pd, quantidade_pd, unitario_pd, valor_total_pd in data_pd:
        print(f"Código: {codigo_pd} | Nome: {nome_pd} | Quantidade: {quantidade_pd} | Valor da unidade: R${unitario_pd:.2f} | Valor total: R${valor_total_pd:.2f}")
    print("==========================================================================================================================")
    
def atualizar_atrasados():
    atrasado = datetime.now().date().isoformat()
    
    sql_aa = """
        SELECT id
        FROM pedidos
        WHERE status = 'A_CAMINHO' AND data_prevista_entrega < ?
    """
    
    cursor.execute(sql_aa, (atrasado,))
    data_aa = cursor.fetchall()
    
    for (id_aa,) in data_aa:
        cursor.execute("UPDATE pedidos SET status = 'ATRASADO' WHERE id = ?", (id_aa,))
        conexao.commit()
        registrar_historico("PEDIDO_ATRASADO", "pedidos", id_aa)

def formatar_data(texto):
    data_hora = datetime.strptime(texto, "%Y-%m-%d %H:%M:%S")
    return data_hora.strftime("%d/%m/%Y %H:%M") 
    
    
        
def criar_pedido():
    try:
         id_cliente = int(input("Digite o id do cliente: "))
    except ValueError:
        print("Digite um número")
        return
    
    sql_search_cliente = """
        SELECT id, nome, status
        FROM clientes
        WHERE id = ?
    """
    
    cursor.execute(sql_search_cliente, (id_cliente,))
    data_sc = cursor.fetchone()
    
    if data_sc is None:
        print("Nenhum cliente com este id encontrado")
        return
    
    if data_sc[2] != 'ATIVO':
        print("Apenas clientes ativos podem fazer pedidos")
        return
    
    id_sc, nome_sc, status_sc = data_sc
    print(f"Id: {id_sc} | Nome: {nome_sc} | Status: {status_sc}")
    
    itens = {}
    
    while True:
        novo_pedido = input("Deseja adicionar um produto?(s/n): ").lower().strip()
                    
        if novo_pedido != 's': break 
        
        code_cp = pedir_codigo()
        
        sql_sp = """
            SELECT id, nome, preco, estoque, status
            FROM produtos
            WHERE codigo = ?
        """
        
        cursor.execute(sql_sp, (code_cp,))
        data_sp = cursor.fetchone()
        
        if data_sp is None:
            print("Nenhum produto com este código encontrado")
            continue
        
        if data_sp[4] != 'ATIVO':
            print("Produto removido não pode ser requisitado")
            continue
        id_sp, nome_sp, preco_sp, estoque_sp, status_sp = data_sp
        
        ja_pedido = itens[id_sp]["quantidade"] if id_sp in itens else 0
        disponivel = estoque_sp - ja_pedido
        
        if disponivel == 0:
            print("Nenhum estoque disponivel")
            continue  
        
        while True:
            try:
                qtd = int(input("Digite a quantidade do produto que deseja: "))
            except ValueError:
                print("Digite um número inteiro")
                continue
            if qtd > 0:
                break
            print("A quantidade tem que ser maior que 0")
        
        if qtd > disponivel:
            qtd_escolha = input(f"Só há {disponivel} disponível. Deseja levar {disponivel} (s/n): ").lower().strip() 
            
            if qtd_escolha == 's':
                qtd = disponivel
            else:
                print("Inclusão de item no pedido cancelada")
                continue
            
        if id_sp in itens:
            itens[id_sp]["quantidade"] += qtd
        else:
            itens[id_sp] = {"nome": nome_sp, "preco": preco_sp, "quantidade": qtd}
                       
    if not itens:
        print("Nenhum item foi adicionado a lista")
        return
    
    hoje = datetime.now().date()
    sugestao = hoje + timedelta(days=15)
    
    while True:
        date_entrega = input(f"Data prevista (Enter = {sugestao:%d/%m/%Y}): ").strip()

        if date_entrega == "":
            data = sugestao
        else:
            try:
                data = datetime.strptime(date_entrega, "%d/%m/%Y").date()
            except ValueError:
                print("Data inválida. Use o formato dd/mm/aaaa (com barras).")
                continue

        dias = (data - hoje).days

        if not 7 <= dias <= 15:
            print("A data precisa ficar entre 7 a 15 dias")
            continue
        percentual = 10 * (15 - dias) / 8

        if percentual > 0:
            print(f"Prazo de {dias} dias: adicional de {percentual:.2f}% sobre o valor dos itens")
            manter = input("Deseja manter este prazo (s/n):").strip().lower()
            if manter != 's':
                continue

        break

    fator = 1 + percentual / 100
    total_pedido = 0

    for dados in itens.values():
        dados["valor_unitario"] = round(dados["preco"] * fator, 2)
        dados["valor_total"] =  round(dados["valor_unitario"] * dados["quantidade"], 2)
        total_pedido += dados["valor_total"]
        
        
    print("\n===== RESUMO DO PEDIDO =====")
    print(f"Cliente: {nome_sc}")
    print(f"Data prevista: {data:%d/%m/%Y} | Adicional de prazo: {percentual:.2f}%")
    print("Itens:")

    for id_p, dados in itens.items():
        print(f"  {dados['nome']} | Qtd: {dados['quantidade']} | Unitário: R$ {dados['valor_unitario']:.2f} | Total: R$ {dados['valor_total']:.2f}")

    print(f"Total do pedido: R$ {total_pedido:.2f}")

    confirmar = input("Confirmar pedido? (s/n): ").strip().lower()

    if confirmar != 's':
        print("Pedido cancelado.")
        return
    
    agora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    cursor.execute("""
        INSERT INTO pedidos (cliente_id, status, data_requisicao, data_prevista_entrega)
        VALUES (?, 'PENDENTE', ?, ?)
        """, (id_sc, agora, data.isoformat()))
    
    id_pedido = cursor.lastrowid
    
    for id_produto, dados in itens.items():
        sql_IIP = """
            INSERT INTO itens_pedido (pedido_id, produto_id, quantidade, valor_unitario, valor_total)
            VALUES (?, ?, ?, ?, ?)
        """
        
        sql_UIP = """
            UPDATE produtos
            SET estoque = estoque - ?
            WHERE id = ?
        """
        
        cursor.execute(sql_IIP, (id_pedido, id_produto, dados["quantidade"], dados["valor_unitario"], dados["valor_total"]))
        cursor.execute(sql_UIP, (dados["quantidade"], id_produto,))
        
    conexao.commit()
    registrar_historico("CADASTRO", "pedidos", id_pedido)
    print(f"Pedido realizado com sucesso, Id do pedido: {id_pedido} | Valor total: {total_pedido:.2f}")
#**********************************************************************************************************************************
def listar_pedidos():
    while True:
        LPE = int(input("""
======================
    Listar pedidos
======================       
1. Pedidos em andamento
2. Pedidos finalizados
3. Todos os pedidos
4. Pedidos com todos os detalhes (incluindo os itens)
5. Retornar
              
Opção escolhida: """))
        
        if LPE == 1:
            pedidos_andamento = """
                SELECT p.id, cl.nome, p.status, p.data_requisicao, p.data_prevista_entrega, SUM(ip.valor_total) AS valor_somado
                FROM pedidos p
                JOIN clientes cl
                JOIN itens_pedido ip
                ON cl.id = p.cliente_id AND p.id = ip.pedido_id
                WHERE p.status IN ('PENDENTE', 'CONFIRMADO', 'A_CAMINHO', 'ATRASADO')
                GROUP BY p.id
                ORDER BY p.cliente_id ASC
            """
            cursor.execute(pedidos_andamento)
            data_at = cursor.fetchall()
            if not data_at:
                print("Nenhum pedido com este status encontrado")
            else:
                for id_at, nome_at, status_at, data_requisicao_at, data_prevista_entrega_at, valor_somado_at in data_at:
                    print(f"Id: {id_at} | Nome: {nome_at} | Status: {status_at} | Data de requisição: {data_requisicao_at}\n Data prevista de entrega: {data_prevista_entrega_at} | Valor total: R${valor_somado_at:.2f}")
        
        elif LPE == 2:
            pedidos_finalizados = """
                SELECT p.id, cl.nome, p.status, p.data_requisicao, p.data_prevista_entrega, SUM(ip.valor_total) AS valor_somado
                FROM pedidos p
                JOIN clientes cl
                JOIN itens_pedido ip
                ON cl.id = p.cliente_id AND p.id = ip.pedido_id
                WHERE p.status IN ('ENTREGUE', 'CANCELADO')
                GROUP BY p.id
                ORDER BY p.cliente_id ASC
            """
            cursor.execute(pedidos_finalizados)
            data_pf = cursor.fetchall()
            if not data_pf:
                print("Nenhum pedido com este status encontrado")
            else:
                for id_pf, nome_pf, status_pf, data_requisicao_pf, data_prevista_entrega_pf, valor_somado_pf in data_pf:
                    print(f"Id: {id_pf} | Nome: {nome_pf} | Status: {status_pf} | Data de requisição: {data_requisicao_pf}\n Data prevista de entrega: {data_prevista_entrega_pf} | Valor total: R${valor_somado_pf:.2f}")
            
        elif LPE == 3:
            pedidos_em_geral = """
                SELECT p.id, cl.nome, p.status, p.data_requisicao, p.data_prevista_entrega, SUM(ip.valor_total) AS valor_somado
                FROM pedidos p
                JOIN clientes cl
                JOIN itens_pedido ip
                ON cl.id = p.cliente_id AND p.id = ip.pedido_id
                GROUP BY p.id
                ORDER BY p.cliente_id ASC
            """
            cursor.execute(pedidos_em_geral)
            data_at = cursor.fetchall()
            if not data_at:
                print("Nenhum pedido com este status encontrado")
            else:
                for id_at, nome_at, status_at, data_requisicao_at, data_prevista_entrega_at, valor_somado_at in data_at:
                    print(f"Id: {id_at} | Nome: {nome_at} | Status: {status_at} | Data de requisição: {data_requisicao_at}\n Data prevista de entrega: {data_prevista_entrega_at} | Valor total: R${valor_somado_at:.2f}")
                    
        elif LPE == 4:
            pedidos_total_dados = """
                SELECT p.id, cl.nome, p.status, p.data_requisicao, p.data_prevista_entrega, SUM(ip.valor_total) AS valor_somado
                FROM pedidos p
                JOIN clientes cl
                JOIN itens_pedido ip
                ON cl.id = p.cliente_id AND p.id = ip.pedido_id
                GROUP BY p.id
                ORDER BY p.cliente_id ASC
            """
            cursor.execute(pedidos_total_dados)
            data_td = cursor.fetchall()
            
            
            if not data_td:
                print("Nenhum pedido com este status encontrado")
            else:
                for id_td, nome_td, status_td, data_requisicao_td, data_prevista_entrega_td, valor_somado_td in data_td:
                    print(f"Id: {id_td} | Nome: {nome_td} | Status: {status_td} | Data de requisição: {data_requisicao_td}\n Data prevista de entrega: {data_prevista_entrega_td} | Valor total: R${valor_somado_td:.2f}")
                    mostrar_itens(id_td)
            
        elif LPE == 5:
            print("Retornando ao menu anterior")
            break
#**********************************************************************************************************************************
def buscar_pedido():
    while True:
        opc_bp = int(input("""
========================
      Buscar Pedido
========================    

1. Buscar por ID do pedido
2. Buscar por cliente
3. Retornar
        
Opção escolhida: """))
        
        if opc_bp == 1:
            try:
                id_pedido_select = int(input("Digite o id do pedido: "))
            except ValueError:
                print("Digite um id de pedido valido")
                continue
            
            pedidos_total_dados = """
                SELECT p.id, cl.nome, p.status, p.data_requisicao, p.data_prevista_entrega, SUM(ip.valor_total) AS valor_somado
                FROM pedidos p
                JOIN clientes cl
                JOIN itens_pedido ip
                ON cl.id = p.cliente_id AND p.id = ip.pedido_id
                where p.id = ?
                GROUP BY p.id
                ORDER BY p.cliente_id ASC
            """
            cursor.execute(pedidos_total_dados, (id_pedido_select,))
            data_td = cursor.fetchall()
                        
                        
            if not data_td:
                print("Nenhum pedido com este id encontrado")
            else:
                for id_td, nome_td, status_td, data_requisicao_td, data_prevista_entrega_td, valor_somado_td in data_td:
                    print(f"Id: {id_td} | Nome: {nome_td} | Status: {status_td} | Data de requisição: {data_requisicao_td}\n Data prevista de entrega: {data_prevista_entrega_td} | Valor total: R${valor_somado_td:.2f}")
                    mostrar_itens(id_td)
            
        elif opc_bp == 2:
            try:
                id_user_select = int(input("Digite o id do cliente: "))
            except ValueError:
                print("Digite um id de pedido valido")
                continue
            
            pedidos_dados = """
                SELECT p.id, cl.nome, p.status, p.data_requisicao, p.data_prevista_entrega, SUM(ip.valor_total)
                FROM pedidos p
                JOIN clientes cl ON cl.id = p.cliente_id
                JOIN itens_pedido ip ON ip.pedido_id = p.id
                WHERE p.cliente_id = ?
                GROUP BY p.id
                ORDER BY p.id
        """
        
            cursor.execute(pedidos_dados, (id_user_select,))
            data_pd = cursor.fetchall()
            
            if not data_pd:
                print("Nenhum pedido com este status encontrado")    
            else:       
                for id_pd, nome_pd, status_pd, req_pd, prev_pd, total_pd in data_pd:
                    print(f"Id: {id_pd} | Nome: {nome_pd} | Status: {status_pd} | Data de requisição: {req_pd}")
                    print(f"Data prevista de entrega: {prev_pd} | Valor total: R$ {total_pd:.2f}")
                
        elif opc_bp == 3:
            print("Retornando ao menu anterior")
            break
#**********************************************************************************************************************************
def avancar_pedido():
    try:
        id_avancar_pedido = int(input("Digite o id do pedido: "))
    except ValueError:
        print("Digite um id de pedido valido")
        return
        
    sql_ap = """
        SELECT id, status
        FROM pedidos
        WHERE id = ?
    """
        
    cursor.execute(sql_ap, (id_avancar_pedido,))
    data_ap = cursor.fetchone()
        
    if data_ap is None:
        print("Pedido não existe")
        return
        
    id_ap, status_ap = data_ap

    if status_ap == 'ENTREGUE' or status_ap == 'CANCELADO':
        print("Pedido já esta finalizado")
        return  
        
    proximo = {
        'PENDENTE' : 'CONFIRMADO',
        'CONFIRMADO' : 'A_CAMINHO',
        'A_CAMINHO': 'ENTREGUE',
        'ATRASADO' : 'ENTREGUE',
    }      
            
    novo_status = proximo[status_ap]
        
    print(f"Pedido {id_ap} : {status_ap} -> {novo_status}")
    confirmar = input("Deseja avançar o status do pedido (s/n)?").strip().lower()
        
        
    if confirmar != 's':
        print("Avanço de status cancelado")
        return
        
    if novo_status == 'ENTREGUE':
        agora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cursor.execute("""
            UPDATE pedidos
            SET status = ?, data_entrega = ?
            WHERE id = ?  
                    """, (novo_status, agora, id_avancar_pedido,))
            
        acao = 'PEDIDO_ENTREGUE'
            
    else:
        cursor.execute("""
            UPDATE pedidos
            SET status = ? 
            WHERE id = ? 
                        """,(novo_status, id_avancar_pedido,))
        acao = "AVANCO_STATUS"
            
            
    conexao.commit()
    registrar_historico(acao, 'pedidos', id_avancar_pedido)
    print(f'Status atualizado: {status_ap} -> {novo_status}')    
#**********************************************************************************************************************************
def cancelar_pedido():
    try:
        id_cancelar_pedido = int(input("Digite o id do pedido: "))
    except ValueError:
        print("Digite um id de pedido valido")
        return
    
    sql_cp = """
        SELECT id, status
        FROM pedidos
        WHERE id = ?
    """
    
    cursor.execute(sql_cp, (id_cancelar_pedido,))
    data_cp = cursor.fetchone()
    
    if data_cp is None:
        print("Nenhum pedido com este id encontrado")
        return
        
    id_cp, status_cp = data_cp
    
    
    if status_cp not in ('PENDENTE', 'CONFIRMADO'):
        print("Só pedidos pendentes ou confirmados podem ser cancelados")
        return
    
    mostra_pedido = """
        SELECT p.id, cl.nome, p.status, p.data_requisicao, p.data_prevista_entrega, SUM(ip.valor_total) AS valor_somado
        FROM pedidos p
        JOIN clientes cl
        JOIN itens_pedido ip
        ON cl.id = p.cliente_id AND p.id = ip.pedido_id
        WHERE p.id = ?
        GROUP BY p.id
    """
    
    cursor.execute(mostra_pedido, (id_cp,))
    data_mp = cursor.fetchone()
    
    id_mp, nome_mp, status_mp, req_mp, prev_mp, total_mp = data_mp
    
    print(f"Id: {id_mp} | Nome: {nome_mp} | Status: {status_mp} | Data de requisição: {req_mp}")
    print(f"Data prevista de entrega: {prev_mp} | Valor total: R$ {total_mp:.2f}")
    mostrar_itens(id_mp)
            
    escolha = input("Deseja cancelar o pedido(s/n)? ").strip().lower()
        
    if escolha != 's':
        print("Cancelamento de pedido não prosseguido")
        return
        
    sql_uc = """
        UPDATE pedidos
        SET status = 'CANCELADO'    
        WHERE id = ?
    """
        
    cursor.execute(sql_uc, (id_cp,))
        
    sql_de = """
        SELECT produto_id, quantidade
        FROM itens_pedido
        WHERE pedido_id = ?
    """
    cursor.execute(sql_de, (id_cp,))
    data_de = cursor.fetchall()
        
    for produto_id, quantidade in data_de:
        cursor.execute("UPDATE produtos SET estoque = estoque + ? WHERE id = ?",(quantidade, produto_id))
            
    conexao.commit()
    registrar_historico("PEDIDO_CANCELADO", "pedidos", id_cp)
    print("Pedido cancelado e estoque devolvido.")
#++++++++++++++++++++++++++++++++++++++++++++++++++++++
#                    HISTORICO                        #
#++++++++++++++++++++++++++++++++++++++++++++++++++++++
def listar_historico():
    while True:
        menu_historico = ler_opcao("""
========================
       Historico
========================    
                  
1. Todos os registros
2. Por tabela (clientes, produtos ou pedidos)
3. Por registro (uma tabela e um id, por exemplo "pedidos 3")
4. Retornar  
                                                     
Opção escolhida: """)
        
        if menu_historico == 1:
            sql_sh = """
                SELECT id, acao, tabela, registro_id, data_hora
                FROM (SELECT id, acao, tabela, registro_id, data_hora FROM historico ORDER BY id DESC)
                ORDER BY id ASC
            """ 
            
            cursor.execute(sql_sh)
            data_sh = cursor.fetchall()
            
            if not data_sh:
                print("Nenhum Registro encontrado")
                
            for id_sh, acao_sh, tabela_sh, registro_id_sh, data_hora_sh in data_sh:
                data_formatada = formatar_data(data_hora_sh)
                print(f"Id: {id_sh} | Ação: {acao_sh} | Tabela: {tabela_sh} | Id do registro: {registro_id_sh} | Data e hora: {data_formatada}")
                
        elif menu_historico == 2:
            tabela_select = input("Digite a tabela que deseja verificar o historico: ").strip().lower()
            
            sql_sht = """
                SELECT id, acao, tabela, registro_id, data_hora
                FROM (SELECT id, acao, tabela, registro_id, data_hora 
                FROM historico 
                WHERE tabela = ?
                ORDER BY id DESC LIMIT 20)
                ORDER BY id ASC
            """ 
            cursor.execute(sql_sht, (tabela_select,))
            data_sht = cursor.fetchall()
            
            if not data_sht:
                print("Nenhum Registro encontrado")
                            
            for id_sht, acao_sht, tabela_sht, registro_id_sht, data_hora_sht in data_sht:
                data_formatada = formatar_data(data_hora_sht)
                print(f"Id: {id_sht} | Ação: {acao_sht} | Tabela: {tabela_sht} | Id do registro: {registro_id_sht} | Data e hora: {data_formatada}")
                
        elif menu_historico == 3:
            tabela_select_again = input("Digite a tabela que deseja verificar o historico: ").strip().lower()
            
            try:
                rid_select = int(input("Digite o id do registro: "))
            except ValueError:
                print("Digite um número valido")
                return
                        
            sql_shtr = """
                SELECT id, acao, tabela, registro_id, data_hora
                FROM (SELECT id, acao, tabela, registro_id, data_hora 
                FROM historico 
                WHERE tabela = ? AND registro_id = ?
                ORDER BY id DESC LIMIT 20)
                ORDER BY id ASC
            """ 
            
            cursor.execute(sql_shtr, (tabela_select_again, rid_select,))
            data_shtr = cursor.fetchall()
                        
            if not data_shtr:
                print("Nenhum Registro encontrado")
                                        
            for id_shtr, acao_shtr, tabela_shtr, registro_id_shtr, data_hora_shtr in data_shtr:
                data_formatada = formatar_data(data_hora_shtr)
                print(f"Id: {id_shtr} | Ação: {acao_shtr} | Tabela: {tabela_shtr} | Id do registro: {registro_id_shtr} | Data e hora: {data_formatada}")
                             
        elif menu_historico == 4:
            print("Retornando ao menu anterior")
            break
#++++++++++++++++++++++++++++++++++++++++++++++++++++++
#                    RELATORIO                        #
#++++++++++++++++++++++++++++++++++++++++++++++++++++++
def estoque_baixo():
    sql_sd = """
        SELECT codigo, nome, estoque
        FROM produtos
        WHERE status = 'ATIVO' AND estoque <75
        ORDER BY estoque ASC
    """
    
    cursor.execute(sql_sd)
    data_sd = cursor.fetchall()
    
    if not data_sd:
        print("Nenhum item com estoque baixo encontrado")
        return
        
    for codigo_sd, nome_sd, estoque_sd in data_sd:
        print(f"Código: {codigo_sd} | Nome: {nome_sd} | Estoque: {estoque_sd}")
#**********************************************************************************************************************************
def qtd_status():
    sql_qtd_status = """
        SELECT p.status, COUNT(DISTINCT p.id), SUM(ip.valor_total)
        FROM pedidos p
        JOIN itens_pedido ip 
        ON ip.pedido_id = p.id
        GROUP BY p.status
    """
    
    cursor.execute(sql_qtd_status)
    data_qs = cursor.fetchall()
    
    if not data_qs:
        print("Nenhum pedido encontrado")
        return
    
    for status_qs, pedidos_qs, valor_total_qs in data_qs:
        print(f"Status: {status_qs} | pedidos: {pedidos_qs} | Valor total dos pedidos: R${valor_total_qs:.2f} ")
#**********************************************************************************************************************************
def faturamento():
    sql_f = """
        SELECT COUNT(DISTINCT P.id) AS qtd, SUM(ip.valor_total) AS total
        FROM pedidos p
        JOIN itens_pedido ip
        ON ip.pedido_id = p.id
        WHERE p.status IN ('A_CAMINHO', 'ATRASADO', 'ENTREGUE')
    """
    
    cursor.execute(sql_f)
    qtd, total = cursor.fetchone()
    
    if total is None:
        total = 0
        
    print(f"Quantidade: {qtd} | Faturamento: R${total:.2f}")
#**********************************************************************************************************************************
def produtos_mais_vendidos():
    sql_pmv = """
        SELECT pr.codigo, pr.nome, SUM(ip.quantidade) AS unidades, SUM(ip.valor_total) AS valor
        FROM itens_pedido ip    
        JOIN pedidos p
        JOIN produtos pr 
        ON p.id = ip.pedido_id AND pr.id = ip.produto_id
        WHERE p.status IN ('A_CAMINHO', 'ATRASADO', 'ENTREGUE')
        GROUP BY pr.id
        ORDER BY unidades DESC
        LIMIT 5
    """
    
    cursor.execute(sql_pmv)
    data_pmv = cursor.fetchall()
    
    if not data_pmv:
        print("Nenhum item encontrado")
        return
    
    for codigo_pmv, nome_pmv, unidades_pmv, valor_pmv in data_pmv:
        print(f"Código: {codigo_pmv} | Nome: {nome_pmv} | Unidades: {unidades_pmv} | Valor: {valor_pmv:.2f}")
#**********************************************************************************************************************************
def cliente_mais_gasto():
    sql_cmg = """
        SELECT cl.id, cl.nome, COUNT(DISTINCT p.id) AS pedidos, SUM(ip.valor_total) AS total
        FROM pedidos p
        JOIN clientes cl ON cl.id = p.cliente_id
        JOIN itens_pedido ip ON ip.pedido_id = p.id
        WHERE p.status IN ('A_CAMINHO', 'ATRASADO', 'ENTREGUE')
        GROUP BY cl.id
        ORDER BY total DESC
        LIMIT 5
    """
    
    cursor.execute(sql_cmg)
    data_cmg = cursor.fetchall()
    
    if not data_cmg:
        print("Nenhum cliente encontrado")
        return
    
    for id_cmg, nome_cmg, pedidos_cmg, total_cmg in data_cmg:
        print(f"Id: {id_cmg} | Nome: {nome_cmg} | Pedidos: {pedidos_cmg} | Total: R${total_cmg:.2f}")
    
while True:
    menu = ler_opcao("""
========================
           PM4
========================    

0. Criar Tabelas
1. Clientes
2. Produtos
3. Pedidos
4. Relatórios
5. Histórico
6. Sair
                                   
Opção escolhida: """)
    
    if menu is None:
        continue

    if menu == 0:
        criar_tabelas()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        print(cursor.fetchall())
#=================================================================
    elif menu == 1:
        while True:
            menu_cliente = ler_opcao("""
========================
        Clientes
========================    

1. Cadastrar Cliente
2. Listar clientes
3. Buscar cliente
4. Atualizar cliente  
5. Remover cliente  
6. Sair  
                                   
Opção escolhida: """)
    
            if menu_cliente == 1:
                cadastrar_clientes()
            elif menu_cliente == 2:
                listar_clientes()
            elif menu_cliente == 3:
                buscar_cliente()
            elif menu_cliente == 4:
                atualizar_cliente()
            elif menu_cliente == 5:
                remover_cliente()
            elif menu_cliente == 6:
                print("Retornando ao menu anterior")
                break

            
#=================================================================
    elif menu == 2:
        while True:
            menu_produto = ler_opcao("""
========================
        Produto
========================    

1. Cadastrar produto
2. Listar produtos
3. Buscar produto
4. Atualizar produto  
5. Remover produto  
6. Reativar produto
7. Sair  
                                   
Opção escolhida: """)
    
            if menu_produto == 1:
                cadastrar_produto()
            elif menu_produto == 2:
                listar_produtos()
            elif menu_produto == 3:
                buscar_produtos()
            elif menu_produto == 4:
                atualizar_produtos()
            elif menu_produto == 5:
                remover_produtos()
            elif menu_produto == 6:
                reativar_produtos()
            elif menu_produto == 7:
                print("Retornando ao menu anterior")
                break
        
#=================================================================
    elif menu == 3:
        atualizar_atrasados()
       
        while True:
            menu_pedido = ler_opcao("""
========================
        Pedidos
========================    
      
1. Cadastrar pedido
2. Listar pedidos
3. Buscar pedido
4. Avançar status    
5. Cancelar pedido  
6. Sair  
                                         
Opção escolhida: """)
            
            if menu_pedido == 1:
                criar_pedido()
            elif menu_pedido == 2:
                listar_pedidos()
            elif menu_pedido == 3:
                buscar_pedido()
            elif menu_pedido == 4:
                avancar_pedido()
            elif menu_pedido == 5:
                cancelar_pedido()
            elif menu_pedido == 6:
                print("Retornando ao menu anterior")
                break
#=================================================================
    elif menu == 4:
        while True:
            menu_relatorio = ler_opcao("""
========================
       Relatorios
========================    
      
1. Estoque baixo
2. Pedidos por status
3. Faturamento
4. Produtos mais vendidos
5. Clientes que mais compraram
6. Retornar  
                                         
Opção escolhida: """)
            
            if menu_relatorio == 1:
                estoque_baixo()
            elif menu_relatorio == 2:
                qtd_status()
            elif menu_relatorio == 3:
                faturamento()
            elif menu_relatorio == 4:
                produtos_mais_vendidos()
            elif menu_relatorio == 5:
                cliente_mais_gasto()
            elif menu_relatorio == 6:
                print("Retornando ao menu anterior")
                break
                
        
#=================================================================
    elif menu == 5: 
        listar_historico() 
#=================================================================
    elif menu == 6:
        print("Encerrando programa")
        break
    
    else:
        print("Opção inválida.")

cursor.close()
conexao.close()