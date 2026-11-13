import sqlite3

conexao = sqlite3.connect("../bancos/estudos.db")
cursor = conexao.cursor()
cursor.execute("PRAGMA foreign_keys = ON")

CTS = """
    CREATE TABLE IF NOT EXISTS setor(
        id INTEGER PRIMARY KEY,
        nome TEXT
    )
"""

CTC = """
    CREATE TABLE IF NOT EXISTS colaboradores(
        id INTEGER PRIMARY KEY,
        nome TEXT,
        salario REAL,
        setor_id INTEGER,
        FOREIGN KEY(setor_id)
        REFERENCES setor(id)
        ON DELETE CASCADE
    )
"""

cursor.execute(CTS)
cursor.execute(CTC)
#=======================================================================
IS = """
    INSERT INTO setor (id, nome) VALUES
    (1, 'Desenvolvimento'),
    (2, 'Suporte'),
    (3, 'Financeiro'),
    (4, 'Marketing');
"""
cursor.execute(IS)
conexao.commit()

IC = [
    (1, 'André Nascimento', 4800.00, 1),
    (2, 'Beatriz Farias', 5200.00, 2),
    (3, 'Caio Monteiro', 4500.00, 7),
    (4, 'Débora Ramos', 6100.00, 3),
    (5, 'Eduardo Pinto', 3900.00, 10),
    (6, 'Fabiana Rocha', 5500.00, 4),
    (7, 'Gustavo Teixeira', 4700.00, 2),
    (8, 'Helena Duarte', 5300.00, 15),
]
cont_cad = 0
cont_NotCad = 0
rejeitados = []

for i in IC:
    try:
        IVC = """
            INSERT INTO colaboradores(id, nome, salario, setor_id)
            VALUES (?, ?, ?, ?);
        """
        
        cursor.execute(IVC, i)
        conexao.commit()
        cont_cad += 1
        print(f"Cadastrado: {i[1]}")
          
    except sqlite3.IntegrityError:
        cont_NotCad += 1
        rejeitados.append(i[1])
        print(f"Erro: {i[1]} não pôde ser cadastrado. Setor não existe")
#=======================================================================
cont_total = cont_cad + cont_NotCad

print(f"""
\n
===== RESULTADO DA IMPORTAÇÃO =====

Cadastrados: {cont_cad}
Rejeitados: {cont_NotCad}
Total processado: {cont_total}
""")        


sql_SC = """
    SELECT colaboradores.nome, colaboradores.salario, setor.nome
    FROM colaboradores
    JOIN setor
    ON colaboradores.setor_id = setor.id
    ORDER BY setor.id DESC
"""

cursor.execute(sql_SC)
data_SC = cursor.fetchall()

print("\n======== Colaboradores aceitos ========")
for nome_sc, salario_sc, setor_sc in data_SC:
    print(f"Nome: {nome_sc} | Salário: {salario_sc} | Setor: {setor_sc}")
    
print("\n======== Colaboradores Rejeitados ========")
for r in rejeitados:
    print(r)
    
       
cursor.close()
conexao.close()