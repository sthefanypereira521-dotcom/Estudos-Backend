def mostrar_pares(lista):
    """Mostra todas as combinações de dois itens da lista."""
    for primeiro in lista:
        for segundo in lista:
            print(primeiro, segundo)


mostrar_pares([1, 2, 3])

# Para memorizar: O(n²) compara cada item com todos os outros.

