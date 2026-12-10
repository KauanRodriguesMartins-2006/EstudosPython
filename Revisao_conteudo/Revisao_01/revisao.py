import json

produtos = [
    {"nome": "Caneta", "preco": 2.5, "estoque": 100},
    {"nome": "Caderno", "preco": 15.0, "estoque": 3},
    {"nome": "Mochila", "preco": 80.0, "estoque": 0},
]

valor_estoque = sum(p["estoque"] * p["preco"] for p in produtos)

sem_estoque = []

for produto in produtos:
    if produto["estoque"] == 0:
        sem_estoque.append(produto)

with open("sem_estoque.json", "w", encoding= "utf-8") as arquivo:
    json.dump(sem_estoque, arquivo, ensure_ascii= False, indent=2)


print(valor_estoque)