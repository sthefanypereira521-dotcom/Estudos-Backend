# WebSocket de acompanhamento de pagamento

API simples feita com **FastAPI** para manter uma conexão WebSocket aberta enquanto um cliente acompanha o pagamento de um pedido. Quando o pagamento é confirmado pela rota HTTP, o servidor envia uma notificação para o cliente conectado àquele pedido.

## Requisitos

- Python `>=3.15` (conforme declarado no `pyproject.toml`)
- Poetry

## Instalação

Na raiz do projeto, instale as dependências:

```bash
poetry install
```

## Executar a API

```bash
poetry run uvicorn main:app --reload
```

A API ficará disponível em `http://127.0.0.1:8000`. A documentação interativa do FastAPI fica em `http://127.0.0.1:8000/docs`.

## Como funciona

1. O cliente abre uma conexão WebSocket para um pedido.
2. O servidor aceita a conexão e a guarda em memória, associada ao ID do pedido.
3. Um `POST` confirma o pagamento.
4. Se houver um cliente conectado para aquele pedido, o servidor envia a ele uma mensagem JSON pelo WebSocket.
5. Quando o cliente desconecta, a conexão é removida do registro em memória.

## Rotas

### Acompanhar um pedido

```text
WS /pagamento/{pedido_id}
```

Exemplo de endereço local:

```text
ws://127.0.0.1:8000/pagamento/123
```

### Ao conectar, o cliente fica aguardando notificações do servidor. O servidor espera mensagens de texto do cliente para detectar quando a conexão é encerrada; o conteúdo dessas mensagens não é usado.

### Confirmar pagamento

```text
POST /pagamento/{pedido_id}/confimar
```

Exemplo com `curl`:

```bash
curl -X POST http://127.0.0.1:8000/pagamento/123/confimar
```

### O servidor responde com um JSON semelhante a este e também envia a mesma informação pelo WebSocket, se houver uma conexão registrada para o pedido:

```json
{
  "pedido_id": 123,
  "status": "pago",
  "mensagem": "Pagamento confirmado!!!"
}
```

### Este projeto é uma demonstração de comunicação em tempo real com FastAPI e WebSockets, não um fluxo completo de pagamentos para produção.
