# User Management API

API simples para gerenciamento de usuarios com FastAPI, PostgreSQL e Redis.

## Requisitos

- Python 3.11+
- Poetry
- Docker e Docker Compose

## Configuração

Crie um arquivo `.env` na raiz do projeto com as variaveis explicitadas no `example.env`

## Como rodar

### Opção 1: Docker

```bash
docker compose up --build
```

A API ficara disponível em:

- `http://localhost:8000`
- Docs Swagger: `http://localhost:8000/docs`

### Opção 2: Local com Poetry

```bash
poetry install
poetry run uvicorn src.main:app --reload
```

## CRUD de usuários

### 1) Criar usuário (Create)

`POST /usuarios`

Exemplo:

```bash
curl -X POST "http://localhost:8000/usuarios" \
  -H "Content-Type: application/json" \
  -d '{"nome":"Maria","email":"maria@email.com","idade":28}'
```

### 2) Buscar usuário por ID (Read)

`GET /usuarios/{user_id}`

Exemplo:

```bash
curl "http://localhost:8000/usuarios/<UUID_DO_USUARIO>"
```

### 3) Listar usuários (Read)

`GET /usuarios`

Exemplo:

```bash
curl "http://localhost:8000/usuarios"
```

### 4) Atualizar usuário (Update)

`PUT /usuarios/{user_id}`

Exemplo:

```bash
curl -X PUT "http://localhost:8000/usuarios/<UUID_DO_USUARIO>" \
  -H "Content-Type: application/json" \
  -d '{"nome":"Maria Souza","email":"maria@email.com","idade":29}'
```

### 5) Remover usuário (Delete)

`DELETE /usuarios/{user_id}`

Exemplo:

```bash
curl -X DELETE "http://localhost:8000/usuarios/<UUID_DO_USUARIO>"
```

## Rodar testes

Com Poetry:

```bash
poetry run pytest tests/ -v
```

Com Docker:

```bash
docker compose run --rm tests
```
