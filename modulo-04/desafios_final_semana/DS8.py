import sqlite3

conexao = sqlite3.connect("../bancos/estudos.db")
cursor = conexao.cursor()
cursor.execute("PRAGMA foreign_keys = ON")

CT_SETOR = """
    CREATE TABLE IF NOT EXISTS setores_bug(
        id INTEGER PRIMARY KEY,
        nome TEXT
    )
"""

CT_FUNC = """
    CREATE TABLE IF NOT EXISTS funcionarios_bug(
        id INTEGER PRIMARY KEY,
        nome TEXT,
        salario REAL,
        setor_id INTEGER,
        FOREIGN KEY(setor_id)
        REFERENCES setores_bug(id)
    )
"""

cursor.execute(CT_SETOR)
cursor.execute(CT_FUNC)

# ================================================================
# CADASTRO DOS SETORES
# ================================================================

setores = """
    INSERT INTO setores_bug (id, nome) VALUES
    (1, 'Tecnologia'),
    (2, 'Financeiro'),
    (3, 'RH');
"""

cursor.execute(setores)
conexao.commit()

# ================================================================
# CADASTRO DOS FUNCIONÁRIOS
# ================================================================

funcionarios = [
    (1, "Carlos", 5000.00, 1),
    (2, "Fernanda", 4500.00, 2),
    (3, "Juliana", 4200.00, 3),
    (4, "Ricardo", 6000.00, 8),
]

cadastrados = 0
rejeitados = []

for funcionario in funcionarios:

    try:
        sql = """
            INSERT INTO funcionarios_bug
            (id, nome, salario, setor_id)
            VALUES (?, ?, ?, ?)
        """

        cursor.execute(sql, funcionario)

        cadastrados += 1

    except sqlite3.IntegrityError:
        rejeitados.append(funcionario[1])

conexao.commit()

# ================================================================
# RELATÓRIO
# ================================================================

sql_relatorio = """
    SELECT
        funcionarios_bug.nome,
        funcionarios_bug.salario,
        setores_bug.nome
    FROM funcionarios_bug
    JOIN setores_bug
        ON funcionarios_bug.setor_id = setores_bug.id
    ORDER BY funcionarios_bug.nome
"""

cursor.execute(sql_relatorio)

dados = cursor.fetchall()

print("\n========== FUNCIONÁRIOS ==========")

for nome, salario, setor in dados:
    print(
        f"Nome: {nome} | "
        f"Salário: {salario} | "
        f"Setor: {setor}"
    )

# ================================================================
# RESULTADO
# ================================================================

print("\n========== RESULTADO ==========")

print(f"Cadastrados: {cadastrados}")
print(f"Rejeitados: {len(rejeitados)}")

print("\nFuncionários rejeitados:")

for nome in rejeitados:
    print(nome)

cursor.close()
conexao.close()