# MCP server da TODO list (Exercício 4.2)

MCP server (stdio, FastMCP) que expõe duas tools e as implementa chamando a API REST do exercício 4.1 (`http://localhost:8000`).

| Tool | O que faz |
|---|---|
| `criar_tarefa(titulo)` | `POST /tarefas` e devolve a tarefa criada |
| `listar_tarefas()` | `GET /tarefas` e devolve a lista |

## Como rodar

1. Suba a API do 4.1: `uvicorn app.main:app --port 8000`
2. Neste repo: `pip install -r requirements.txt` e `python cliente_teste.py`

## Reflexão

O MCP escondeu o HTTP: quem chama só precisa saber que existe a tool `criar_tarefa(titulo)`, sem conhecer URL, verbo, cabeçalhos, corpo JSON ou códigos de status da API.
