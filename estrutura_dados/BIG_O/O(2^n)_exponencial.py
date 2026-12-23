def contar_escolhas(etapas):
    """Cada etapa cria duas possibilidades."""
    if etapas == 0:
        return 1

    return contar_escolhas(etapas - 1) + contar_escolhas(etapas - 1)


print(contar_escolhas(3))  # 8 possibilidades

# Para memorizar: O(2^n) dobra o trabalho a cada novo passo.

# tenho que revisar: