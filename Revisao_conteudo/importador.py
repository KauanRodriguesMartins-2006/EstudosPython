import json
import sqlite3
import sys

import requests

conexao = sqlite3.connect("importador.db")
cursor = conexao.cursor()

sessao = requests.Session()
sessao.headers.update({
    "Accept": "application/json"
})

Url = 'https://jsonplaceholder.typicode.com/todos'
incompletos = 0
validos = 0
salvos = 0
recebidos = 0
concluidos = 0

def buscar_postsUid(userId : int):
    try:
        param = {
            "userId": userId
        }
                       
        getUser = sessao.get(Url, params= param, timeout= 10)
        getUser.raise_for_status()
        gU = getUser.json()
        
        if gU:
            return gU      
        else:
            print("Este id de usuário não existe")
            return []
            
    except requests.exceptions.HTTPError:
        print("Houve um erro de código de status com a requisição.")
    except requests.exceptions.ConnectionError:
        print("Erro de conexão com o servidor.")                                                                                            
    except requests.exceptions.Timeout:
        print("Requisição demorou demais.")
    except requests.exceptions.RequestException:
        print("Houve um erro na sua requisição.")
        
    return []
print("""
============================
    Pesquisa de usuarios
============================
      """)

try:
    try:
        Id_search = int(input("Digite o id do usuário: ")) 
    except ValueError:
        print("Deve ser digitado um número: ")
        sys.exit()

    user_posts = buscar_postsUid(Id_search)
    if user_posts:
        sql_ct = """
            CREATE TABLE IF NOT EXISTS tarefas(
                id INTEGER PRIMARY KEY,
                title TEXT,
                completed INTEGER NOT NULL CHECK(completed IN (0, 1))
            )
        """
        
        cursor.execute(sql_ct)
        
        for i in user_posts:
            recebidos += 1
            if "id" not in i or "title" not in i or "completed" not in i:
                incompletos += 1
                print("\nEste resultado possue dados faltando\n")
            else:
                sql_it = """
                    INSERT OR IGNORE INTO tarefas(id, title, completed)
                    VALUES (?, ?, ?)
                """
                    
                cursor.execute(sql_it, (i['id'], i['title'], i['completed']))
                if cursor.rowcount > 0:
                    salvos += 1
                validos += 1
                if i['completed']:
                    concluidos += 1
        conexao.commit()
        
        Relatorio = {"Recebidos": recebidos, "Incompletos": incompletos, "Validos": validos, "Salvos": salvos, "Concluidos": concluidos}
        with open ("Relatorio.json", "w", encoding="utf-8") as arquivo:
            json.dump(Relatorio, arquivo, indent=4, ensure_ascii=False)
            
except sqlite3.Error as erro:
    conexao.rollback()
    print(f"Erro no banco, alterações desfeitas: {erro}")
except OSError as erro:
    print(f"Os dados foram salvos no banco, mas não foi possível gerar o arquivo de resumo: {erro}")
    
finally:    
    cursor.close()
    conexao.close()
