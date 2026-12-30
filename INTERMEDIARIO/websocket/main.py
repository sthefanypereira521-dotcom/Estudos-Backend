from fastapi import FastAPI, WebSocket, WebSocketDisconnect

app = FastAPI()

conexoes = {}


@app.websocket("/pagamento/{pedido_id}")
async def acompanhar_pagamento(
    conexao: WebSocket,
    pedido_id: int
):

    await conexao.accept()
    conexoes[pedido_id] = conexao

    try:
        while True:
            await conexao.receive_text()

    except WebSocketDisconnect:
        conexoes.pop(pedido_id, None)


@app.post("/pagamento/{pedido_id}/confimar")
async def confirmar_pagamento(pedido_id: int):
    conexao = conexoes.get(pedido_id)

    if conexao:
        await conexao.send_json({
            "pedido_id": pedido_id,
            "status": "pago",
            "mensagem": "Pagamento confirmado!!!"
        })

    return {
        "pedido_id": pedido_id,
        "status": "pago",
        "mensagem": "Pagamento confirmado!!!"
    }
