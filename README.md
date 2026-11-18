# Roadmap de Estudos — Python → APIs → SQLite → POO → Playwright → RPA

> Objetivo: desenvolver uma base sólida em Python para automação, consumo de APIs, bancos de dados e RPA, terminando com projetos práticos para o GitHub.

## Status
- ✅ Concluído
- 🟨 Em andamento
- ⬜ Ainda não iniciado

---

# Módulo 1 — Fundamentos do Python ✅

## Aulas
- Aula 1 — Variáveis, `print()`, tipos de dados e `input()`
- Aula 2 — Operadores matemáticos, conversão de tipos e cálculos
- Aula 3 — `if`, `else`, `elif` e operadores relacionais
- Aula 4 — Operadores lógicos: `and`, `or`, `not`
- Aula 5 — `while`, loops e contadores
- Aula 6 — `break`, `continue` e loops controlados
- Aula 7 — `for` e `range()`
- Aula 8 — Strings e métodos
- Aula 9 — Listas
- Aula 10 — Funções
- Aula 11 — Parâmetros
- Aula 12 — `return`
- Aula 13 — Escopo

## Projeto Final
**Sistema Escolar**
- Cadastro de alunos
- Listas
- Funções
- Menu
- `while`

---

# Módulo 2 — Estruturas de Dados, Arquivos e Erros ✅

## Conteúdos
- Tuplas
- Dicionários
- Listas de dicionários
- Arquivos `.txt`
- `open()`, `read()`, `write()`, `append()` e `with`
- JSON
- `json.dumps()` e `json.loads()`
- `json.dump()` e `json.load()`
- Persistência de dados
- `try`, `except` e `finally`
- `FileNotFoundError`
- `ValueError`
- `KeyError`
- Módulos e imports

## Projeto Final
**Sistema de Cadastro**

---

# Módulo 3 — Requests e APIs ✅

## Conteúdos
- APIs
- Cliente x servidor
- HTTP
- Requisições e respostas
- Status codes
- Biblioteca `requests`
- `get()` e `post()`
- Parâmetros com `params`
- JSON
- APIs públicas
- `requests.Session()`
- Headers
- Cookies
- `response.status_code`
- `response.headers`
- `response.text`
- `response.content`
- `response.encoding`
- `raise_for_status()`
- Tratamento de exceções
- Funções para organizar consultas
- Parâmetros e valores de retorno

## Projeto Final
**Consultor API**

Aplicação CLI para:
- Consultar usuários
- Consultar posts
- Analisar posts
- Gerar estatísticas

---

# Módulo 4 — SQLite3 ✅

## Conteúdo estudado

### Fundamentos de Banco de Dados
- Conceitos de bancos de dados relacionais
- Tabelas, registros e colunas
- Chaves primárias e estrangeiras
- CRUD
- SQLite e SQL
- Conexão com Python usando `sqlite3`

### Operações básicas
- `connect()`
- `cursor()`
- `execute()`
- `commit()`
- `close()`
- `CREATE TABLE`
- `INSERT`
- `SELECT`
- `UPDATE`
- `DELETE`
- `fetchone()` e `fetchall()`

### Consultas e filtros
- `WHERE`
- `AND` e `OR`
- `LIKE` e `BETWEEN`
- `ORDER BY` e `LIMIT`
- `COUNT()`, `MIN()`, `MAX()` e `AVG()`
- `DISTINCT`
- `GROUP BY` e `HAVING`
- `JOIN` e `LEFT JOIN`
- Subqueries
- `UNION` e `UNION ALL`
- `CASE WHEN`
- `COALESCE()` e `NULLIF()`
- `CAST()`

### Recursos avançados
- Parâmetros SQL com `?`
- Prevenção contra SQL Injection
- Tratamento de erros com `try/except`
- Transações
- `COMMIT`, `ROLLBACK` e `SAVEPOINT`
- Índices e `EXPLAIN QUERY PLAN`
- Foreign Keys e integridade referencial
- `ON DELETE CASCADE` e `ON DELETE RESTRICT`
- Views
- Triggers
- Auditoria e histórico de alterações

