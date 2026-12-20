def obter_desconto():
    return 0.10


def calcular_preco_final(preco):
    desconto = obter_desconto()
    return preco * (1 - desconto)
