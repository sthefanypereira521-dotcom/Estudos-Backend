from contextlib import asynccontextmanager

from fastapi import FastAPI, Header, HTTPException
from banco import Base, engine
from models import Pagamento

from esquema import DadosPagamentos, RespostaPagamento
from servicos import processar_pagamento


@asynccontextmanager
async def ciclo_vida(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(lifespan=ciclo_vida)


@app.post(
    "/pagamento",
    response_model=RespostaPagamento
)
def cria_pagamento(
    dados:DadosPagamentos,
    chave_idempotencia: str = Header(
        alias="idempotency-key"
    )
):
    chave = chave_idempotencia.strip()

    if not chave or len(chave) > 100:
        raise HTTPException(
            status_code=400,
            detail="chave de idempotencia inválida..."
        )

    return processar_pagamento(
        dados=dados,
        chave_idempotencia=chave
    )