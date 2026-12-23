def busca_binaria(lista, alvo):
    """Procura um número em uma lista ordenada, cortando o espaço pela metade."""
    inicio = 0
    fim = len(lista) - 1

    while inicio <= fim:
        meio = (inicio + fim) // 2

        if lista[meio] == alvo:
            return meio
        if lista[meio] < alvo:
            inicio = meio + 1
        else:
            fim = meio - 1

    return -1


numeros = [2, 4, 6, 8, 10, 12, 14, 16]
print(busca_binaria(numeros, 10))  # posição 4

# Para memorizar: O(log n) elimina metade das opções em cada passo.
