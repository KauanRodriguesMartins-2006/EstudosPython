import json
import sqlite3

conn = sqlite3.connect("auditoria.db")
cur = conn.cursor()
cur.execute("PRAGMA foreign_keys = ON") 

ctp = """
    CREATE TABLE IF NOT EXISTS produtos(
        id INTEGER PRIMARY KEY NOT NULL,
        nome TEXT NOT NULL,
        preco REAL NOT NULL CHECK (preco > 0),
        quantidade INTEGER NOT NULL CHECK (quantidade >= 0)
    )
"""

cth = """
    CREATE TABLE IF NOT EXISTS historico(
        id INTEGER PRIMARY KEY NOT NULL,
        produto_id INTEGER NOT NULL,
        antigo REAL NOT NULL,
        novo REAL NOT NULL,
        data TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (produto_id)
        REFERENCES produtos(id)
    )
"""

ctrilp = """
    CREATE TRIGGER IF NOT EXISTS log_preco
    AFTER UPDATE OF preco ON produtos
    WHEN OLD.preco <> NEW.preco
    BEGIN
        INSERT INTO historico (produto_id, antigo, novo)
        VALUES (OLD.id, OLD.preco, NEW.preco);
    END;
"""

cveb = """
    CREATE VIEW IF NOT EXISTS estoque_baixo AS
    SELECT nome, quantidade FROM produtos WHERE quantidade < 5;
"""

scripts = f"{ctp}; {cth}; {ctrilp} {cveb}"
cur.executescript(scripts)

produtos_iniciais = [
    (1, "Teclado Mecânico", 250.00, 3), 
    (2, "Mouse Gamer", 120.50, 10),
    (3, "Monitor 24pol", 899.90, 2),    
    (4, "Headset USB", 180.00, 7),
    (5, "Webcam HD", 150.00, 4)         
]

cur.executemany("""
    INSERT OR IGNORE INTO produtos (id, nome, preco, quantidade)
    VALUES (?, ?, ?, ?)
""", produtos_iniciais)

conn.commit()

def alterar_preco():
    try:
        id_select = int(input("Digite o id do produto: "))
    except ValueError:
        print("O input precisa ser um número")
        return
        
    vp = """
        SELECT * FROM produtos
        WHERE id = ?
    """
    
    cur.execute(vp, (id_select,))
    data = cur.fetchone()
    
    if data is None:
        print("Produto não existe")
    else:
        try:
            novo_preco = float(input("Digite o novo preco: "))
        except ValueError:
            print("O input precisa ser um número")
            return
            
        if novo_preco > 0:
            up = """
                UPDATE produtos
                SET preco = ?
                WHERE id = ?
            """
            
            cur.execute(up, (novo_preco, id_select,))
            conn.commit()
        else:
            print("Preço precisa ser maior que 0")
        
        cur.execute("SELECT * FROM estoque_baixo")
        itens_baixo_estoque = cur.fetchall()
        
        dados_json = []
        for item in itens_baixo_estoque:
            dados_json.append({
                "nome": item[0],
                "quantidade": item[1]
            })
        
        with open("auditoria.json", "w", encoding= "utf-8") as a:
            json.dump(dados_json, a, indent= 4, ensure_ascii= False)
        

alterar_preco()
    
cur.close()
conn.close()

