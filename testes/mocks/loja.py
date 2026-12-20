def taxa_desconto():
    return 0.10  # 10% de desconto


def calcular_preco(preco):
    desconto = taxa_desconto()
    return preco * (1 - desconto)
