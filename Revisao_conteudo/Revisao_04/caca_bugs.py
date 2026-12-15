import json
import sqlite3

import requests

URL = "https://jsonplaceholder.typicode.com"
BANCO = "blog.db"
RELATORIO = "relatorio.json"


def buscar(rota, params=None):
    resposta = requests.get(f"{URL}/{rota}", params=params, timeout=10)
    resposta.raise_for_status()
    return resposta.json()


def criar_tabelas(cur):
    cur.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY,
            nome TEXT NOT NULL
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY,
            usuario_id INTEGER NOT NULL,
            titulo TEXT NOT NULL
        )
    """)
    cur.execute("DROP VIEW IF EXISTS resumo")
    cur.execute("""
        CREATE VIEW resumo AS
        SELECT u.nome, COUNT(p.id) AS total
        FROM usuarios u
        JOIN posts p ON p.usuario_id = u.id
        GROUP BY u.id
    """)
    

def usuario_existe(cur, user_id):
    cur.execute("SELECT 1 FROM usuarios WHERE id = ?", (user_id,))
    return cur.fetchone() is not None


def importar(cur, user_id):
    if not usuario_existe(cur, user_id):
        usuario = buscar(f"users/{user_id}")
        cur.execute(
            "INSERT INTO usuarios (id, nome) VALUES (?, ?)",
            (usuario["id"], usuario["name"]),
        )

    posts = buscar("posts", params={"userId": user_id})
    print(f"Usuário {user_id}: {len(posts)} posts recebidos")

    for post in posts:
        cur.execute(
            "INSERT OR REPLACE INTO posts VALUES (?, ?, ?)",
            (post["id"], post["userId"], post["title"]),
        )


def salvar_relatorio(cur):
    cur.execute("SELECT nome, total FROM resumo")
    dados = [{"nome": nome, "total": total} for nome, total in cur.fetchall()]

    with open(RELATORIO, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=2)

    for item in dados:
        print(f"{item['nome']}: {item['total']} posts")


def main():
    conexao = sqlite3.connect(BANCO)
    cur = conexao.cursor()
    try:
        criar_tabelas(cur)
        for user_id in [1, 2, 3]:
            importar(cur, user_id)
        salvar_relatorio(cur)
        conexao.commit()
    except requests.RequestException as erro:
        print(f"Erro na API: {erro}")
    finally:
        conexao.close()


if __name__ == "__main__":
    main()