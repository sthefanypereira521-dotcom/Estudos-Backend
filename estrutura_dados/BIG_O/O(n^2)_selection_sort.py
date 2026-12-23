def selection_sort(lista):
    """A cada rodada, coloca o menor item restante na posição correta."""
    lista = lista.copy()

    for i in range(len(lista)):
        menor = i
        for j in range(i + 1, len(lista)):
            if lista[j] < lista[menor]:
                menor = j

        lista[i], lista[menor] = lista[menor], lista[i]

    return lista


numeros = [5, 3, 4, 1]
print(selection_sort(numeros))  # [1, 3, 4, 5]

# Para memorizar: O(n²) procura o menor várias vezes, comparando muitos itens.
