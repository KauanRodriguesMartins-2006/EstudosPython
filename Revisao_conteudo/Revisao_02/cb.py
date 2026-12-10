import sqlite3
import json

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("PRAGMA foreign_keys = ON") 

cur.execute("""
CREATE TABLE IF NOT EXISTS clientes (
    id INTEGER PRIMARY KEY,
    nome TEXT NOT NULL
)""")
cur.execute("""
CREATE TABLE IF NOT EXISTS pedidos (
    id INTEGER PRIMARY KEY,
    cliente_id INTEGER,
    valor REAL,
    FOREIGN KEY (cliente_id) REFERENCES clientes(id)
)""")

clientes = [(1, "Ana"), (2, "Bruno"), (3, "Carla")]
pedidos = [(1, 1, 50.0), (2, 1, 30.0), (3, 2, 20.0)]

cur.executemany("INSERT INTO clientes(id, nome) VALUES (?, ?)", clientes)
cur.executemany("INSERT INTO pedidos(id, cliente_id, valor) VALUES (?, ?, ?)", pedidos)
conn.commit()

cur.execute("""
SELECT c.nome, COALESCE(SUM(p.valor), 0)
FROM clientes c
LEFT JOIN pedidos p ON p.cliente_id = c.id
GROUP BY c.id, c.nome
""")

relatorio = []
for linha in cur.fetchall():
    relatorio.append({"nome": linha[0], "total": linha[1]})

nome = input("Nome do cliente: ")
cur.execute("SELECT * FROM clientes WHERE nome = ?", (nome,))
print(cur.fetchone())

with open("relatorio.json", "w", encoding='utf-8') as f:
    json.dump(relatorio, f, ensure_ascii= False, indent= 2)
    
cur.close()
conn.close()