from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException


from banco import SessaoBanco
from models import Pagamento
from esquema import DadosPagamentos


def processar_pagamento(
        dados: DadosPagamentos,
        chave_idempotencia: str
):

    with SessaoBanco() as banco:
        pagamento = Pagamento(
            chave_idempotencia=chave_idempotencia,
            valor=dados.valor,
            status="aprovado"
        )

        banco.add(pagamento)

        try:
            banco.commit()
            banco.refresh(pagamento)

            return {
                "id": pagamento.id,
                "valor": pagamento.valor,
                "status": pagamento.status,
                "repetido": False
            }

        except IntegrityError:
            banco.rollback()

            existente = banco.scalar(
                select(Pagamento).where(
                    Pagamento.chave_idempotencia == chave_idempotencia
                )
            )

            if existente is None:
                raise HTTPException(
                    status_code=500,
                    detail="nao foi possivel concluir a operacao"
                )

            if existente.valor != dados.valor:
                raise HTTPException(
                    status_code=409,
                    detail="Chave reutilizada com outro valor"
                )

            return {
                "id": existente.id,
                "valor": existente.valor,
                "status": existente.status,
                "repetido": True
            }
