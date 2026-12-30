# Idempotência de pagamentos

API simples para criar pagamentos e evitar duplicação usando uma chave de idempotência.

## Requisitos

- Python 3.15 ou superior
- PostgreSQL
- Poetry

## Instalação

Clone o projeto e entre na pasta:

```bash
git clone <url-do-repositorio>
cd idempotencia
```

Instale as dependências:

```bash
poetry install
```

## Configurar o banco

Crie um arquivo `.env` na raiz do projeto e informe a conexão com o PostgreSQL:

```env
DATABASE_URL=postgresql+psycopg://usuario:senha@localhost:5432/idempotencia
```

Troque `usuario`, `senha` e o nome do banco pelos valores da sua instalação. O banco `idempotencia` precisa existir. Ao iniciar a API, as tabelas são criadas automaticamente.

## Rodar a API

```bash
poetry run uvicorn main:app --reload
```

A API ficará disponível em `http://127.0.0.1:8000`. A documentação interativa fica em `http://127.0.0.1:8000/docs`.

## Criar um pagamento

Envie um `POST` para `/pagamento` com o valor no JSON e uma chave única no cabeçalho `idempotency-key`:



A primeira chamada retorna `repetido: false`. Se enviar novamente a mesma chave e o mesmo valor, a API retorna o pagamento existente com `repetido: true`. Se reutilizar a chave com outro valor, retorna `409 Conflict`.
