from decimal import Decimal
from pydantic import BaseModel, Field


class DadosPagamentos(BaseModel):
    valor: Decimal = Field(
        gt=0,
        max_digits=10,
        decimal_places=2
    )


class RespostaPagamento(BaseModel):
    id:int
    valor:Decimal
    status:str
    repetido:bool    