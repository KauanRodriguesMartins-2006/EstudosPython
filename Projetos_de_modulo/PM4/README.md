# Sistema de Gerenciamento de uma Pequena Loja

Projeto de estudo em Python com SQLite, usado pelo terminal (menu de texto).
Gerencia clientes, produtos, pedidos, histórico de operações e relatórios de uma pequena loja.

## Como rodar

Requisitos: Python 3.8 ou superior. O projeto usa apenas a biblioteca padrão (`sqlite3`, `re`, `datetime`), então não há nada para instalar.

```
python ProjetoM4.py
```

Com o `uv`:

```
uv run ProjetoM4.py
```

**Primeira execução:** o banco é criado automaticamente na pasta do projeto, mas vazio. Escolha a **opção 0 (Criar Tabelas)** no menu principal antes de usar qualquer outra opção.

O nome do arquivo do banco está na linha `sqlite3.connect(...)`, no começo de `ProjetoM4.py`.

## Menu principal

```
0. Criar Tabelas
1. Clientes
2. Produtos
3. Pedidos
4. Relatórios
5. Histórico
6. Sair
```

## Funcionalidades

**Clientes**
- Cadastrar, listar (ativos, removidos ou todos), buscar (por ID, nome ou e-mail), atualizar e remover.
- E-mail único e validado; idade de 16 a 99 anos.
- A remoção é lógica (o cliente vira `REMOVIDO`, nada é apagado). Cliente com pedidos em andamento não pode ser removido.
- Cadastrar de novo o e-mail de um cliente removido oferece reativá-lo.

**Produtos**
- Cadastrar, listar, buscar (por código, nome ou categoria), atualizar, remover e reativar.
- Cada produto tem um código único de 6 dígitos (digitar `156` vira `000156`).
- Cadastrar um código que já existe vira uma entrada de estoque: soma a quantidade e, se os dados forem diferentes, pergunta se quer atualizá-los.
- Remoção lógica. Produto removido não entra em novos pedidos.

**Pedidos**
- Criar pedido com vários produtos, escolhendo o cliente pelo ID. Se faltar estoque, oferece levar só o que há.
- Prazo de entrega de 7 a 15 dias. Quanto menor o prazo, maior o adicional, de 0% (15 dias) até 10% (7 dias), proporcional entre os dois.
- O estoque diminui ao criar o pedido e é devolvido se ele for cancelado.
- Status: `PENDENTE` → `CONFIRMADO` → `A_CAMINHO` → `ENTREGUE`, avançando um passo de cada vez. Só pedidos `PENDENTE` ou `CONFIRMADO` podem ser cancelados (`CANCELADO`).
- Pedidos `A_CAMINHO` que passam da data prevista viram `ATRASADO` automaticamente ao abrir o menu de Pedidos.
- Listar (em andamento, finalizados, todos ou com os itens) e buscar (por ID do pedido ou por cliente).

**Histórico**
- Toda operação que altera dados é registrada (cadastro, atualização, remoção, reativação, entrada de estoque, avanço de status, entrega, cancelamento e atraso).
- Consulta de todos os registros, por tabela ou por registro (por exemplo, a história de um pedido).

**Relatórios**
- Estoque baixo (menos de 75 unidades), pedidos por status, faturamento, produtos mais vendidos e clientes que mais compraram.
- Para os relatórios de vendas, contam apenas os pedidos `A_CAMINHO`, `ATRASADO` e `ENTREGUE`.

## Banco de dados

| Tabela | O que guarda |
|---|---|
| `clientes` | nome, idade, e-mail (único), endereço e status |
| `produtos` | código (único), nome, preço, categoria, estoque e status |
| `pedidos` | cliente, status, data de requisição, data prevista e data de entrega |
| `itens_pedido` | produtos de cada pedido, com a quantidade e o valor cobrado na hora da compra |
| `historico` | ação, tabela, id do registro e data e hora |

O valor de cada item é guardado no momento da compra, então mudar o preço de um produto depois não altera os pedidos antigos.

## Ideias para o futuro

- Reservar o que faltou em estoque para quando o produto voltar.
- Separar o código em módulos (clientes, produtos, pedidos...).
- Testes automatizados.