### Integração e aplicação prática
- Integração entre Python, SQLite e APIs
- Manipulação de dados recebidos de APIs
- Validação de dados
- Relacionamento entre tabelas
- Consultas e relatórios
- Organização de operações no banco de dados

## Projeto Final

**Sistema de Gerenciamento de uma Pequena Loja**

Aplicação desenvolvida em Python com SQLite3 para gerenciar clientes, produtos, pedidos, estoque e histórico de operações.

Principais funcionalidades:
- Cadastro, consulta, atualização e remoção lógica de clientes.
- Cadastro e gerenciamento de produtos.
- Controle de estoque e entrada de novos produtos.
- Criação e gerenciamento de pedidos.
- Pedidos com múltiplos produtos e quantidades.
- Validação de disponibilidade de estoque.
- Controle de status dos pedidos.
- Cancelamento de pedidos com devolução de estoque.
- Relatórios de clientes, produtos e pedidos.
- Histórico de operações.
- Utilização de chaves estrangeiras, Views e Triggers.

**Status:** ✅ Módulo concluído.

# Módulo 5 — Programação Orientada a Objetos (POO) ⬜

## Conteúdos
- Classes
- Objetos
- Atributos
- Métodos
- `class`
- `__init__`
- `self`
- Encapsulamento
- `property`
- Organização e divisão de responsabilidades

## Projeto Final
**Sistema utilizando POO + SQLite**

---

# Módulo 6 — Bibliotecas e Organização de Projetos ⬜

## Conteúdos
- `pathlib`
- `os`
- `.venv`
- `pyproject.toml`
- `uv`
- Dependências
- Organização de diretórios
- Módulos
- `__init__.py`
- Separação de responsabilidades
- README

## Projeto
**Ferramenta de gerenciamento de arquivos**

---

# Módulo 7 — Playwright ⬜

## Conteúdos
- Instalação
- Navegadores
- Navegação
- URLs
- Localizadores
- Inputs
- Botões
- Formulários
- Cliques
- Esperas
- Download
- Upload
- Screenshots

## Projeto Final
**Automação de um site real**

---

# Módulo 8 — RPA ⬜

## Conteúdos
- Organização de automações
- Logs
- Tratamento de erros
- Configurações
- Arquivos
- APIs
- Banco de dados
- Playwright
- Automações completas

## Projetos
- Robô de consulta
- Robô de cadastro
- Robô de coleta de informações
- Robô de processamento de arquivos
- API + SQLite + Playwright

---

# Módulo 9 — Projetos para GitHub ⬜

## Projetos sugeridos
- Consulta CEP
- Consulta CNPJ
- Agenda
- Controle financeiro
- Sistema escolar
- Cadastro de clientes
- Web Scraper
- Automação de Login
- Automação de Downloads
- API + SQLite
- Dashboard em terminal
- RPA completo

## Cada projeto poderá incluir
- README
- Dependências
- Código organizado
- Tratamento de erros
- Git
- GitHub

---

# 🎯 Objetivo Final

Desenvolver uma base capaz de:

- Criar programas em Python
- Estruturar programas usando funções e POO
- Trabalhar com arquivos e JSON
- Consumir APIs
- Tratar erros
- Utilizar SQLite
- Integrar APIs e bancos de dados
- Automatizar sites com Playwright
- Criar automações RPA
- Organizar projetos
- Criar projetos completos para o GitHub
- Ter base para estudar FastAPI, Flask ou Django

---

# 🚀 Progresso Atual

- ✅ Módulo 1 — Fundamentos do Python
- ✅ Módulo 2 — Estruturas de Dados, Arquivos e Erros
- ✅ Módulo 3 — Requests e APIs
- 🟨 Módulo 4 — SQLite3
- ⬜ Módulo 5 — POO
- ⬜ Módulo 6 — Bibliotecas e Organização
- ⬜ Módulo 7 — Playwright
- ⬜ Módulo 8 — RPA
- ⬜ Módulo 9 — Projetos para GitHub

---

## 📌 Observação

Este roadmap representa minha evolução durante os estudos de Python. Os módulos e projetos serão atualizados conforme novos conhecimentos forem adquiridos.
